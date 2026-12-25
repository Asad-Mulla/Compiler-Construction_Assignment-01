"""Token definitions for TalkCode."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Token:
    type: str
    value: str
    line: int
    column: int

    def __str__(self):
        return f"{self.type:<12} {self.value!r:<18} line={self.line:<3} col={self.column}"
