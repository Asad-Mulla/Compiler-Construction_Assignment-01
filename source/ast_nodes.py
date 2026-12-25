"""Small AST node model and readable tree printer."""
from dataclasses import dataclass, field
from typing import List, Optional, Any

@dataclass
class Node:
    kind: str
    value: Optional[Any] = None
    children: List['Node'] = field(default_factory=list)

    def pretty(self, level=0):
        label = self.kind if self.value is None else f"{self.kind}: {self.value}"
        lines = ["  " * level + label]
        for child in self.children:
            lines.append(child.pretty(level + 1))
        return "\n".join(lines)
