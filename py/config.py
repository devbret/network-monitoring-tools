from pathlib import Path

MAX_SAMPLES = 60
MONITOR_INTERVAL_SECONDS = 1
CONNECTION_SCAN_INTERVAL_SECONDS = 1
LATENCY_HOST = "google.com"
LATENCY_PORT = 443
LATENCY_TIMEOUT_SECONDS = 1.0

BASE_DIR = Path(__file__).resolve().parent.parent
METRICS_PATH = "/api/metrics"

JS_MODULES = (
    "main.js",
    "metrics.js",
    "formatters.js",
    "charts.js",
    "series.js",
    "values.js",
)

STATIC_ROUTES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/index.html": ("index.html", "text/html; charset=utf-8"),
    "/main.css": ("main.css", "text/css; charset=utf-8"),
    **{
        f"/js/{name}": (f"js/{name}", "text/javascript; charset=utf-8")
        for name in JS_MODULES
    },
}