import { kv } from "./storage/kv";
import { token } from "./storage/secure";

// Single navigation authority. Screens never decide routes themselves.
export async function readSession() {
  const [launched, t] = await Promise.all([kv.get("hasLaunched"), token.get()]);
  return { onboarded: Boolean(launched), loggedIn: Boolean(t) }; // Boolean also accepts the old "1" flag
}

export const completeOnboarding = () => kv.set("hasLaunched", true);

export function targetRoute(s) {
  return s.onboarded ? "/dashboard" : "/onboarding";
}
