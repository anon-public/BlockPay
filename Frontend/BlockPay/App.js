import React, { useMemo } from "react"
import { SafeAreaView, StatusBar, Alert } from "react-native"
import { DynamicUIRenderer } from './DynamicUIRendere'
import { SAMPLE_ENTERPRISE_SCHEMA } from './XMLConfig'
import { UIActionBroker } from "./EventBroker"

export default function App() {
  // Initialize the Action Pipeline
  const broker = useMemo(() => {
    const actionBroker = new UIActionBroker()

    // Bind specific app logic to XML action strings
    actionBroker.register("submitTransaction", payload => {
      console.log("Action Payload triggered from XML:", payload)
      Alert.alert(
        "Transaction Executed",
        "The blockchain submit action was successfully routed from the dynamic schema!"
      )
    })

    return actionBroker
  }, [])

  // Global Context (resolves {{tokens}} in the XML)
  const screenContext = {
    username: "Satoshi",
    currentBlock: 814002
  }

  return (
    <SafeAreaView style={{ flex: 1 }}>
      <StatusBar barStyle="dark-content" />
      <DynamicUIRenderer
        xmlSchemaString={SAMPLE_ENTERPRISE_SCHEMA}
        eventBroker={broker}
        screenContextData={screenContext}
      />
    </SafeAreaView>
  )
}
