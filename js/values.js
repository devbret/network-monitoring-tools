import { formatters } from "./formatters.js";

export function setValueText(metricId, kind, series) {
  const el = document.getElementById(`${metricId}-value`);
  if (!el) return;

  const last = series[series.length - 1];
  if (!last) {
    el.textContent = "-";
    return;
  }

  const v = last.value;
  if (v == null || Number.isNaN(v)) {
    el.textContent = "-";
    return;
  }

  if (kind === "bytes") {
    el.textContent = `${formatters.bytes(v)}B/s`;
  } else if (kind === "percent") {
    el.textContent = formatters.percent(v);
  } else if (kind === "count") {
    el.textContent = formatters.count(v);
  } else if (kind === "ms") {
    el.textContent = formatters.ms(v);
  } else {
    el.textContent = String(v);
  }
}
