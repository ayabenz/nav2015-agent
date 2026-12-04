import { restoreCache, saveCache } from "@actions/cache";

const [operation, cachePath, key] = process.argv.slice(2);
if (!["restore", "save"].includes(operation) || !cachePath || !key) {
  throw new Error("Usage: node cache.mjs <restore|save> <path> <key>");
}

if (operation === "restore") {
  const matchedKey = await restoreCache([cachePath], key);
  process.stdout.write(matchedKey ? "HIT\n" : "MISS\n");
} else {
  try {
    await saveCache([cachePath], key);
    process.stdout.write("SAVED\n");
  } catch (error) {
    if (error?.name === "CacheAlreadyExistsError") {
      process.stdout.write("EXISTS\n");
    } else {
      throw error;
    }
  }
}
