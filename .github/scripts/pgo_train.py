#!/usr/bin/env python3
"""Run pyromark over Markdown files, so that an instrumented build records which code is hot."""

from __future__ import annotations

import io
import sys
from functools import reduce
from operator import or_
from pathlib import Path

import pyromark

NO_OPTIONS = pyromark.Options(0)
ALL_OPTIONS = reduce(
    or_, set(pyromark.Options) - {pyromark.Options.ENABLE_OLD_FOOTNOTES}, NO_OPTIONS
)


def main() -> None:
    paths = sorted(Path(sys.argv[1]).rglob("*.md"))
    if not paths:
        sys.exit(f"No Markdown files in {sys.argv[1]}")
    for path in paths:
        markdown = path.read_text("utf-8")
        for options in (NO_OPTIONS, ALL_OPTIONS):
            pyromark.html(markdown, options=options)
            pyromark.write_html(markdown, io.BytesIO(), options=options)
            pyromark.reference_definitions(markdown, options=options)
            for _ in pyromark.events(markdown, options=options):
                pass
            for _ in pyromark.events_with_range(markdown, options=options):
                pass
        pyromark.html(markdown, highlight=pyromark.Theme.INSPIRED_GITHUB)


if __name__ == "__main__":
    main()
