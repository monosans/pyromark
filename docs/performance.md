# Performance

Time to render [Rust's INSTALL.md](https://raw.githubusercontent.com/rust-lang/rust/refs/tags/1.82.0/INSTALL.md) to HTML 1000 times, on Python 3.15 and a GitHub Actions runner with an AMD EPYC 7763:

| Library        | Version    | Written in | Seconds | Times slower than pyromark |
| -------------- | ---------- | ---------- | ------- | -------------------------- |
| markdown2      | 2.5.6      | Python     | 8.098   | 173                        |
| marko          | 2.2.6      | Python     | 7.619   | 162                        |
| markdown       | 3.11.4     | Python     | 5.819   | 124                        |
| mistletoe      | 1.6.0      | Python     | 5.605   | 120                        |
| markdown-it-py | 4.3.0      | Python     | 3.834   | 82                         |
| mistune        | 3.4.0      | Python     | 3.532   | 75                         |
| cmarkgfm       | 2025.10.22 | C          | 0.138   | 3.0                        |
| comrak         | 0.0.16     | Rust       | 0.123   | 2.6                        |
| pyromark       | 0.10.10    | Rust       | 0.047   | 1                          |

Each library ran once per round, in random order, for 30 rounds. The table shows medians. Each ratio is taken within a round, which limits how much changing load from other programs skews it. cmarkgfm has no wheels for Python 3.15 yet, so it was built from source. markdown-it-pyrs is left out: it has no wheels for Python 3.13 and newer, and a build from source crashes on 3.14.

```python
# pip install cmarkgfm comrak markdown markdown2 markdown-it-py marko mistletoe mistune pyromark requests
import random
import statistics
from importlib.metadata import version
from timeit import timeit

import cmarkgfm
import comrak
import markdown
import markdown2
import markdown_it
import marko
import mistletoe
import mistune
import pyromark
import requests

text = requests.get(
    "https://raw.githubusercontent.com/rust-lang/rust/refs/tags/1.82.0/INSTALL.md"
).text

renderers = {
    "marko": lambda: marko.convert(text),
    "markdown2": lambda: markdown2.markdown(text),
    "mistletoe": lambda: mistletoe.markdown(text),
    "markdown": lambda: markdown.markdown(text),
    "markdown-it-py": lambda: markdown_it.MarkdownIt().render(text),
    "mistune": lambda: mistune.html(text),
    "cmarkgfm": lambda: cmarkgfm.markdown_to_html(text),
    "comrak": lambda: comrak.render_markdown(text),
    "pyromark": lambda: pyromark.html(text),
}
written_in = {"cmarkgfm": "C", "comrak": "Rust", "pyromark": "Rust"}
times = {name: [] for name in renderers}
for _ in range(30):
    for name in random.sample(list(renderers), len(renderers)):
        times[name].append(timeit(renderers[name], number=1000))

for name, seconds in times.items():
    ratio = statistics.median(t / p for t, p in zip(seconds, times["pyromark"], strict=True))
    print(
        f"| {name} | {version(name)} | {written_in.get(name, 'Python')} "
        f"| {statistics.median(seconds):.3f} | {ratio:.1f} |"
    )
```
