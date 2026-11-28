import { getDb } from "./db";

export async function readApi(url) {
  const db = await getDb();
  return db.getFirstAsync("SELECT body, fetched_at AS fetchedAt FROM api_cache WHERE url = ?", url);
}

export async function writeApi(url, body) {
  const db = await getDb();
  await db.runAsync("INSERT OR REPLACE INTO api_cache (url, body, fetched_at) VALUES (?, ?, ?)", url, body, Date.now());
}

export async function evictApi(maxAgeMs) {
  const db = await getDb();
  await db.runAsync("DELETE FROM api_cache WHERE fetched_at < ?", Date.now() - maxAgeMs);
}
