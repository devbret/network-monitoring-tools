import socket
import time


class LatencyProbe:
    def __init__(self, host: str, port: int, timeout: float) -> None:
        self.host = host
        self.port = port
        self.timeout = timeout
        self._target: tuple[int, tuple] | None = None

    @property
    def remote(self) -> tuple[str, int] | None:
        target = self._target
        if target is None:
            return None
        sockaddr = target[1]
        return sockaddr[0], sockaddr[1]

    def _resolve(self) -> tuple[int, tuple] | None:
        try:
            infos = socket.getaddrinfo(self.host, self.port, type=socket.SOCK_STREAM)
        except OSError:
            return None
        if not infos:
            return None
        family, _socktype, _proto, _canonname, sockaddr = infos[0]
        return family, sockaddr

    def measure(self) -> float | None:
        if self._target is None:
            self._target = self._resolve()
            if self._target is None:
                return None

        family, sockaddr = self._target
        start = time.perf_counter()
        try:
            with socket.socket(family, socket.SOCK_STREAM) as sock:
                sock.settimeout(self.timeout)
                sock.connect(sockaddr)
        except OSError:
            self._target = None
            return None
        return (time.perf_counter() - start) * 1000.0