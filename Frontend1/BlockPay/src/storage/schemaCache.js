import { getDb } from "./db";

export async function readSchema(key) {
  const db = await getDb();
  return db.getFirstAsync(
    "SELECT xml, version, renderer, fetched_at AS fetchedAt FROM schema_cache WHERE screen_key = ?", key);
}

export async function writeSchema(key, xml, version, renderer) {
  const db = await getDb();
  await db.runAsync(
    "INSERT OR REPLACE INTO schema_cache (screen_key, xml, version, renderer, fetched_at) VALUES (?, ?, ?, ?, ?)",
    key, xml, version, renderer, Date.now());
}

export async function dropSchema(key) {
  const db = await getDb();
  await db.runAsync("DELETE FROM schema_cache WHERE screen_key = ?", key);
}
