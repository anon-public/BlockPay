import { KeyboardAvoidingView, Platform } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";
import { Render } from "../src/engine/render";
import { useTree } from "../src/engine/hydrate";
import { C } from "../src/theme";
import {View,Text, Image} from 'react-native';

export default function Dashboard() {
  const tree = useTree("dashboard"); 
  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: C.bg }}>

       <View style = { {marginHorizontal: 16, marginVertical: 10, borderRadius: 12, overflow: 'hidden'}} >
        <Image 
        source={require('../assets/logo-banner.png')}
        style={{ width: '100%',height: '22%' }}
        resizeMode='none'
        />
      </View>
        {tree ? <Render node={tree} /> : null}

    </SafeAreaView>
  );
}
