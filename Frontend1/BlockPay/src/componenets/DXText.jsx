import { Text } from "react-native";
import { C } from "../theme";

const V = {
  title: { fontSize: 28, fontWeight: "700", color: C.text },
  body: { fontSize: 16, color: C.text },
  muted: { fontSize: 14, color: C.mute, marginTop: 8 },
};

export default function DXText({ text, variant = "body", style }) {
  return <Text style={[V[variant] ?? V.body, style]}>{text}</Text>;
}
