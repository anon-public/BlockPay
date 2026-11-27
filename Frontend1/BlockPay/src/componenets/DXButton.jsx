import { useState } from "react";
import { Pressable, Text, ActivityIndicator } from "react-native";
import { C } from "../theme";

export default function DXButton({ label, onPress }) {
  const [busy, setBusy] = useState(false);
  // Busy lock prevents double submits on money actions.
  const press = async () => {
    if (busy) return;
    setBusy(true);
    try { await onPress?.(); } finally { setBusy(false); }
  };
  return (
    <Pressable onPress={press} disabled={busy} accessibilityRole="button"
      style={{ backgroundColor: C.accent, opacity: busy ? 0.6 : 1, padding: 16, borderRadius: 10, alignItems: "center" }}>
      {busy ? <ActivityIndicator color={C.bg} /> : <Text style={{ color: C.bg, fontSize: 16, fontWeight: "700" }}>{label}</Text>}
    </Pressable>
  );
}
