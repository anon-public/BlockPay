import { saveDraft, clearDraft } from "../storage/drafts";

// Form state store keyed by field name. Inputs subscribe, drafts persist.
const values = {};
const subs = new Set();
const emit = () => subs.forEach((f) => f());

export const forms = {
  get: (k) => values[k],
  getAll: () => ({ ...values }),
  set(k, v) { values[k] = v; emit(); saveDraft(values); },
  load(draft) { Object.assign(values, draft); emit(); },
  reset() { for (const k in values) delete values[k]; emit(); clearDraft(); },
  subscribe(f) { subs.add(f); return () => subs.delete(f); },
};
