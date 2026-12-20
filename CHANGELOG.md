# Changelog

[Semantic Versioning](https://semver.org/)

## [0.10.13] - 2026-12-20

- The i686 and armv7 musl wheels are now built with profile-guided optimization too.
- Highlighting code is faster with the i686 and s390x glibc wheels too: the profile-guided optimization now covers the C code that highlights it, as on the other Linux wheels.

## [0.10.12] - 2026-12-19

- Add wheels for Android (ARM64 and x86-64, Python 3.13+), iOS (devices and simulators, Python 3.13+), Pyodide (Python 3.14) and 32-bit Armv6 Linux (Raspberry Pi OS on the Raspberry Pi 1 and Zero).
- Highlighting code is 2-3.5% faster with the Linux wheels, except i686 and s390x glibc: the profile-guided optimization now covers the C code that highlights it too.
- Each Linux architecture now gets one glibc wheel, tagged `manylinux_2_17` (`manylinux_2_31` on RISC-V), in place of separate `manylinux_2_17` and `manylinux_2_28` wheels. It runs on the same systems and just as fast. Only the i686 PyPy wheels keep a `manylinux_2_28` build.

## [0.10.11] - 2026-12-18

- The macOS wheels and the x86 and x64 Windows wheels use mimalloc instead of the system allocator. Rendering is about 4% faster there, and up to 20% faster for small documents, for up to 4 MiB more memory.

## [0.10.10] - 2026-12-17

- Build the wheels with profile-guided optimization. Rendering is 10-13% faster on Linux, macOS and Windows, and 6-8% on 32-bit Windows.
- The musl wheels use mimalloc instead of musl's allocator. Together with the optimization they render about 30% faster, and take about 12 MiB more memory.

## [0.10.9] - 2026-12-02

- The `pyromark` command imports `textwrap` only when it prints `--help`.

## [0.10.8] - 2026-12-01

- Highlight code blocks fenced as `caddy`, `elisp`, `emacs-lisp`, `fortran`, `gdscript`, `golang` or `vimscript`.
- Highlight `fs` code blocks as F#. They were highlighted as GLSL.

## [0.10.7] - 2026-12-01

- Highlight Caddyfile, COBOL and Cue code blocks.
- Improve highlighting from bat 0.27.0: Rust `async` and `await` are keywords, strings in CSV are no longer colored so the columns stand out, and Kotlin is highlighted more accurately.

## [0.10.6] - 2026-11-15

- The `pyromark` command imports `override` from typing-extensions only on Python 3.11. From 3.12 on it uses the one in `typing`.

## [0.10.5] - 2026-11-15

- Declare the MIT license in the package metadata. The wheels and the sdist had no license field, so PyPI showed none and license checkers reported pyromark as unknown.
- Describe the package better on PyPI: a clearer summary, more classifiers and links to the changelog and the issue tracker.

## [0.10.4] - 2026-10-31

- Bump pulldown-cmark to v0.13.6.
- Add back the `manylinux_2_17` PyPy 3.12 wheels, now tagged for PyPy 8.

## [0.10.3] - 2026-10-22

- Add Linux wheels for PyPy 3.11 on PyPy 8. The Linux PyPy 3.11 wheels were built for PyPy 7.3 only, which PyPy 8 cannot install.
- Drop the `manylinux_2_17` PyPy 3.12 wheels. They were tagged for PyPy 7.3, so no PyPy 3.12 could install them. The `manylinux_2_28` PyPy 3.12 wheels remain.

## [0.10.2] - 2026-10-21

- Bump pulldown-cmark to v0.13.5.

## [0.10.1] - 2026-10-16

- Speed up `highlight` callbacks: rendering 200 code blocks with a callback that does little work is 25% faster.
- Speed up `broken_link_callback`: resolving 500 links is 10% faster.
- Speed up `write_html` on short documents: a one-line document is 17% faster.

## [0.10.0] - 2026-10-15

- **Breaking:** `events`, `events_with_range` and the matching `Markdown` methods return lazy iterators instead of tuples. Wrap the call in `tuple()` if you need a sequence.
- **Breaking:** `Options` with bits pulldown-cmark does not define raise `ValueError` instead of being ignored.
- Drop support for Python 3.10.
- Require typing-extensions 4.4 or newer.
- Add wheels for PyPy 3.12 on Windows x64 and `manylinux_2_39` wheels for RISC-V Linux.
- Add syntax highlighting of code blocks: pass `highlight=pyromark.Theme.INSPIRED_GITHUB` (or another bundled theme, or your own callable) to `html`, `write_html` or `Markdown`, or `--highlight` to the CLI.
- Add `broken_link_callback` to resolve link references the document does not define.
- Add `write_html`, which writes HTML into a binary file in chunks.
- Add `reference_definitions`, which returns the document's link reference definitions.
- Add `merge_text` to `events_with_range`.
- Ship the licenses of the bundled third-party code in `LICENSE-THIRD-PARTY`.
- Upload [PEP 740](https://peps.python.org/pep-0740/) attestations to PyPI, so you can verify that the distributions were published from the GitHub Actions workflow of this repository.
- Rewrite the [docs](https://monosans.github.io/pyromark): a guide with an example for each task, an events page that lists every event and its payload, and an API reference that starts with the functions.
- Speed up `events` and `events_with_range`.
- Fix reading from stdin with `pyromark -`, broken since 0.9.4.
- Fix the CLI to read and write UTF-8 regardless of the locale, keep `\r\n` intact, skip a byte order mark and report file errors without a traceback.
- Fix the type of wikilink `link_type` in `pyromark.event`.

## [0.9.14] - 2026-10-02

- Add support for Python 3.15 and free-threaded Python 3.15.
- Add support for PyPy 3.12 on Linux and macOS.

## [0.9.13] - 2026-06-13

- Add support for PyPy 3.11 on Windows.
- Drop support for Python 3.13t.

## [0.9.12] - 2026-06-08

- Migrate docs to GitHub Pages.

## [0.9.11] - 2026-05-24

- Update pulldown-cmark to v0.13.4.

## [0.9.10] - 2026-03-22

- Update pulldown-cmark to v0.13.3.

## [0.9.9] - 2026-03-12

- Add support for riscv64gc-unknown-linux-musl target.
- Update pulldown-cmark to v0.13.1.

## [0.9.8] - 2025-11-27

- Drop support for EOL Python 3.9.
- Fix InlineHtml and TaskListMarker event types.

## [0.9.7] - 2025-10-24

- Fix Python 3.13 and 3.14 builds on Windows.

## [0.9.6] - 2025-10-20

- Remove loongarch64-unknown-linux-gnu target as it is not supported by PyPI.

## [0.9.5] - 2025-10-20

- Add aarch64-pc-windows-msvc target.
- Add loongarch64-unknown-linux-gnu target.
- Drop support for PyPy 3.9 and PyPy 3.10.

## [0.9.4] - 2025-10-09

- Add full support for free-threaded Python.
- Add i686-unknown-linux-gnu manylinux_2_28 wheels.

## [0.9.3] - 2025-07-29

- Remove loongarch64-unknown-linux-gnu target as it is not supported by PyPI.

## [0.9.2] - 2025-07-29

- Add CPython 3.14 and free-threaded CPython 3.14 support.
- Add riscv64gc-unknown-linux-gnu and loongarch64-unknown-linux-gnu targets support.
- Don't build x86_64-unknown-linux-gnu and aarch64-unknown-linux-gnu manylinux_2_34 wheels as they are in alpha.

## [0.9.1] - 2025-02-25

- Add support for PyPy 3.11 and free-threaded CPython 3.13.

## [0.9.0] - 2025-02-13

This release does not contain any breaking changes.

- Bump pulldown-cmark from v0.12.2 to v0.13.0. See <https://github.com/pulldown-cmark/pulldown-cmark/releases/tag/v0.13.0>.
- Add new options from pulldown-cmark v0.13.0: ENABLE_SUPERSCRIPT, ENABLE_SUBSCRIPT, ENABLE_WIKILINKS.
- Add new event types associated with the new options.
- Add a simple script to the documentation to compare performance with other libraries.

## [0.8.0] - 2025-02-01

- Add `events_with_range` which returns `(Event, Range)` pairs.
- Build for more platforms and more manylinux versions to improve performance on modern systems.

## [0.7.1] - 2024-12-24

- Don't close input file in CLI if it is stdin.

## [0.7.0] - 2024-11-26

Breaking:

- The `options` argument can no longer be `None`. Use `Options(0)` instead.
- `pyromark.events` now uses `pythonize` Rust crate, the output will be different and more correct.
- The only exported member of `pyromark.event` is now `Event`.

Feature:

- Support for the `--output` flag in the CLI.
- Backport `__str__` and `__format__` behavior for `pyromark.Options` from Python 3.11.

Fix:

- Ensure that the input file is always closed in the CLI.

## [0.6.2] - 2024-11-18

- Improve error messages.

## [0.6.1] - 2024-11-17

- Bump `pyo3` from `v0.22.5` to `v0.23.1`.

## [0.6.0] - 2024-11-03

### Breaking

- Rename `extensions` to `options`.
- Rename `pyromark.markdown` to `pyromark.html`.
- Rename `pyromark.Markdown.convert` to `pyromark.Markdown.html`.

### Feature

- Add `pyromark.events` and `pyromark.Markdown.events` to iterate over Markdown elements. See docs for example.

## [0.5.1] - 2024-10-21

- Drop Python 3.7 and 3.8 support.
- Bump pulldown-cmark from 0.12.0 to 0.12.2. See <https://github.com/pulldown-cmark/pulldown-cmark/releases/tag/v0.12.1> and <https://github.com/pulldown-cmark/pulldown-cmark/releases/tag/v0.12.2>.

## [0.5.0] - 2024-08-20

- Bump pulldown-cmark from 0.11.0 to 0.12.0. See <https://github.com/pulldown-cmark/pulldown-cmark/releases/tag/v0.12.0>.
- Add new extension: `ENABLE_DEFINITION_LIST`.
- Add Python 3.13 support.

## [0.4.0] - 2024-05-18

- Bump pulldown-cmark from 0.10.3 to 0.11.0. See <https://github.com/pulldown-cmark/pulldown-cmark/releases/tag/v0.11.0>.

## [0.3.2] - 2024-04-26

- Bump pulldown-cmark from 0.10.2 to 0.10.3. See <https://github.com/pulldown-cmark/pulldown-cmark/releases/tag/v0.10.3>.

## [0.3.1] - 2024-04-02

- Bump pulldown-cmark from 0.10.0 to 0.10.2. See <https://github.com/pulldown-cmark/pulldown-cmark/releases/tag/v0.10.2>.

## [0.3.0] - 2024-02-05

- Bump pulldown-cmark from 0.9.5 to 0.10.0. See <https://github.com/raphlinus/pulldown-cmark/releases/tag/v0.10.0>.
- Add new extensions: `ENABLE_YAML_STYLE_METADATA_BLOCKS`, `ENABLE_PLUSES_DELIMITED_METADATA_BLOCKS`, `ENABLE_OLD_FOONOTES`.

## [0.2.6] - 2024-01-28

- Bump pulldown-cmark from 0.9.3 to 0.9.5.
- Bump pyo3 from 0.20.0 to 0.20.2.

## [0.2.5] - 2023-12-21

- Build wheels for more platforms and Python versions.

## [0.2.4] - 2023-12-12

- Rebuild with updated Rust compiler and updated dependencies.

## [0.2.3] - 2023-10-16

- Rebuild with updated Rust compiler and updated dependencies.

## [0.2.2] - 2023-08-17

- Rebuild with updated Rust compiler and updated dependencies.

## [0.2.1] - 2023-07-09

- Add CLI.
- Add @typing.final to pyromark.Markdown.
- Update dependencies.

## [0.2.0] - 2023-06-29

- Use enum.IntFlag instead of a string sequence to define extensions.
- Fix pyromark.Markdown's \_\_module\_\_ attribute.
- New full-fledged documentation and docstrings instead of README.md.

## [0.1.4] - 2023-06-27

- Rebuild with PyPy 3.10 wheels for x86_64 and i686.
- Update dependencies.

## [0.1.3] - 2023-05-31

- Update dependencies (most importantly, PyO3 from 0.18.3 to 0.19.0).

## [0.1.2] - 2023-05-21

- Update pulldown-cmark from 0.9.2 to 0.9.3.

## [0.1.1] - 2023-05-19

- Release the GIL while parsing.

## [0.1.0] - 2023-05-07

- Initial release.
