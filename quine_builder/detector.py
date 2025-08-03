"""Detect whether a payload has output and whether that output is deterministic."""

from __future__ import annotations
from typing import Tuple
from .utils import exec_capture

def detect_output(payload: str, call: str | None = None, runs: int = 5) -> tuple[bool, bool, str]:
    """Run *payload* up to *runs* times (default 5) and inspect stdout.

    Returns (has_output, deterministic, output_sample)

    *has_output*    – True if anything was printed at least once.
    *deterministic* – True if every run produced identical output.
    *output_sample* – The stdout collected on the first run (may be empty).
    """
    outputs = [exec_capture(payload, call) for _ in range(runs)]
    has_output = any(outputs)
    deterministic = len(set(outputs)) == 1
    return has_output, deterministic, outputs[0] if outputs else ""
