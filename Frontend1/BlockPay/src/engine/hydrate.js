import { useSyncExternalStore } from "react";
import { DOMParser } from "@xmldom/xmldom";
import { registry } from "./registry";
import { broker } from "./broker";
import { forms } from "./forms";

const MAX_DEPTH = 20;
const MAX_BYTES = 200000;
// Props that must stay strings (a numeric cast crashes native TextInput).
const STRING_ONLY = new Set(["id", "name", "label", "placeholder", "value", "title", "text", "columns", "dataSourceUrl", "variant", "keyboardType"]);

export const FALLBACK_XML = `<DXView>
  <DXText variant="title" text="Send coins" />
  <DXInput name="fromAddress" label="From" placeholder="Your address" />
  <DXInput name="toAddress" label="To" placeholder="Receiver address" />
  <DXInput name="Amount" label="Amount" placeholder="0.00" keyboardType="numeric" />
  <DXButton label="Send" onPress="submitTransaction" />
</DXView>`;

const cast = (k, v) => {
  if (STRING_ONLY.has(k)) return v;
  if (v === "true") return true;
  if (v === "false") return false;
  return v !== "" && !isNaN(v) ? Number(v) : v;
};

const parseStyle = (s) =>
  Object.fromEntries(
    s.split(";").filter(Boolean).map((p) => {
      const i = p.indexOf(":");
      return [p.slice(0, i).trim(), cast("", p.slice(i + 1).trim())];
    })
  );

function toNode(el, depth) {
  if (depth > MAX_DEPTH || !registry[el.tagName]) {
    if (__DEV__) console.warn(`Skipped node: ${el.tagName}`);
    return null;
  }
  const props = {};
  for (let i = 0; i < el.attributes.length; i++) {
    const { name, value } = el.attributes[i];
    if (name === "style") props.style = parseStyle(value);
    else if (/^on[A-Z]/.test(name)) props[name] = (payload) => broker.fire(value, payload ?? forms.getAll());
    else props[name] = cast(name, value);
  }
  const children = [];
  for (let i = 0; i < el.childNodes.length; i++) {
    const c = el.childNodes[i];
    if (c.nodeType === 1) { const n = toNode(c, depth + 1); if (n) children.push(n); }
  }
  return { type: el.tagName, props, children };
}

// Returns a tree or null. Never throws, so bad payloads cannot blank the app.
export function parseSchema(xml) {
  try {
    if (!xml || xml.length > MAX_BYTES) return null;
    const doc = new DOMParser({ onError: (lvl, msg) => { if (lvl !== "warning") throw new Error(msg); } })
      .parseFromString(xml, "text/xml");
    return doc.documentElement ? toNode(doc.documentElement, 0) : null;
  } catch { return null; }
}

const trees = {};
const subs = new Set();
const subscribe = (f) => { subs.add(f); return () => subs.delete(f); };

export function setSchema(key, xml) {
  const t = parseSchema(xml);
  if (!t) return false;
  trees[key] = t;
  subs.forEach((f) => f());
  return true;
}
export const useTree = (key) => useSyncExternalStore(subscribe, () => trees[key]);
