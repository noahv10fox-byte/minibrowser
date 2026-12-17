from minibrowser.html_parser import parse_html
from minibrowser.css import parse_css, apply_css
from minibrowser.render import render_ascii


def test_parse_dom():
    root = parse_html("<h1>Hello</h1><p>World</p>")
    assert root is not None


def test_render_ascii():
    root = parse_html("<h1>Hello</h1><p>World</p>")
    out = render_ascii(root)
    assert "HELLO" in out
    assert "World" in out


def test_css_apply():
    root = parse_html('<p class="x">Hi</p>')
    apply_css(root, parse_css(".x { color: red; }"))
    from minibrowser.dom import Element
    def find(n):
        if isinstance(n, Element) and n.tag == "p":
            return n
        if isinstance(n, Element):
            for c in n.children:
                r = find(c)
                if r: return r
    el = find(root)
    assert el.style.get("color") == "red"