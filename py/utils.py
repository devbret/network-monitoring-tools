import ipaddress
import socket

import psutil


def is_loopback_address(address: str) -> bool:
    try:
        return ipaddress.ip_address(address.split("%", 1)[0]).is_loopback
    except ValueError:
        return False


def loopback_interfaces() -> frozenset[str]:
    names = set()
    for nic, addresses in psutil.net_if_addrs().items():
        for addr in addresses:
            if addr.family in (socket.AF_INET, socket.AF_INET6) and is_loopback_address(addr.address):
                names.add(nic)
                break
    return frozenset(names)


def external_io_counters(exclude: frozenset[str]) -> tuple[int, int]:
    sent = recv = 0
    for nic, counters in psutil.net_io_counters(pernic=True).items():
        if nic in exclude:
            continue
        sent += counters.bytes_sent
        recv += counters.bytes_recv
    return sent, recv