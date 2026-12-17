"""Basic CSS parsing and application for Minibrowser."""

from __future__ import annotations

import re

from .dom import Element


def parse_css(css: str) -> list[tuple[str, dict[str, str]]]:
    rules = []
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for block in re.findall(r"([^{}]+)\{([^}]*)\}", css):
        selector = block[0].strip()
        decls = {}
        for decl in block[1].split(";"):
            if ":" in decl:
                k, v = decl.split(":", 1)
                decls[k.strip()] = v.strip()
        for sel in selector.split(","):
            rules.append((sel.strip(), decls))
    return rules


def match_selector(element: Element, selector: str) -> bool:
    selector = selector.strip()
    if selector == "*":
        return True
    if selector.startswith("#"):
        return element.get_attr("id") == selector[1:]
    if selector.startswith("."):
        classes = (element.get_attr("class") or "").split()
        return selector[1:] in classes
    return element.tag == selector


def apply_css(root, rules):
    def visit(node):
        if isinstance(node, Element):
            for sel, decls in rules:
                if match_selector(node, sel):
                    node.style.update(decls)
            for c in node.children:
                visit(c)
    visit(root)