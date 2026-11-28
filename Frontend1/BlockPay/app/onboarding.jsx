import { useRef, useState, useCallback } from "react";
import { View, Text, FlatList, Pressable, useWindowDimensions,Image } from "react-native";
import { useRouter } from "expo-router";
import { SafeAreaView } from "react-native-safe-area-context";
import { completeOnboarding } from "../src/session";
import { C } from "../src/theme";

const SLIDES = [
  { id: "1", title: "Send money", body: "Fast transfers." },
  { id: "2", title: "Track everything", body: "Live dashboard." },
  { id: "3", title: "You are in control", body: "Secure by design." },
];

export default function Onboarding({navigation}) {
  const { width } = useWindowDimensions();
  const router = useRouter();
  const list = useRef(null);
  const [index, setIndex] = useState(0);
  const last = index === SLIDES.length - 1;

  const next = async () => {
    if (!last) {
       list.current?.scrollToIndex({
      index: index + 1,
      animated: true,
    });
    return;
    }
   try {
    await completeOnboarding();
    router.replace('/');
  } 
  catch (error) {
  }

    };

  const renderItem = useCallback(({ item }) => (
    <View style={{ width, justifyContent: "center", alignItems: "center", padding: 32, gap: 10 }}>
      <Text style={{ fontSize: 30, fontWeight: "700", color: C.text }}>{item.title}</Text>
      <Text style={{ fontSize: 16, color: C.mute }}>{item.body}</Text>
    </View>
  ), [width]);

  return (
    <SafeAreaView style={{ flex: 1, backgroundColor: C.bg }}>
       <View style = { {marginHorizontal: 16, marginVertical: 10, borderRadius: 12, overflow: 'hidden'}} >
        <Image 
        source={require('../assets/logo-banner.png')}
        style={{ width: '100%',height: '22%' }}
        resizeMode='none'
        />
      </View>

      <FlatList
        ref={list} data={SLIDES} horizontal pagingEnabled showsHorizontalScrollIndicator={false}
        keyExtractor={(s) => s.id} renderItem={renderItem}
        getItemLayout={(_, i) => ({ length: width, offset: width * i, index: i })}
        onMomentumScrollEnd={(e) => setIndex(Math.round(e.nativeEvent.contentOffset.x / width))}
      />
      <View style={{ flexDirection: "row", justifyContent: "center", marginBottom: 12 }}>
        {SLIDES.map((s, i) => (
          <View key={s.id} style={{ width: i === index ? 22 : 8, height: 8, borderRadius: 4, margin: 4,
            backgroundColor: i === index ? C.accent : C.line }} />
        ))}
      </View>
      <Pressable onPress={next} accessibilityRole="button"
        style={{ backgroundColor: C.accent, margin: 20, padding: 16, borderRadius: 10, alignItems: "center" }}>
        <Text style={{ color: C.bg, fontSize: 16, fontWeight: "700" }}>{last ? "Get started" : "Next"}</Text>
      </Pressable>
    </SafeAreaView>
  );
}
