import { memo, useCallback, useMemo } from "react";
import { FlatList, Pressable, Text } from "react-native";
import { useCachedFetch } from "../hooks/useChachedFetch";
import { C, mono } from "../theme";

const Row = memo(function Row({ item, cols, onRowClick }) {
  return (
    <Pressable onPress={() => onRowClick?.(item)}
      style={{ flexDirection: "row", paddingVertical: 12, borderBottomWidth: 1, borderColor: C.line }}>
      {cols.map((c) => <Text key={c} style={[{ flex: 1, color: C.text }, mono]}>{String(item[c] ?? "")}</Text>)}
    </Pressable>
  );
});

// XML: ttl is in seconds, for example ttl="30".
export default function DXDataGrid({ dataSourceUrl, columns, onRowClick, ttl = 60 }) {
  const cols = useMemo(() => columns.split(",").map((c) => c.trim()), [columns]);
  const { data, loading, stale, error, reload } = useCachedFetch(dataSourceUrl, { ttl: ttl * 1000 });
  const renderItem = useCallback(({ item }) => <Row item={item} cols={cols} onRowClick={onRowClick} />, [cols, onRowClick]);
  return (
    <FlatList
      data={data}
      renderItem={renderItem}
      keyExtractor={(_, i) => String(i)}
      refreshing={loading}
      onRefresh={reload}
      ListHeaderComponent={stale ? <Text style={{ color: C.mute, paddingBottom: 8 }}>Showing saved data. Pull down to refresh.</Text> : null}
      ListEmptyComponent={
        <Text style={{ color: error ? C.bad : C.mute, paddingVertical: 16 }}>
          {error ? `Could not load data (${error}). Pull down to retry.` : loading ? "" : "No transactions yet."}
        </Text>
      }
    />
  );
}
