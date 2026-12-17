"""HTML parser for Minibrowser."""

from __future__ import annotations

from html.parser import HTMLParser

from .dom import Element, Text


class _Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Element("document", {}, [])
        self.stack = [self.root]
        self.void = {"br", "hr", "img", "input", "meta", "link"}

    def handle_starttag(self, tag, attrs):
        el = Element(tag.lower(), dict(attrs), [])
        self.stack[-1].children.append(el)
        if tag.lower() not in self.void:
            self.stack.append(el)

    def handle_startendtag(self, tag, attrs):
        el = Element(tag.lower(), dict(attrs), [])
        self.stack[-1].children.append(el)

    def handle_endtag(self, tag):
        tag = tag.lower()
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                self.stack = self.stack[:i]
                break

    def handle_data(self, data):
        if data.strip():
            self.stack[-1].children.append(Text(data))


def parse_html(html: str) -> Element:
    p = _Parser()
    p.feed(html)
    return p.root