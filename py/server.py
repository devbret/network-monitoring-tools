import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

from py.config import BASE_DIR, METRICS_PATH, STATIC_ROUTES
from py.monitor import network_data, network_data_lock


class DashboardHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "NetworkMonitor/1.0"

    def do_GET(self) -> None:
        path = urlsplit(self.path).path

        if path == METRICS_PATH:
            self._serve_metrics()
        elif path in STATIC_ROUTES:
            self._serve_static(*STATIC_ROUTES[path])
        else:
            self.send_error(HTTPStatus.NOT_FOUND)

    def _serve_metrics(self) -> None:
        with network_data_lock:
            snapshot = list(network_data)

        self._send_bytes(json.dumps(snapshot).encode("utf-8"), "application/json")

    def _serve_static(self, filename: str, content_type: str) -> None:
        try:
            body = (BASE_DIR / filename).read_bytes()
        except OSError:
            self.send_error(HTTPStatus.NOT_FOUND)
            return

        self._send_bytes(body, content_type)

    def _send_bytes(self, body: bytes, content_type: str) -> None:
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        try:
            self.end_headers()
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            self.close_connection = True

    def log_request(self, code="-", size="-") -> None:
        if code == HTTPStatus.OK and urlsplit(self.path).path == METRICS_PATH:
            return
        super().log_request(code, size)


def run_server(host: str = "localhost", port: int = 8500) -> None:
    httpd = ThreadingHTTPServer((host, port), DashboardHandler)
    print(f"Serving http://{host}:{port}/ (metrics at {METRICS_PATH})", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down.", flush=True)
    finally:
        httpd.server_close()