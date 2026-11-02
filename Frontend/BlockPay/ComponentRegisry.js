import React from "react"
import {
  View,
  Text,
  ScrollView,
  TouchableOpacity,
  TextInput,
  StyleSheet
} from "react-native"

// DevExpress Stubs
const DXTextBox = props => {
  console.log("DXTextBox Mounted With Props:", props)
  return (
    <View style={styles.inputContainer}>
      <Text style={styles.label}>{String(props.label ?? "")}</Text>
      <TextInput
        style={styles.input}
        placeholder={props.placeholder !=  undefined ? String(props.placeholder) : ""}
        editable={!props.disabled}
      />
    </View>
  )
}

const DXButton = props => {
  console.log("DXButton Mounted With Props:", props)
  return (
    <TouchableOpacity
      onPress={props.onPress}
      style={[styles.button, props.style]}
    >
      <Text style={styles.buttonText}>{props.label}</Text>
    </TouchableOpacity>
  )
}

const DXDataGrid = props => {
  console.log("DXDataGrid Mounted With Props:", props)
  return (
    <View style={styles.gridContainer}>
      <Text style={styles.gridTitle}>DataGrid: {props.id}</Text>
      <Text style={styles.gridSubtitle}>Source: {props.dataSourceUrl}</Text>
    </View>
  )
}

// Global Component Dictionary
export const ComponentRegistry = {
  View,
  ScrollView,
  Text,
  DXTextBox,
  DXButton,
  DXDataGrid
}

const styles = StyleSheet.create({
  inputContainer: { marginBottom: 12 },
  label: { fontSize: 14, color: "#555", marginBottom: 4 },
  input: { borderWidth: 1, borderColor: "#ccc", borderRadius: 4, padding: 8 },
  button: { padding: 12, alignItems: "center" },
  buttonText: { color: "#fff", fontWeight: "bold" },
  gridContainer: {
    borderWidth: 1,
    borderColor: "#eee",
    padding: 16,
    borderRadius: 8,
    backgroundColor: "#fafafa"
  },
  gridTitle: { fontWeight: "bold" },
  gridSubtitle: { fontSize: 12, color: "#888", marginTop: 4 }
})
