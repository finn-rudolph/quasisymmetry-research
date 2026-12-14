"""M193: export the closure of row N (M190's `QS.RowLift.row_N` and M193's `QS.RowLiftAlt.row_N`) and replay it
with the independent kernels of the toolchain; wall time, CPU time and peak RSS per process.

Run from the repository root (after `swarm/sw lean-pressure M193 lake build QS.Lib.RowLiftRowN QS.Lib.RowLiftAltRowN`):

    swarm/sw run M193 lean-pressure/gen/rowlift_alt_replay.py export
    swarm/sw run M193 lean-pressure/gen/rowlift_alt_replay.py replay <name> [kernel ...]
    swarm/sw run M193 lean-pressure/gen/rowlift_alt_replay.py tamper

`export` writes lean-pressure/scratch/M193_replay/{base,alt}.ndjson with `lake env leanexport <module> -- <decl>`
(as M190: one declaration, its closure exported), twice, and checks that both runs are byte-identical.
`replay` runs the kernels (M191's `swarm/M191/replay/kernels.py` commands; con-* with `--jobs=1`, see M191 §3) on
one export, one process each. `tamper` writes alt_wrong.ndjson: alt.ndjson with one natural-number literal that
occurs once in the export (the code of the only term of `mult_N_1`, used only by M193's sum check) increased by one.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time

BIN = os.path.abspath("lean-pressure/.lake/toolchain/bin")
OUT = os.path.abspath("lean-pressure/scratch/M193_replay")
# one Lean worker thread: the default count cannot be created under the address-space cap of `swarm/sw run`
ENV = dict(os.environ, PATH=BIN + os.pathsep + os.environ.get("PATH", ""), LEAN_ABORT_ON_PANIC="1",
           LEAN_NUM_THREADS="1")
TARGETS = {"base": ("QS.Lib.RowLiftRowN", "QS.RowLift.row_N"),
           "alt": ("QS.Lib.RowLiftAltRowNEq", "QS.RowLiftAlt.row_N"),
           "core": ("QS.Lib.RowLiftAltRowN", "QS.RowLiftAlt.row_N_core")}
LIMIT = 1800
TIME = "/usr/bin/time"
TFMT = "TIME wall %e s, cpu %U+%S s, peak RSS %M KB"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def export():
    """Strip the runner's `[sw]` note from the two raw exports of each target and compare them. The raw files come
    from (inside `swarm/sw run`, leanexport cannot create its threads):
        swarm/sw lean-pressure M193 lake env leanexport <module> -- <decl> > lean-pressure/scratch/M193_replay/<name>.raw
    and the same into <name>.raw2."""
    for name, (mod, decl) in TARGETS.items():
        digests = []
        for raw in (f"{name}.raw", f"{name}.raw2"):
            lines = open(os.path.join(OUT, raw), "rb").read().splitlines(keepends=True)
            keep = [l for l in lines if not l.startswith(b"[sw]")]
            assert len(lines) - len(keep) <= 1 and keep, (raw, len(lines), len(keep))
            dst = os.path.join(OUT, f"{name}.ndjson" if raw.endswith(".raw") else f"{name}.ndjson2")
            open(dst, "wb").write(b"".join(keep))
            digests.append(sha(dst))
        os.unlink(os.path.join(OUT, f"{name}.ndjson2"))
        n = os.path.getsize(os.path.join(OUT, f"{name}.ndjson"))
        print(f"export {name} ({mod} -- {decl}): {n} bytes, sha256 {digests[0]}; second export "
              f"{'byte-identical' if digests[0] == digests[1] else 'DIFFERS: ' + digests[1]}")


def kernels(exp, jobs=1):
    cfg = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
    json.dump({"use_stdin": False, "export_file_path": exp,
               "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
               "unpermitted_axiom_hard_error": False, "num_threads": 4,
               "nat_extension": True, "string_extension": True}, cfg)
    cfg.close()
    return cfg.name, {
        "lean4lean": ["lean4lean", "--import", exp],
        "nanoda": ["nanoda_bin", cfg.name],
        "leanchecker": ["leanchecker", "--silent", "--from-export", exp],
        "leanchecker-paranoid": ["leanchecker-paranoid", "--silent", "--from-export", exp],
        "con-leche": ["con-leche", f"--jobs={jobs}", exp],
        "con-ron": ["con-ron", f"--jobs={jobs}", exp],
    }


def replay(name, which):
    exp = os.path.join(OUT, f"{name}.ndjson")
    import resource
    soft = resource.getrlimit(resource.RLIMIT_AS)[0]
    print(f"replay {name}.ndjson, {os.path.getsize(exp)} bytes, sha256 {sha(exp)}; address-space limit "
          + ("none" if soft == resource.RLIM_INFINITY else f"{soft / 2 ** 30:.1f} GiB"), flush=True)
    cfgname, ks = kernels(exp)
    bad = 0
    for k in which or list(ks):
        cmd = [TIME, "-f", TFMT, os.path.join(BIN, ks[k][0])] + ks[k][1:]
        t0 = time.time()
        p = subprocess.Popen(cmd, env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
        try:
            out, _ = p.communicate(timeout=LIMIT)
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, 9)
            out, _ = p.communicate()
            print(f"  {k:21s} TIMEOUT after {LIMIT} s (unfinished, not a result)")
            bad += 1
            continue
        wall = time.time() - t0
        rc = p.returncode
        lines = out.decode(errors="replace").strip().splitlines()
        tline = [l for l in lines if l.startswith("TIME ")]
        lines = [l for l in lines if not l.startswith("TIME ")]
        slow = [l for l in lines if "took" in l and ("sum" in l or "deriv" in l)]
        print(f"  {k:21s} exit {rc}  {(tline or ['TIME ?'])[-1]}  | {(lines or [''])[-1][:120]}", flush=True)
        for l in slow[:8]:
            print(f"    {l[:200]}")
        if rc != 0:
            for l in lines[:6]:
                print(f"    | {l[:200]}")
        bad += rc != 0
    os.unlink(cfgname)
    print(f"{name}: " + ("all kernels accept" if bad == 0 else f"{bad} kernel run(s) did not accept"))


def tamper(name):
    src = os.path.join(OUT, f"{name}.ndjson")
    text = open(src).read()
    # the only term of mult_N_1 / multA_N_1: (-6, 4328521732); the export stores each literal once
    lit = "4328521732"
    hits = [m.start() for m in re.finditer(r'(?<![0-9])' + lit + r'(?![0-9])', text)]
    print(f"literal {lit}: {len(hits)} occurrence(s) in {name}.ndjson")
    assert len(hits) == 1, hits[:5]
    i = hits[0]
    print("  context: " + text[max(0, i - 80):i + 40].replace("\n", " "))
    bad = text[:i] + str(int(lit) + 1) + text[i + len(lit):]
    dst = os.path.join(OUT, f"{name}_wrong.ndjson")
    open(dst, "w").write(bad)
    print(f"wrote {name}_wrong.ndjson, {os.path.getsize(dst)} bytes, sha256 {sha(dst)}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "export":
        export()
    elif cmd == "replay":
        replay(sys.argv[2], sys.argv[3:])
    elif cmd == "tamper":
        tamper(sys.argv[2])
