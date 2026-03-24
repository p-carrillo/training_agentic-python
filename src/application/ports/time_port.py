from typing import Protocol


class TimePort(Protocol):
    @property
    def delta_ms(self) -> int:
        ...

    def tick(self) -> None:
        ...
