import { metrics } from "./metrics.js";
import { yTickFormat } from "./formatters.js";
import { charts, x } from "./charts.js";
import { parseSeries } from "./series.js";
import { setValueText } from "./values.js";

async function update() {
  try {
    const data = await d3.json("/api/metrics");
    if (!Array.isArray(data) || data.length === 0) return;

    const timestamps = data.map((d) => new Date(d.timestamp * 1000));
    x.domain(d3.extent(timestamps));

    metrics.forEach((m) => {
      const chart = charts[m.id];
      const series = parseSeries(data, m.key);

      const maxVal =
        d3.max(series, (d) =>
          d.value == null || Number.isNaN(d.value) ? undefined : d.value,
        ) ?? 0;

      const paddedMax = maxVal === 0 ? 1 : maxVal * 1.15;

      if (m.kind === "percent") {
        chart.y.domain([0, 100]);
      } else {
        chart.y.domain([0, paddedMax]).nice();
      }

      chart.g.select(`.line.${m.id}`).datum(series).attr("d", chart.line);

      chart.g.select(`.axis--x.${m.id}`).call(d3.axisBottom(x).ticks(5));
      chart.g.select(`.axis--y.${m.id}`).call(
        d3
          .axisLeft(chart.y)
          .ticks(5)
          .tickFormat(yTickFormat[m.kind] || d3.format("~s")),
      );

      setValueText(m.id, m.kind, series);
    });
  } catch (err) {
    console.error("Error fetching or parsing data:", err);
  }
}

update();
setInterval(update, 1000);
