import { createHash } from "node:crypto";
import { mkdtemp, readdir, readFile, rm } from "node:fs/promises";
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
  process.stdout.write(matchedKey ? "HIT\\n" : "MISS\\n");
} else {
  try {
    await saveCache([cachePath], key);
  } catch (error) {
    if (error?.name === "CacheAlreadyExistsError") {
      process.stdout.write("EXISTS\\n");
      process.exit(0);
    }
    throw error;
  }

  // Verify the committed entry independently of the source directory.
  const verificationRoot = await mkdtemp(join(tmpdir(), "nav-cache-verify-"));
  const restoredPath = join(verificationRoot, "restored");
  try {
    const expected = await fileManifest(cachePath);
    const matchedKey = await restoreCache([restoredPath], key);
    if (!matchedKey) {
      throw new Error("IMMEDIATE_RESTORE_MISS: saveCache completed but the same key could not be restored");
    }
    const actual = await fileManifest(restoredPath);
    if (JSON.stringify(actual) !== JSON.stringify(expected)) {
      throw new Error(
        `IMMEDIATE_RESTORE_MISMATCH: expected_files=${expected.length} restored_files=${actual.length}`
      );
    }
    process.stdout.write(
      `SAVED_VERIFIED\\nVERIFY key=${matchedKey} files=${actual.length} bytes=${actual.reduce((sum, item) => sum + item.size, 0)}\\n`
    );
  } finally {
    await rm(verificationRoot, { recursive: true, force: true });
  }
}
