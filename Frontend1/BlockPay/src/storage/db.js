import * as SQLite from "expo-sqlite";

// Append only. Each entry runs once, tracked by PRAGMA user_version.
const MIGRATIONS = [
  `CREATE TABLE schema_cache (
     screen_key TEXT PRIMARY KEY, xml TEXT NOT NULL, version INTEGER NOT NULL,
     renderer INTEGER NOT NULL, fetched_at INTEGER NOT NULL);
   CREATE TABLE api_cache (
     url TEXT PRIMARY KEY, body TEXT NOT NULL, fetched_at INTEGER NOT NULL);`,
];

async function migrate(db) {
  const row = await db.getFirstAsync("PRAGMA user_version");
  for (let i = row?.user_version ?? 0; i < MIGRATIONS.length; i++) {
    await db.execAsync(MIGRATIONS[i]);
    await db.execAsync(`PRAGMA user_version = ${i + 1}`);
  }
}

let dbPromise;
export const getDb = () =>
  (dbPromise ??= SQLite.openDatabaseAsync("dx.db").then(async (db) => {
    await db.execAsync("PRAGMA journal_mode = WAL");
    await migrate(db);
    return db;
  }));
