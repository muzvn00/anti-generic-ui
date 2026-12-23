import { FlatList, Pressable, Text, View } from "react-native";
import { space, tabular, touch, type, useColors } from "./tokens";

export function Departures({ stop, departures, onOpen }) {
  const c = useColors();
  return (
    <View style={{ flex: 1, backgroundColor: c.bg, paddingHorizontal: space.screen }}>
      <Text accessibilityRole="header" style={[type.title, { color: c.text }]}>{stop.name}</Text>
      <FlatList
        data={departures}
        ListEmptyComponent={<Text style={[type.body, { color: c.text2 }]}>No more buses tonight. First one at 05:42.</Text>}
        renderItem={({ item }) => (
          <Pressable
            accessibilityRole="button"
            onPress={() => onOpen(item)}
            style={{ minHeight: touch, flexDirection: "row", gap: 12, borderBottomWidth: 1, borderColor: c.line }}
          >
            <Text style={[type.body, tabular, { color: c.text }]}>{item.line}</Text>
            <Text style={[type.body, { flex: 1, color: c.text }]}>{item.destination}</Text>
            <Text style={[type.body, tabular, { color: c.text2 }]}>{item.minutes} min</Text>
          </Pressable>
        )}
      />
    </View>
  );
}
