import { useEffect, useState } from "react";
import { Redirect } from "expo-router";
import {
  View,
  Text,
  ActivityIndicator
} from "react-native";

import { boot } from "../src/boot";

export default function Index() {
  const [route, setRoute] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    let active = true;

    boot()
      .then((result) => {
        if (active) {
          setRoute(result.target);
        }
      })
      .catch((err) => {
        console.error("Boot failed:", err);
        if (active) setError(err.message);
      });

    return () => {
      active = false;
    };
  }, []);

  if (error) {
    return (
      <View style={{ flex: 1, justifyContent: "center", padding: 20 }}>
        <Text>Startup failed: {error}</Text>
      </View>
    );
  }

  if (!route) {
    return (
      <View style={{ flex: 1, justifyContent: "center" }}>
        <ActivityIndicator size="large" />
      </View>
    );
  }

  return <Redirect href={route} />;
}