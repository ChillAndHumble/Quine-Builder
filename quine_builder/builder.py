"""Construct quines from arbitrary (mostly) non-printing payloads."""

from __future__ import annotations
from typing import Tuple

from .detector import detect_output

__all__ = ["build_quine"]


class NonDeterministicOutputError(Exception):
    """Raised when payload appears to print non-deterministic output."""


# ----------------------------------------------------------------------
# 🔧 Unified core for Quine generation
# ----------------------------------------------------------------------
def _make_quine(body: str) -> str:
    """
    *body* ends with a newline \n.
    Generates the final script:
        body
        s = repr(body + 's=%r\\nprint(s%%s)\\n')
        print(s % s)
    When run, it will print the entire source code again,
    including (body + s=%r...print), achieving self-replication.
    """
    template_core = body + "s=%r\nprint(s%%s)\n"
    return body + f"s={template_core!r}\nprint(s%s)\n"


# ----------------------------------------------------------------------
# 🚫 Case 1: payload produces no output
# ----------------------------------------------------------------------
def _simple_quine(payload_exec: str) -> str:
    body = payload_exec.rstrip() + "\n"
    return _make_quine(body)


# ----------------------------------------------------------------------
# ✔️ Case 2: payload has **deterministic** output
#     —— Wrap output in triple quotes and reproduce it at runtime
# ----------------------------------------------------------------------
def _output_quine(payload_exec: str, captured_output: str) -> str:
    """
    Build a quine for payloads with deterministic output, ensuring the
    triple-quote block appears **exactly once** in the final runtime output.
    """
    # 1. Triple-quoted block at the top — appears only in source code
    if captured_output.endswith("\n"):
        captured_output = captured_output[:-1]
    header_block = f'"""\n{captured_output}\n"""'

    # 2. Code that prints the same content at runtime,
    #    but this part is not included in s
    code_block = (
        "print('\"\"\"')\n"
        f"{payload_exec.rstrip()}\n"
        "print('\"\"\"')\n"
    )

    # 3. s only contains code_block + tail template
    template_core = code_block + "s=%r\nprint(s%%s)\n"

    # 4. Final script: header_block + code_block + s=... + print
    return (
        f"{header_block}\n"
        f"{code_block}"
        f"s={template_core!r}\n"
        "print(s%s)\n"
    )

# ----------------------------------------------------------------------
# 🌐 Public API
# ----------------------------------------------------------------------
def build_quine(
    payload_code: str,
    *,
    call: str | None = None,
    runs: int = 5,
) -> str:
    """
    Wrap *payload_code* into a byte-for-byte self-reproducing script.

    • No output   → classic quine
    • Deterministic output → triple-quote strategy
    • Random output → raise exception
    """
    has_out, deterministic, sample = detect_output(payload_code, call, runs)

    if has_out and not deterministic:
        raise NonDeterministicOutputError(
            "Payload prints non-deterministic output; cannot generate quine."
        )

    payload_exec = payload_code.rstrip()
    if call:
        payload_exec += f"\n{call}"

    if not has_out:
        return _simple_quine(payload_exec)
    else:
        return _output_quine(payload_exec, sample)
