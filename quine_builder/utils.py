"""Shared helpers"""

import contextlib, io

def exec_capture(code: str, call: str | None = None):
    """Execute *code* in a fresh namespace, optionally running *call*, and
    return what was emitted to stdout."""
    buf = io.StringIO()
    ns = {}
    with contextlib.redirect_stdout(buf):
        exec(code, ns)
        if call:
            exec(call, ns)
    return buf.getvalue()
