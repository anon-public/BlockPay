import { memo, useSyncExternalStore } from "react";
import { View, Text, TextInput } from "react-native";
import { forms } from "../engine/forms";
import { C, mono } from "../theme";

export default memo(function DXInput({ name, label, placeholder, keyboardType }) {
  // Controlled by the store, so drafts restore and reset clears the field.
  const value = useSyncExternalStore(forms.subscribe, () => forms.get(name) ?? "");
  return (
    <View style={{ gap: 6 }}>
      {label ? <Text style={{ color: C.mute, fontSize: 13 }}>{label}</Text> : null}
      <TextInput
        value={value}
        onChangeText={(t) => forms.set(name, t)}
        placeholder={placeholder}
        placeholderTextColor={C.mute}
        keyboardType={keyboardType}
        autoCapitalize="none"
        autoCorrect={false}
        accessibilityLabel={label ?? name}
        style={[{ backgroundColor: C.card, borderColor: C.line, borderWidth: 1, borderRadius: 10,
          padding: 14, color: C.text, fontSize: 17 }, mono]}
      />
    </View>
  );
});
