import { Platform } from "react-native";

const host = Platform.OS === "android" ? "10.0.2.2" : "localhost";
export const RENDERER_VERSION = 1; // bump when the renderer cannot read older schemas
export const API = (process.env.EXPO_PUBLIC_API_URL ?? `http://${host}:5000`).replace(/\/$/, "");

// Only relative paths or URLs under API are allowed (blocks arbitrary fetch targets from schemas).
export function resolveUrl(p) {
  const u = p.startsWith("/") ? API + p : p;
  if (u !== API && !u.startsWith(API + "/")) throw new Error("Blocked URL");
  return u;
}
