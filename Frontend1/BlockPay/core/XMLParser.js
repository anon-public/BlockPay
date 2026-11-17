import { XMLParser } from "fast-xml-parser";

export const xmlParserConfig = {
  ignoreAttributes: false,
  preserveOrder: true,
  attributeNamePrefix: "",
  allowBooleanAttributes: true,
  parseTagValue: false, // We will handle type conversion in the hydration layer
  parseAttributeValue: false
}

export const uiParser = new XMLParser(xmlParserConfig)

export const DASHBOARD_SCHEME = `
<ScrollView style="flex:1;marginTop:24; backgroundColor:#283d3c; padding:16;">
    <View style="marginBottom:24;">
        <Text style="fontSize:22; fontWeight:bold; color:#ead9d3;">Bitcoin Wallet Portal</Text>
    </View>
    <View style="backgroundColor:#ffffff; padding:16; borderRadius:8; elevation:2;">
        <DXTextBox id="fromAddress" label="From Address" placeholder="Enter your Base58 Address" />
        <DXTextBox id="amount" label="Amount (BTC)" placeholder="0.00" />
        <DXButton label="Send Transaction" onPress="submitTransaction" style="marginTop:16; backgroundColor:#283d3c; borderRadius:6;" />
    </View>
    <h3>Recent Transactions </h3>
    <View style="marginTop:24;">
        <p>Data to be populated</p>
    </View>
</ScrollView>
    `