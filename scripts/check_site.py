#!/usr/bin/env python3
"""Kontrollera HTML, lokala resurser och interna länkar utan nätverksberoenden."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, path: Path) -> None:
        super().__init__(convert_charrefs=True)
        self.path = path
        self.ids: set[str] = set()
        self.references: list[tuple[str, int]] = []
        self.has_doctype = False
        self.has_lang = False
        self.has_title = False
        self.errors: list[str] = []

    def error(self, message: str, line: int | None = None) -> None:
        location = f"{self.path.relative_to(ROOT)}:{line or self.lineno}"
        self.errors.append(f"{location}: {message}")

    def handle_decl(self, decl: str) -> None:
        if decl.lower() == "doctype html":
            self.has_doctype = True

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "html" and attributes.get("lang"):
            self.has_lang = True
        if tag == "title":
            self.has_title = True

        element_id = attributes.get("id")
        if element_id:
            if element_id in self.ids:
                self.error(f"dubblett av id '{element_id}'")
            self.ids.add(element_id)

        for attribute in ("href", "src"):
            value = attributes.get(attribute)
            if value is not None:
                self.references.append((value, self.lineno))


def local_target(source: Path, reference: str) -> Path:
    path = unquote(urlsplit(reference).path)
    if not path:
        return source
    if path.startswith("/"):
        return ROOT / path.lstrip("/")
    return source.parent / path


def main() -> int:
    paths = sorted(
        path for path in ROOT.rglob("*.html") if ".git" not in path.parts
    )
    if not paths:
        print("Inga HTML-filer hittades.", file=sys.stderr)
        return 1

    pages: dict[Path, Page] = {}
    errors: list[str] = []
    for path in paths:
        page = Page(path)
        try:
            page.feed(path.read_text(encoding="utf-8"))
            page.close()
        except (UnicodeError, ValueError) as exc:
            page.error(f"HTML kunde inte läsas: {exc}", 1)
        for required, description in (
            (page.has_doctype, "HTML5-doctype saknas"),
            (page.has_lang, "lang-attribut på <html> saknas"),
            (page.has_title, "<title> saknas"),
        ):
            if not required:
                page.error(description, 1)
        pages[path.resolve()] = page

    checked_references = 0
    for source, page in pages.items():
        for reference, line in page.references:
            reference = reference.strip()
            if not reference:
                page.error("tom länk eller resursreferens", line)
                continue
            parsed = urlsplit(reference)
            if parsed.scheme or parsed.netloc:
                continue

            target = local_target(source, reference).resolve()
            if target != ROOT and ROOT not in target.parents:
                page.error(f"sökvägen lämnar sajten: {reference}", line)
                continue
            if target.is_dir():
                target = target / "index.html"
            if not target.is_file():
                page.error(f"lokal fil saknas: {reference}", line)
                continue

            fragment = unquote(parsed.fragment)
            if fragment and target in pages and fragment not in pages[target].ids:
                page.error(f"ankaret saknas: {reference}", line)
                continue
            checked_references += 1

    for page in pages.values():
        errors.extend(page.errors)
    if errors:
        print("\n".join(dict.fromkeys(errors)), file=sys.stderr)
        return 1

    print(f"Kontrollerade {len(pages)} HTML-filer och {checked_references} lokala referenser.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
