#!/usr/bin/env python3
"""Lightweight pre-deployment checks for the EMMTEC static website."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    "index.html", "about.html", "study.html", "travel.html",
    "services.html", "contact.html", "privacy.html", "404.html",
]
SENSITIVE_VALUES = ("0801790178", "0801790185", "0796984613")

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []
        self.has_title = False
        self.has_viewport = False
        self.has_main = False
        self.has_form = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title":
            self.has_title = True
        if tag == "meta" and attrs.get("name", "").lower() == "viewport":
            self.has_viewport = True
        if tag == "main":
            self.has_main = True
        if tag == "form":
            self.has_form = True
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        for key in ("href", "src"):
            value = attrs.get(key)
            if value:
                self.links.append(value)

errors = []
parsers = {}
for page in PAGES:
    path = ROOT / page
    if not path.is_file():
        errors.append(f"Missing required page: {page}")
        continue
    content = path.read_text(encoding="utf-8")
    if any(value in content for value in SENSITIVE_VALUES):
        errors.append(f"Sensitive bank account number found in {page}")
    parser = PageParser()
    try:
        parser.feed(content)
    except Exception as exc:
        errors.append(f"HTML parsing failed for {page}: {exc}")
    parsers[page] = parser
    if not parser.has_title:
        errors.append(f"Missing title element: {page}")
    if not parser.has_viewport:
        errors.append(f"Missing viewport meta: {page}")
    if not parser.has_main:
        errors.append(f"Missing main landmark: {page}")

for page, parser in parsers.items():
    for link in parser.links:
        parsed = urlsplit(link)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        target = (ROOT / page).parent / parsed.path
        target = target.resolve()
        if not target.exists():
            errors.append(f"{page}: missing local target {link}")
        elif parsed.fragment and target.suffix.lower() in (".html", ".htm"):
            target_page = target.relative_to(ROOT).as_posix()
            target_parser = parsers.get(target_page)
            if target_parser and parsed.fragment not in target_parser.ids:
                errors.append(f"{page}: missing anchor #{parsed.fragment} in {target_page}")

if "contact.html" in parsers:
    contact = (ROOT / "contact.html").read_text(encoding="utf-8")
    if "data-mailto-form" not in contact:
        errors.append("Contact page is missing its disclosed email enquiry form.")
if "travel.html" in parsers:
    travel = (ROOT / "travel.html").read_text(encoding="utf-8")
    for currency in ('value="NGN"', 'value="USD"', 'value="GBP"'):
        if currency not in travel:
            errors.append(f"Travel enquiry is missing currency option {currency}.")

if errors:
    print("Website validation FAILED:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print(f"Website validation passed: {len(parsers)} HTML pages, local links/assets, anchors, currency options and bank-detail hygiene checked.")
