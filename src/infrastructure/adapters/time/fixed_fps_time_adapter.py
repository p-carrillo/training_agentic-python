import time

from application.ports.time_port import TimePort


class FixedFpsTimeAdapter(TimePort):
    def __init__(self, fps: int = 60) -> None:
        self._frame_ms = int(1000 / fps)
        self._delta_ms = self._frame_ms
        self._last_tick = time.perf_counter()

    @property
    def delta_ms(self) -> int:
        return self._delta_ms

    def tick(self) -> None:
        now = time.perf_counter()
        elapsed_ms = int((now - self._last_tick) * 1000)
        if elapsed_ms < self._frame_ms:
            time.sleep((self._frame_ms - elapsed_ms) / 1000)
            now = time.perf_counter()
            elapsed_ms = int((now - self._last_tick) * 1000)

        self._delta_ms = max(1, elapsed_ms)
        self._last_tick = now
