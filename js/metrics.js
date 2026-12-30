export const metrics = [
  {
    id: "bytes_recv",
    key: "bytes_recv",
    label: "Bytes Received",
    kind: "bytes",
  },
  {
    id: "bytes_sent",
    key: "bytes_sent",
    label: "Bytes Sent",
    kind: "bytes",
  },
  { id: "cpu", key: "cpu_percent", label: "CPU", kind: "percent" },
  {
    id: "memory",
    key: "memory_percent",
    label: "Memory",
    kind: "percent",
  },
  {
    id: "connections",
    key: "active_connections",
    label: "Connections",
    kind: "count",
  },
  { id: "latency", key: "latency_ms", label: "Latency", kind: "ms" },
];
