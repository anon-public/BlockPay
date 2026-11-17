import React from "react";

import {
  View,
  Text,
  ScrollView,
  Pressable,
  TextInput,
  StyleSheet
} from "react-native"

const DXTextBox = props => {
    console.log("DXTextBox Mounted With Props:", props)
    return(
        <View style={styles.inputContainer}>
            <Text>{String(props.label ?? "")}</Text>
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
        <Pressable>
            onPress={props.onPress}
            style={[styles.button, props.style]}
            <Text style={styles.buttonText}>{props.label}</Text>
        </Pressable>
        )
}


export const ComponentRegistry = {
  View,
  ScrollView,
  Text,
  DXTextBox,
  DXButton
}

const styles = StyleSheet.create({
  inputContainer: { marginBottom: 12, marginTop: 12 },
  label: { fontSize: 14, color: "#555", marginBottom: 4 },
  input: { borderWidth: 1, borderColor: "#ccc", borderRadius: 4, padding: 8 },
  button: { padding: 12, alignItems: "center" },
  buttonText: { color: "#ead9d3", fontWeight: "bold" },
})
