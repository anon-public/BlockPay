import { View } from "react-native";
import { C } from "../theme";

export default function DXView({ children, style }) {
  return <View style={[{ flex: 1, padding: 20, gap: 14, backgroundColor: C.bg }, style]}>{children}</View>;
}
