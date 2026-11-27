import "./actions";
import { readSession, targetRoute } from "./session";
import { loadDraft } from "./storage/drafts";
import { evictApi } from "./storage/apiCache";
import { forms } from "./engine/forms";
import { loadSchema } from "./schemaService";

const WEEK = 7 * 24 * 3600 * 1000;

export async function boot() {
  // Session, draft and schema load in parallel. Navigation target comes from the session only.
  const [session, draft] = await Promise.all([readSession(), loadDraft(), loadSchema()]);
  forms.load(draft);
  evictApi(WEEK).catch(() => {}); // housekeeping, never blocks boot
  return { target: targetRoute(session) };
}
