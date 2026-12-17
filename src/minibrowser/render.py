"""Layout and rendering for Minibrowser."""

from __future__ import annotations

from .dom import Element, Text

BLOCK_TAGS = {"p", "div", "section", "article", "li", "ul", "ol", "body", "html", "document", "h1", "h2", "h3", "h4"}


def _collect_text(node) -> str:
    if isinstance(node, Text):
        return node.text
    if isinstance(node, Element):
        return " ".join(_collect_text(c) for c in node.children)
    return ""


def to_lines(node, indent: int = 0) -> list[str]:
    pad = " " * indent
    if isinstance(node, Text):
        t = node.text.strip()
        return [pad + t] if t else []
    if isinstance(node, Element):
        if node.tag in BLOCK_TAGS:
            lines: list[str] = []
            for child in node.children:
                lines.extend(to_lines(child, indent))
            if node.tag.startswith("h") and lines:
                lines = [ln.upper() for ln in lines]
            lines.append("")
            return lines
        text = _collect_text(node).strip()
        if text:
            return [pad + text]
        lines = []
        for child in node.children:
            lines.extend(to_lines(child, indent))
        return lines
    return []


def render_ascii(root, width: int = 80) -> str:
    lines = to_lines(root)
    out = []
    for line in lines:
        out.append(line[:width])
    return "\n".join(out).strip() + "\n"


def render_png(root, path: str, width: int = 640):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError as exc:
        raise RuntimeError("Pillow is required for PNG rendering") from exc
    lines = to_lines(root)
    font = ImageFont.load_default()
    line_height = 14
    height = max(64, len(lines) * line_height + 20)
    img = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(img)
    y = 10
    for line in lines:
        draw.text((10, y), line[:width], fill="black", font=font)
        y += line_height
    img.save(path)