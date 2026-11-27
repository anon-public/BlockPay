import { KeyboardAvoidingView, Platform } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { Render } from "../src/engine/render";
import { useTree } from "../src/engine/hydrate";
import { C } from "../src/theme";
import {View,Text} from 'react-native';

export default function Dashboard() {
  const tree = useTree("dashboard"); 
  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: C.bg }}>
      {/* <KeyboardAvoidingView style={{ flex: 1 }} behavior={Platform.OS === "ios" ? "padding" : undefined}> */}
        {tree ? <Render node={tree} /> : null}
{/* 
        <View>
          <Text>SAMPLE DASHBOARD</Text>
        </View> */}
      {/* </KeyboardAvoidingView> */}
    </SafeAreaView>
  );
}
