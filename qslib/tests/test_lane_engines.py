"""The engines that lanes import from lane directories, pinned by sha256 (P5 of rounds/R11/qslib_check/PROPOSALS.md;
qslib/README.md, "Engines outside the library").  An edit of a shared engine fails this test: if the edit is
intended, re-run the engine's cross-checks (the README names its second engine), then update the pin here and in
the README.  Files that are missing (e.g. a checkout without swarm/) are skipped.  Also tests qslib.lanes.load."""
import os

import pytest

import qslib
from qslib import lanes

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(qslib.__file__)))

PINS = {
    # engines that lanes import (P5)
    "swarm/M31/qexp.py": "8c026667df2f2b012bd7be5ed8b5b66d505f318a2a44a024ffb90b7ff4c345a6",
    "swarm/M40/m40_engine.py": "fe4278818798cece9fa303f73913659242f762e3d0e330e7e14307d8d2874534",
    "swarm/M40/m40_point.py": "2464a35fd2947d69c2219e4101a84b374859ea94149b4b0d516ae5ee9bec3128",
    "swarm/M40/m40_red.py": "a6e2f0ab3a46cc94b8a0f5b6ea654be45b75ebeb1c4163863c5a2d5ea71ae4f9",
    "swarm/M46/m46lib.py": "63706a49b4d4c6c141fbf1cafdec72d7cbf437b36705fc5f84f21b2c9a5d26ea",
    "swarm/M50/e50.py": "9fbc32a2e5618afbac4db05857cce49768341810bef124c5297a7d785197dae7",
    "swarm/M56/m56_qmodel.py": "0d728409bf28b743bf5109a132314cc85a3de5bc88aad229c6f41b6a48d048bf",
    # what they import from other lanes (m40_engine -> M21's gen21, lib21 -> M16's vj; m56_qmodel -> m40_crt)
    "swarm/M21/gen21.py": "00a67e07d9c8e13e9980579231563a32721c57aef9a8a75936447bc029e85dff",
    "swarm/M21/lib21.py": "3c637acf772c83131b35a72b0036b1ff308d285742666596c854a78af6f2ba61",
    "swarm/M16/vj.py": "d7a564caf1caa0cded550430f402ca9011bb5670e9260701a7d030e848fdfe0f",
    "swarm/M40/m40_crt.py": "cd1607b960e5aad6364e86b6b1fe695b9dda0d8c3317b4c57c18a7f62428837f",
    # the data m46lib reads (it checks the same hash itself, CORE_SHA256)
    "rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz":
        "6760dd27f98399b3f26b4f9214f85a58dd462213735fbdfc1db3661bd7461063",
}


@pytest.mark.parametrize("path", sorted(PINS))
def test_lane_engine_is_unchanged(path):
    full = os.path.join(ROOT, path)
    if not os.path.exists(full):
        pytest.skip("%s is not in this checkout" % path)
    assert lanes.file_sha256(full) == PINS[path], (
        "%s changed: re-run its cross-checks (qslib/README.md, 'Engines outside the library'), then update the pin"
        % path)


def test_m46libs_own_pin_agrees():
    path = os.path.join(ROOT, "swarm/M46/m46lib.py")
    if not os.path.exists(path):
        pytest.skip("swarm/M46 is not in this checkout")
    text = open(path).read()
    assert "CORE_SHA256 = '%s'" % PINS["rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz"] in text


def test_load_by_path_with_a_pin(tmp_path, monkeypatch):
    a, b = tmp_path / "a", tmp_path / "b"
    a.mkdir(), b.mkdir()
    (a / "eng.py").write_text("import os\nHERE = os.path.dirname(os.path.abspath(__file__))\nVALUE = 'a'\n")
    (b / "eng.py").write_text("VALUE = 'b'\n")
    pin = lanes.file_sha256(a / "eng.py")
    ma = lanes.load(str(a / "eng.py"), sha256=pin[:16])
    mb = lanes.load(str(b / "eng.py"))
    assert ma.VALUE == "a" and mb.VALUE == "b" and ma.HERE == str(a) and ma is not mb      # same name, no clash
    assert lanes.load(str(a / "eng.py"), sha256=pin) is ma                                   # imported once
    with pytest.raises(lanes.LaneHashError):
        lanes.load(str(b / "eng.py"), sha256=pin)
    (a / "eng.py").write_text("VALUE = 'changed'\n")
    with pytest.raises(lanes.LaneHashError):
        lanes.load(str(a / "eng.py"))                     # edited after its import in this process
    with pytest.raises(ValueError):
        lanes.load(str(b / "eng.py"), sha256="abc")       # a prefix of fewer than 16 digits
    with pytest.raises(FileNotFoundError):
        lanes.load(str(tmp_path / "none.py"))
    import sys
    assert "eng" not in sys.modules                                                          # no plain 'eng' module


def test_load_a_pinned_lane_engine():
    path = "swarm/M40/m40_red.py"                         # small and with no lane imports of its own
    if not os.path.exists(os.path.join(ROOT, path)):
        pytest.skip("swarm/M40 is not in this checkout")
    mod = lanes.load(path, sha256=PINS[path][:16])
    assert callable(mod.reduce_even) and mod.__name__ == "qslib_lane_swarm_M40_m40_red"
