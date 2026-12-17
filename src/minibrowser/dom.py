"""DOM model for Minibrowser."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass
class Node:
    pass


@dataclass
class Text(Node):
    text: str


@dataclass
class Element(Node):
    tag: str
    attrs: dict[str, str] = field(default_factory=dict)
    children: list[Node] = field(default_factory=list)
    style: dict[str, str] = field(default_factory=dict)

    def get_attr(self, name: str) -> str | None:
        return self.attrs.get(name)


def walk(node: Node, fn: Callable[[Node], None]) -> None:
    fn(node)
    if isinstance(node, Element):
        for c in node.children:
            walk(c, fn)