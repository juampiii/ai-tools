"""Turns the HTML of a tracker field into plain text."""

import re
from html.parser import HTMLParser

# A field may already be plain text or Markdown, where a "<" means nothing special.
_HTML_TAG = re.compile(
    r"</?(p|div|br|ul|ol|li|h[1-6]|span|table|tr|td|strong|em|b|i|a|img)\b", re.I
)
_BLOCK_TAGS = {"p", "div", "br", "li", "tr", "ul", "ol", "table"} | {f"h{n}" for n in range(1, 7)}


class _TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in _BLOCK_TAGS:
            self.parts.append("\n")
        if tag == "li":
            self.parts.append("- ")

    def handle_endtag(self, tag: str) -> None:
        if tag in _BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        self.parts.append(data)


def html_to_text(value: str) -> str:
    if not _HTML_TAG.search(value):
        return value.strip()
    parser = _TextExtractor()
    parser.feed(value)
    parser.close()
    lines = (" ".join(line.split()) for line in "".join(parser.parts).splitlines())
    return "\n".join(line for line in lines if line)
