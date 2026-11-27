import * as SecureStore from "expo-secure-store";

// Keychain and Keystore backed. Tokens only, never schemas or drafts.
export const token = {
  get: () => SecureStore.getItemAsync("authToken").catch(() => null),
  set: (v) => SecureStore.setItemAsync("authToken", v),
  clear: () => SecureStore.deleteItemAsync("authToken").catch(() => {}),
};
