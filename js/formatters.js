export const formatters = {
  bytes: d3.format(".3~s"),
  percent: (v) => `${v.toFixed(1)}%`,
  count: d3.format(","),
  ms: (v) => (v == null ? "-" : `${v.toFixed(1)} ms`),
};

export const yTickFormat = {
  bytes: d3.format(".2~s"),
  percent: (v) => `${v}%`,
  count: d3.format(","),
  ms: (v) => `${v} ms`,
};
