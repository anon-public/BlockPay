import { Alert } from "react-native";
import { broker } from "./engine/broker";
import { API } from "./config";
import { forms } from "./engine/forms";

// Field names match the existing Flask /wallet route (request.form).
const FIELDS = ["fromAddress", "toAddress", "Amount"];

broker.on("submitTransaction", async (p) => {
  if (FIELDS.some((k) => !String(p[k] ?? "").trim()) || !(Number(p.Amount) > 0)) {
    return Alert.alert("Check the form", "Enter both addresses and an amount above 0.");
  }
  const fd = new FormData(); // no manual headers: RN sets the multipart boundary
  FIELDS.forEach((k) => fd.append(k, String(p[k]).trim()));
  const ac = new AbortController();
  const timer = setTimeout(() => ac.abort(), 8000);
  try {
    const res = await fetch(`${API}/api/send`, { method: "POST", body: fd, signal: ac.signal });
    const out = await res.json().catch(() => ({ ok: false, message: "Unexpected server reply." }));
    if (out.ok) forms.reset(); // clears fields and the saved draft
    Alert.alert(out.ok ? "Sent" : "Not sent", out.message);
  } catch {
    Alert.alert("No connection", "Could not reach the node. Check the server address and that Flask runs on 0.0.0.0.");
  } finally { clearTimeout(timer); }
});

broker.on("openTransaction", (row) => Alert.alert("Transaction", JSON.stringify(row, null, 2)));
