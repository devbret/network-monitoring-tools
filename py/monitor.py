import logging
import threading
import time

import psutil

from py.config import MAX_SAMPLES
from py.connections import ConnectionCounter
from py.latency import LatencyProbe
from py.utils import external_io_counters, loopback_interfaces

log = logging.getLogger(__name__)

network_data: list[dict[str, object]] = []
network_data_lock = threading.Lock()


def monitor_network(
    interval: float,
    probe: LatencyProbe,
    connections: ConnectionCounter,
) -> None:
    loopback = loopback_interfaces()
    previous_sent, previous_recv = external_io_counters(loopback)
    previous_time = time.monotonic()
    psutil.cpu_percent(interval=None)

    while True:
        time.sleep(interval)

        try:
            sent, recv = external_io_counters(loopback)
            now = time.monotonic()
            elapsed = now - previous_time

            metrics: dict[str, object] = {
                "timestamp": time.time(),
                "bytes_sent": round(max(0, sent - previous_sent) / elapsed, 1),
                "bytes_recv": round(max(0, recv - previous_recv) / elapsed, 1),
                "cpu_percent": psutil.cpu_percent(interval=None),
                "memory_percent": psutil.virtual_memory().percent,
                "active_connections": connections.count,
                "latency_ms": probe.measure(),
            }
            previous_sent, previous_recv, previous_time = sent, recv, now
        except Exception:
            log.exception("Metric collection failed; skipping this sample")
            continue

        with network_data_lock:
            network_data.append(metrics)
            if len(network_data) > MAX_SAMPLES:
                network_data.pop(0)