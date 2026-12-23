import { LinearGradient } from "expo-linear-gradient";
import { Animated, Pressable, StyleSheet, Text, View } from "react-native";

export function Home({ pulse }) {
  Animated.loop(Animated.timing(pulse, { toValue: 1, duration: 800, useNativeDriver: true })).start();
  return (
    <View style={styles.screen}>
      <LinearGradient colors={["#6366f1", "#a855f7"]} style={styles.hero}>
        <Text allowFontScaling={false} style={styles.title}>Welcome back, Maya! 👋</Text>
      </LinearGradient>
      <View style={styles.card}><Text style={styles.stat}>1,000</Text></View>
      <Pressable><Text>Learn more</Text></Pressable>
    </View>
  );
}

const styles = StyleSheet.create({
  screen: { flex: 1, backgroundColor: "#000" },
  hero: { paddingHorizontal: 22, borderRadius: 28 },
  title: { fontSize: 27 },
  card: { elevation: 12, padding: 16 },
  stat: { fontSize: 31 },
});
