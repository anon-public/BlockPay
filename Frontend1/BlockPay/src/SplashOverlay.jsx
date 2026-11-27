import { useEffect } from "react";
import { StyleSheet } from "react-native";
import Animated, { FadeOut, useSharedValue, useAnimatedStyle, withSpring, withDelay, withTiming } from "react-native-reanimated";
import { C } from "./theme";

const INTRO_MS = 1000;

export default function SplashOverlay({ onReady, onIntroDone }) {
  const scale = useSharedValue(0.5);
  const tag = useSharedValue(0);

  useEffect(() => {
    scale.value = withSpring(1, { damping: 10, stiffness: 120 });
    tag.value = withDelay(500, withTiming(1, { duration: 500 }));
    const t = setTimeout(onIntroDone, INTRO_MS); // fixed duration, no worklet callback needed
    return () => clearTimeout(t);
  }, []);

  const logoStyle = useAnimatedStyle(() => ({ transform: [{ scale: scale.value }] }));
  const tagStyle = useAnimatedStyle(() => ({ opacity: tag.value }));

  return (
    <Animated.View style={s.wrap} onLayout={onReady} exiting={FadeOut.duration(400)}>
      <Animated.Image source={require("../assets/icon.png")} style={[s.logo, logoStyle]} />
      <Animated.Text style={[s.tag, tagStyle]}>Your wallet, your rules</Animated.Text>
    </Animated.View>
  );
}

const s = StyleSheet.create({
  wrap: { ...StyleSheet.absoluteFillObject, backgroundColor: C.bg, alignItems: "center", justifyContent: "center", zIndex: 99 },
  logo: { width: 160, height: 160 },
  tag: { color: C.text, marginTop: 16, fontSize: 16 },
});
