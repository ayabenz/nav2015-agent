import { createHash } from "node:crypto";
import { mkdtemp, readdir, readFile, rename, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, relative, resolve } from "node:path";
import { restoreCache, saveCache } from "@actions/cache";

const [operation, cachePath, key] = process.argv.slice(2);
if (!["restore", "save"].includes(operation) || !cachePath || !key) {
  throw new Error("Usage: node cache.mjs <restore|save> <path> <key>");
}

async function fileManifest(root) {
  const base = resolve(root);
  const entries = [];
  async function walk(directory) {
    for (const item of await readdir(directory, { withFileTypes: true })) {
      const absolute = join(directory, item.name);
      if (item.isDirectory()) {
        await walk(absolute);
      } else if (item.isFile()) {
        const data = await readFile(absolute);
        entries.push({
          path: relative(base, absolute).split("\\").join("/"),
          size: data.length,
          sha256: createHash("sha256").update(data).digest("hex"),
        });
      }
    }
  }
  await walk(base);
  entries.sort((a, b) => a.path.localeCompare(b.path));
  return entries;
}

if (operation === "restore") {
  const matchedKey = await restoreCache([cachePath], key);
  process.stdout.write(matchedKey ? "HIT\n" : "MISS\n");
} else {
  // @actions/cache deliberately treats many backend failures as best-effort:
  // it logs the HTTP error and returns -1 instead of throwing. Never interpret
  // a resolved Promise as a successful save; require a cache ID or a confirmed
  // exact-key entry. Retry transient service failures with bounded backoff.
  let saved = false;
  let alreadyExists = false;
  const retryDelaysMs = [2000, 4000, 8000, 16000, 30000];
  for (let attempt = 0; attempt <= retryDelaysMs.length; attempt += 1) {
    try {
      const cacheId = await saveCache([cachePath], key);
      if (Number.isInteger(cacheId) && cacheId >= 0) {
        saved = true;
        process.stdout.write(`CACHE_SAVE_ACCEPTED id=${cacheId} attempt=${attempt + 1}\n`);
        break;
      }
    } catch (error) {
      if (error?.name === "CacheAlreadyExistsError") {
        alreadyExists = true;
        break;
      }
      throw error;
    }

    // Another concurrent run may have completed the same exact key while this
    // attempt was saving. lookupOnly avoids extracting over the candidate output.
    const existingKey = await restoreCache([cachePath], key, [], { lookupOnly: true });
    if (existingKey === key) {
      alreadyExists = true;
      process.stdout.write(`CACHE_ALREADY_EXISTS key=${existingKey}\n`);
      break;
    }

    if (attempt < retryDelaysMs.length) {
      const delay = retryDelaysMs[attempt];
      process.stdout.write(`CACHE_SAVE_RETRY attempt=${attempt + 1} next_delay_ms=${delay}\n`);
      await new Promise((resolveDelay) => setTimeout(resolveDelay, delay));
    }
  }

  if (!saved && !alreadyExists) {
    throw new Error(`CACHE_SAVE_EXHAUSTED: unable to save or find exact key after ${retryDelaysMs.length + 1} attempts`);
  }

  // Cache version includes the exact path list. Restore with the same path
  // used by saveCache; a different temporary path produces a different version
  // and the cache service rejects the request with HTTP 400.
  const verificationRoot = await mkdtemp(join(tmpdir(), "nav-cache-verify-"));
  const originalPath = join(verificationRoot, "original");
  const absoluteCachePath = resolve(cachePath);
  let originalMoved = false;
  try {
    const expected = await fileManifest(cachePath);
    await rename(absoluteCachePath, originalPath);
    originalMoved = true;

    // Keep the identical relative path argument so @actions/cache computes
    // the same cache version. The original data is safely staged outside it.
    const matchedKey = await restoreCache([cachePath], key);
    if (!matchedKey) {
      throw new Error("IMMEDIATE_RESTORE_MISS: saveCache completed but the same key could not be restored");
    }
    const actual = await fileManifest(cachePath);
    if (JSON.stringify(actual) !== JSON.stringify(expected)) {
      throw new Error(
        `IMMEDIATE_RESTORE_MISMATCH: expected_files=${expected.length} restored_files=${actual.length}`
      );
    }
    process.stdout.write(
      `SAVED_VERIFIED\nVERIFY key=${matchedKey} files=${actual.length} bytes=${actual.reduce((sum, item) => sum + item.size, 0)}\n`
    );
  } finally {
    // Restore the caller's original candidate output even when verification fails.
    await rm(absoluteCachePath, { recursive: true, force: true });
    if (originalMoved) {
      await rename(originalPath, absoluteCachePath);
    }
    await rm(verificationRoot, { recursive: true, force: true });
  }
}
