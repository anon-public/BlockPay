import AsyncStorage from "@react-native-async-storage/async-storage";

// Flags and small JSON values. Never put secrets here.
export const kv = {
  async get(k, fallback = null) {
    try { const v = await AsyncStorage.getItem(k); return v == null ? fallback : JSON.parse(v); }
    catch { return fallback; }
  },
  set: (k, v) => AsyncStorage.setItem(k, JSON.stringify(v)).catch(() => {}),
  del: (k) => AsyncStorage.removeItem(k).catch(() => {}),
};
