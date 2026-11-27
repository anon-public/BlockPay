import { kv } from "./kv";

const KEY = "draft:dashboard";
let timer;

export const loadDraft = () => kv.get(KEY, {});

// Debounced: one write after typing pauses, not one per keystroke.
export function saveDraft(values) {
  clearTimeout(timer);
  timer = setTimeout(() => kv.set(KEY, values), 600);
}

export function clearDraft() {
  clearTimeout(timer);
  return kv.del(KEY);
}
