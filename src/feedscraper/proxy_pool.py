from __future__ import annotations

import time
from dataclasses import dataclass


@dataclass
class ProxyNode:
    url: str
    failures: int = 0
    cooldown_until: float = 0.0
    avg_ms: float = 150.0


class ProxyPool:
    def __init__(self, urls: list[str], base_cooldown_sec: float = 20.0) -> None:
        self._nodes = [ProxyNode(u) for u in urls]
        self._cooldown = base_cooldown_sec

    def pick(self, now: float | None = None) -> ProxyNode | None:
        t = time.monotonic() if now is None else now
        healthy = [n for n in self._nodes if t >= n.cooldown_until]
        if not healthy:
            return None
        return min(healthy, key=lambda n: (n.failures, n.avg_ms))

    def mark_ok(self, url: str, elapsed_ms: float) -> None:
        for n in self._nodes:
            if n.url == url:
                n.failures = 0
                n.cooldown_until = 0.0
                n.avg_ms = round(0.7 * n.avg_ms + 0.3 * max(1.0, elapsed_ms), 2)
                return

    def mark_bad(self, url: str, now: float | None = None) -> None:
        t = time.monotonic() if now is None else now
        for n in self._nodes:
            if n.url == url:
                n.failures += 1
                n.cooldown_until = t + min(600.0, self._cooldown * (2 ** min(n.failures - 1, 4)))
                return
