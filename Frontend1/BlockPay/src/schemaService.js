import { API, RENDERER_VERSION } from "./config";
import { setSchema, FALLBACK_XML } from "./engine/hydrate";
import { readSchema, writeSchema, dropSchema } from "./storage/schemaCache";

const KEY = "dashboard";

// Backend sends { version, minRenderer, xml }.
async function fetchEnvelope(ms) {
  const ac = new AbortController();
  const timer = setTimeout(() => ac.abort(), ms);
  try {
    const res = await fetch(`${API}/api/schema/${KEY}`, { signal: ac.signal });
    return res.ok ? await res.json() : null;
  } finally { clearTimeout(timer); }
}

// Returns true when a valid schema is now live. Skips work when the version is unchanged.
export async function refresh(ms, knownVersion) {
  try {
    const env = await fetchEnvelope(ms);
    if (!env || (env.minRenderer ?? 0) > RENDERER_VERSION) return false; // app too old for this schema
    if (env.version === knownVersion) return true;
    if (!setSchema(KEY, env.xml)) return false;                          // swaps the live tree
    await writeSchema(KEY, env.xml, env.version, RENDERER_VERSION);
    return true;
  } catch { return false; }
}

// Cache first, then network, then bundled.
export async function loadSchema() {
  const cached = await readSchema(KEY).catch(() => null);
  if (cached && cached.renderer !== RENDERER_VERSION) {
    await dropSchema(KEY).catch(() => {});                               // renderer changed: cached XML may not fit
  } else if (cached && setSchema(KEY, cached.xml)) {
    refresh(6000, cached.version);                                       // background revalidate, not awaited
    return "cache";
  }
  if (await refresh(2500)) return "network";
  setSchema(KEY, FALLBACK_XML);
  return "bundled";
}
