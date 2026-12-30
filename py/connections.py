import logging
import threading
import time

import psutil

from py.latency import LatencyProbe
from py.utils import is_loopback_address

log = logging.getLogger(__name__)


class ConnectionCounter:
    def __init__(self, interval: float, probe: LatencyProbe | None = None) -> None:
        self.interval = interval
        self.probe = probe
        self._count: int | None = None
        self._lock = threading.Lock()
        self._access_warned = False

    @property
    def count(self) -> int | None:
        with self._lock:
            return self._count

    def scan(self) -> int | None:
        try:
            connections = psutil.net_connections(kind="tcp")
        except psutil.AccessDenied:
            if not self._access_warned:
                log.warning("Cannot list connections without elevated privileges; reporting none")
                self._access_warned = True
            return None

        ignored = self.probe.remote if self.probe is not None else None
        total = 0
        for conn in connections:
            if conn.status != psutil.CONN_ESTABLISHED or not conn.raddr:
                continue
            if is_loopback_address(conn.raddr.ip):
                continue
            if ignored is not None and (conn.raddr.ip, conn.raddr.port) == ignored:
                continue
            total += 1
        return total

    def run(self) -> None:
        while True:
            try:
                count = self.scan()
            except Exception:
                log.exception("Connection scan failed")
                count = None
            with self._lock:
                self._count = count
            time.sleep(self.interval)