import logging
import threading

from py.config import (
    CONNECTION_SCAN_INTERVAL_SECONDS,
    LATENCY_HOST,
    LATENCY_PORT,
    LATENCY_TIMEOUT_SECONDS,
    MONITOR_INTERVAL_SECONDS,
)
from py.connections import ConnectionCounter
from py.latency import LatencyProbe
from py.monitor import monitor_network
from py.server import run_server


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

    probe = LatencyProbe(LATENCY_HOST, LATENCY_PORT, LATENCY_TIMEOUT_SECONDS)
    connections = ConnectionCounter(CONNECTION_SCAN_INTERVAL_SECONDS, probe)

    threading.Thread(target=connections.run, daemon=True).start()
    threading.Thread(
        target=monitor_network,
        args=(MONITOR_INTERVAL_SECONDS, probe, connections),
        daemon=True,
    ).start()
    run_server()


if __name__ == "__main__":
    main()