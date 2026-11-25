"""Import an engine that lives in a lane's directory by its path, pinned by its sha256 (P5 of
rounds/R11/qslib_check/PROPOSALS.md).

    m46lib = lanes.load("swarm/M46/m46lib.py", sha256="63706a49b4d4c6c1")      # a prefix of 16+ hex digits, or all 64

instead of `sys.path.insert(0, "swarm/M46"); import m46lib`, which picks whichever file of that name comes first
(M49 has an unpinned older `m46lib.py`; `singrun.py` exists in 10 lanes) and lets a later `import *` rebind names
(K31).  The module is imported under a unique name derived from its path, once per process; a file whose hash differs
from `sha256` is refused (LaneHashError), so an edited engine cannot be used silently.  The pinned hashes of the shared
engines: qslib/README.md, "Engines outside the library" (checked by tests/test_lane_engines.py).

What it does NOT do: the file's own imports run as the file writes them (e.g. M40's engine puts swarm/M21 on sys.path
and imports gen21, which imports M16's vj); their files are not hashed here (the README lists them; the test pins
them).  No caching on disk; only the standard library.
"""
from __future__ import annotations

import hashlib
import importlib.util
import os
import re
import sys

__all__ = ["LaneHashError", "load", "file_sha256"]

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # the repository root (it holds qslib/)


class LaneHashError(ImportError):
    """The file to import does not have the pinned sha256."""


def file_sha256(path) -> str:
    """sha256 (hex) of a file's bytes."""
    h = hashlib.sha256()
    with open(os.fspath(path), "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _locate(path):
    path = os.fspath(path)
    if os.path.isabs(path) or os.path.exists(path):
        return os.path.realpath(path)
    alt = os.path.join(_ROOT, path)                 # relative to the repository root, when run from elsewhere
    return os.path.realpath(alt if os.path.exists(alt) else path)


def load(path, sha256: str | None = None):
    """Import the Python file `path` (absolute, or relative to the current directory or to the repository root) as a
    module under a unique name (qslib_lane_<path>), and return it; the same file is imported once per process.
    sha256: the pinned hash, all 64 hex digits or a prefix of at least 16; LaneHashError if the file differs.
    None: no check (then this is only an import without sys.path).  FileNotFoundError if there is no such file."""
    full = _locate(path)
    if not os.path.isfile(full):
        raise FileNotFoundError("no such file: %s" % path)
    digest = file_sha256(full)
    if sha256 is not None:
        pin = sha256.strip().lower()
        if not re.fullmatch(r"[0-9a-f]{16,64}", pin):
            raise ValueError("sha256 must be 16 to 64 hex digits: %r" % (sha256,))
        if not digest.startswith(pin):
            raise LaneHashError("%s has sha256 %s, not the pinned %s: the engine was changed (re-run its cross-checks "
                                "before updating the pin)" % (path, digest[:16], pin[:16]))
    rel = os.path.relpath(full, _ROOT) if full.startswith(_ROOT + os.sep) else full
    name = "qslib_lane_" + re.sub(r"[^A-Za-z0-9]", "_", os.path.splitext(rel)[0]).strip("_")
    mod = sys.modules.get(name)
    if mod is not None:
        if getattr(mod, "__qslib_sha256__", None) != digest:
            raise LaneHashError("%s changed since it was imported in this process (%s, now %s)"
                                % (path, getattr(mod, "__qslib_sha256__", "?")[:16], digest[:16]))
        return mod
    spec = importlib.util.spec_from_file_location(name, full)
    mod = importlib.util.module_from_spec(spec)
    mod.__qslib_sha256__ = digest
    sys.modules[name] = mod
    try:
        spec.loader.exec_module(mod)
    except BaseException:
        del sys.modules[name]
        raise
    return mod
