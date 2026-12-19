from __future__ import annotations

import os
import signal
import sys
import threading
import time
from collections.abc import Iterator

import pyromark
import pytest
from pyromark.event import Event

from tests.shared import ALL_OPTIONS, NEEDS_THREADS, THREADS

pytestmark = NEEDS_THREADS

SECTION = """\
# Title

Some *emphasis*, `code`, a [link](https://example.com) and a footnote[^1].

- item
- [ ] task

| a | b |
| - | - |
| c | d |

[^1]: Note.

"""

DOC = SECTION * 200

# Over a MiB of input and more of output, so that rendering also allocates
# blocks big enough for the allocator to map them on their own.
BIG_DOC = SECTION * 8000

ROUNDS = 3

# Generous, since the wheels are also tested under QEMU.
CHILD_DEADLINE = 120


def test_short_lived_threads_render_and_hand_over_iterators() -> None:
    expected = pyromark.html(BIG_DOC, options=ALL_OPTIONS)
    expected_events = list(pyromark.events(DOC, options=ALL_OPTIONS))
    results: list[str] = []
    # Made on the worker threads, consumed and freed on this one.
    iterators: list[Iterator[Event]] = []
    errors: list[str] = []
    lock = threading.Lock()

    def work() -> None:
        try:
            html = pyromark.html(BIG_DOC, options=ALL_OPTIONS)
            iterator = pyromark.events(DOC, options=ALL_OPTIONS)
            with lock:
                results.append(html)
                iterators.append(iterator)
        except Exception as exc:
            with lock:
                errors.append(repr(exc))

    for _ in range(ROUNDS):
        threads = [threading.Thread(target=work) for _ in range(THREADS)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

    assert not errors
    assert results == [expected] * (ROUNDS * THREADS)
    assert all(list(iterator) == expected_events for iterator in iterators)


if sys.platform != "win32":  # pragma: win32 no cover

    def _wait(pids: list[int]) -> list[int]:
        codes: dict[int, int] = {}
        deadline = time.monotonic() + CHILD_DEADLINE
        while time.monotonic() < deadline:
            for pid in pids:
                if pid not in codes:
                    done, status = os.waitpid(pid, os.WNOHANG)
                    if done:
                        codes[pid] = os.waitstatus_to_exitcode(status)
            if len(codes) == len(pids):
                return [codes[pid] for pid in pids]
            time.sleep(0.01)
        hung = [pid for pid in pids if pid not in codes]
        for pid in hung:
            os.kill(pid, signal.SIGKILL)
            os.waitpid(pid, 0)
        pytest.fail(f"children {hung} hung")

    @pytest.mark.filterwarnings("ignore:This process:DeprecationWarning")
    def test_child_forked_while_threads_render_can_render() -> None:
        expected = pyromark.html(DOC)
        stop = threading.Event()

        def churn() -> None:
            while not stop.is_set():
                pyromark.html(DOC)

        threads = [threading.Thread(target=churn) for _ in range(THREADS)]
        for thread in threads:
            thread.start()
        try:
            pids: list[int] = []
            for _ in range(ROUNDS):
                pid = os.fork()
                if pid == 0:
                    ok = all(pyromark.html(DOC) == expected for _ in range(ROUNDS))
                    os._exit(0 if ok else 1)
                pids.append(pid)
            assert _wait(pids) == [0] * ROUNDS
        finally:
            stop.set()
            for thread in threads:
                thread.join()
