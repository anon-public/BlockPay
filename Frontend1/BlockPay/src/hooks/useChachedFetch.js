import { useCallback, useEffect, useState } from "react";
import { resolveUrl } from "../config";
import { readApi, writeApi } from "../storage/apiCache";

// Cache aside plus stale while revalidate.
// Fresh hit: no network. Stale hit: show it, refetch. Fetch failure: keep stale data and flag it.
export function useCachedFetch(path, { ttl = 60000 } = {}) {
  const [s, set] = useState({ data: [], loading: true, stale: false, error: null });

  const load = useCallback(async (force, signal) => {
    let url;
    try { url = resolveUrl(path); }
    catch (e) { return set({ data: [], loading: false, stale: false, error: e.message }); }

    const hit = await readApi(url).catch(() => null);
    let cached = null;
    try { cached = hit ? JSON.parse(hit.body) : null; } catch {}
    const age = cached ? Date.now() - hit.fetchedAt : Infinity;

    if (cached) set({ data: cached, loading: force || age > ttl, stale: age > ttl, error: null });
    if (cached && age <= ttl && !force) return;

    set((p) => ({ ...p, loading: true }));
    try {
      const res = await fetch(url, { signal });
      if (!res.ok) throw new Error(`Server returned ${res.status}`);
      const body = await res.text();
      const data = JSON.parse(body);
      writeApi(url, body).catch(() => {});
      set({ data, loading: false, stale: false, error: null });
    } catch (e) {
      if (e.name === "AbortError") return;
      set((p) => ({ ...p, loading: false, stale: Boolean(cached), error: cached ? null : e.message }));
    }
  }, [path, ttl]);

  useEffect(() => { const ac = new AbortController(); load(false, ac.signal); return () => ac.abort(); }, [load]);
  return { ...s, reload: () => load(true) };
}
