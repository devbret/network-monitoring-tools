export function parseSeries(raw, key) {
  return raw.map((d) => ({
    timestamp: new Date(d.timestamp * 1000),
    value: d[key] === null || d[key] === undefined ? null : +d[key],
  }));
}
