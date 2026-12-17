"""CLI for Minibrowser."""

from __future__ import annotations

import argparse
from pathlib import Path

from .css import apply_css, parse_css
from .html_parser import parse_html
from .render import render_ascii, render_png


def main(argv=None):
    parser = argparse.ArgumentParser(prog="minibrowser")
    parser.add_argument("input", help="HTML file")
    parser.add_argument("--css", default=None, help="CSS file")
    parser.add_argument("--png", default=None, help="Output PNG path")
    parser.add_argument("--ascii", action="store_true", help="Print ASCII render")
    args = parser.parse_args(argv)

    html = Path(args.input).read_text(encoding="utf-8")
    root = parse_html(html)
    if args.css:
        css = Path(args.css).read_text(encoding="utf-8")
        apply_css(root, parse_css(css))
    if args.png:
        render_png(root, args.png)
        print(f"rendered {args.png}")
    if args.ascii or not args.png:
        print(render_ascii(root), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())