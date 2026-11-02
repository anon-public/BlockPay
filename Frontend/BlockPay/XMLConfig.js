import { XMLParser } from "fast-xml-parser"

export const xmlParserConfig = {
  ignoreAttributes: false,
  preserveOrder: true,
  attributeNamePrefix: "",
  allowBooleanAttributes: true,
  parseTagValue: false, // We will handle type conversion in the hydration layer
  parseAttributeValue: false
}

export const uiParser = new XMLParser(xmlParserConfig)

export const SAMPLE_ENTERPRISE_SCHEMA = `
<ScrollView style="flex:1; backgroundColor:#f8f9fa; padding:16;">
    <View style="marginBottom:24;">
        <Text style="fontSize:22; fontWeight:bold; color:#333;">Bitcoin Wallet Portal</Text>
    </View>
    <View style="backgroundColor:#ffffff; padding:16; borderRadius:8; elevation:2;">
        <DXTextBox id="fromAddress" label="From Address" placeholder="Enter your Base58 Address" />
        <DXTextBox id="amount" label="Amount (BTC)" placeholder="0.00" />
        <DXButton label="Send Transaction" onPress="submitTransaction" style="marginTop:16; backgroundColor:#007bff; borderRadius:6;" />
    </View>
    <View style="marginTop:24;">
        <DXDataGrid id="txHistory" dataSourceUrl="https://api.blockchain.local/v1/tx" columns="date,amount,status" />
    </View>
</ScrollView>
`
