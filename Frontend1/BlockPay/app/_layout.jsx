import { useEffect, useState, useCallback } from "react";
import { View } from "react-native";
import { Stack, useRouter } from "expo-router";
import * as SplashScreen from "expo-splash-screen";
import { boot } from "../src/boot";
import SplashOverlay from "../src/SplashOverlay";
import { C } from "../src/theme";

SplashScreen.preventAutoHideAsync();

export default function RootLayout() {
  const router = useRouter();
  const [target, setTarget] = useState(null);
  const [intro, setIntro] = useState(false);
  const done = Boolean(target) && intro;

  // A boot failure must never trap the user on the splash.
  useEffect(() => { boot().catch(() => ({ target: "/onboarding" })).then((r) => setTarget(r.target)); }, []);
  useEffect(() => { if (done) router.replace(target); }, [done]);

  const onReady = useCallback(() => { SplashScreen.hideAsync(); }, []);
  const onIntroDone = useCallback(() => setIntro(true), []);

  return (
    <View style={{ flex: 1, backgroundColor: C.bg }}>
      <Stack screenOptions={{ headerShown: false, animation: "fade", contentStyle: { backgroundColor: C.bg } }} />
      {!done && <SplashOverlay onReady={onReady} onIntroDone={onIntroDone} />}
    </View>
  );
}
