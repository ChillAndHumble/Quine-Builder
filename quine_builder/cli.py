"""Command‑line interface for quine_builder.

Usage:
    python -m quine_builder <input.py> -o <quine.py> [--call "foo()"] [--runs 5]
"""

from __future__ import annotations
import argparse, pathlib, sys

from .builder import build_quine, NonDeterministicOutputError


def _parse() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="Generate a self‑reproducing (quine) wrapper for a Python payload.")
    ap.add_argument("input", type=pathlib.Path, help="Path to the input Python file (payload)." )
    ap.add_argument("-o", "--output", type=pathlib.Path, required=True,
                    help="Destination path for the generated quine script.")
    ap.add_argument("--call", type=str, default=None,
                    help="Optional statement to invoke after loading the payload, e.g. 'main()'.")
    ap.add_argument("--runs", type=int, default=5,
                    help="Number of trial runs for output determinism detection (default 5).")
    return ap.parse_args()


def main() -> None:
    ns = _parse()
    payload_code = ns.input.read_text(encoding="utf-8")
    try:
        quine_code = build_quine(payload_code, call=ns.call, runs=ns.runs)
    except NonDeterministicOutputError as exc:
        print(f"✖ {exc}", file=sys.stderr)
        sys.exit(1)
    ns.output.write_text(quine_code, encoding="utf-8")
    print(f"✔ Quine written to {ns.output}")


if __name__ == "__main__":  # pragma: no cover
    main()
