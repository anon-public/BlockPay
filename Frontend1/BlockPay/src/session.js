import { kv } from "./storage/kv";
import { token } from "./storage/secure";

export async function readSession() {
  const [launched, t] = await Promise.all([kv.get("hasLaunched"), token.get()]);
  return { onboarded: Boolean(launched), loggedIn: Boolean(t) }; 
}

export const completeOnboarding = () => kv.set("hasLaunched", true);

export function targetRoute(s) {
  return s.onboarded ? "/dashboard" : "/onboarding";
}
