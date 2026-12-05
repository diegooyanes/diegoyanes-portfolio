"""Validate local links and basic accessibility requirements in index.html."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"


class PortfolioParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.anchors: list[str] = []
        self.local_references: list[str] = []
        self.images_without_alt: list[str] = []
        self.project_articles = 0
        self.in_projects = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)

        if element_id := attributes.get("id"):
            self.ids.add(element_id)
            if element_id == "projects":
                self.in_projects = True

        if tag == "article" and self.in_projects:
            self.project_articles += 1

        if tag == "a" and (href := attributes.get("href")):
            if href.startswith("#"):
                self.anchors.append(href)

        for attribute in ("src", "href"):
            if reference := attributes.get(attribute):
                parsed = urlparse(reference)
                if not parsed.scheme and not reference.startswith(("#", "//")):
                    self.local_references.append(unquote(parsed.path))

        if tag == "img" and "alt" not in attributes:
            self.images_without_alt.append(attributes.get("src", "<unknown>"))

    def handle_endtag(self, tag: str) -> None:
        if tag == "section" and self.in_projects:
            self.in_projects = False


def main() -> int:
    parser = PortfolioParser()
    parser.feed(INDEX.read_text(encoding="utf-8"))

    missing_anchors = [anchor for anchor in parser.anchors if anchor[1:] not in parser.ids]
    missing_files = [
        reference
        for reference in parser.local_references
        if not (ROOT / reference).is_file()
    ]

    checks = {
        "missing anchor targets": missing_anchors,
        "missing local files": missing_files,
        "images without alt text": parser.images_without_alt,
        "project count is not three": [] if parser.project_articles == 3 else [parser.project_articles],
    }

    failed = False
    for label, problems in checks.items():
        print(f"{label}: {problems or 'none'}")
        failed = failed or bool(problems)

    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
