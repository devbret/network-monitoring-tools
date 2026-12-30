import { metrics } from "./metrics.js";

export const margin = { top: 20, right: 20, bottom: 30, left: 75 };

export const svgSel = (id) => d3.select(`#${id}-chart svg`);

export const width =
  +svgSel("bytes_recv").attr("width") - margin.left - margin.right;

export const height =
  +svgSel("bytes_recv").attr("height") - margin.top - margin.bottom;

export const x = d3.scaleTime().range([0, width]);

export const charts = {};

metrics.forEach((m) => {
  const svg = svgSel(m.id);
  const g = svg
    .append("g")
    .attr("transform", `translate(${margin.left},${margin.top})`);

  const y = d3.scaleLinear().range([height, 0]);

  const line = d3
    .line()
    .defined((d) => d.value != null && !Number.isNaN(d.value))
    .x((d) => x(d.timestamp))
    .y((d) => y(d.value));

  g.append("g")
    .attr("class", `axis axis--x ${m.id}`)
    .attr("transform", `translate(0,${height})`);

  g.append("g").attr("class", `axis axis--y ${m.id}`);

  g.append("path").attr("class", `line ${m.id}`);

  charts[m.id] = { g, y, line, meta: m };
});
