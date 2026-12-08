"""Referee helper: run one of the lane's planting scripts with ALLORBITS=1, but intercept the extension-field local tests
(extls) to dump, for every Galois orbit of degree <= MAXDEG, the field F_p[th]/phi, the constants kappa and the point P
(coordinates as polynomials in th), so that sing_orbit.py can test the same points in Singular (minpoly).  Orbits of
larger degree are skipped (no test is run on them here).
Usage: MAXDEG=4 python swarm/M166/review/dump_orbits.py OUT.json SCRIPT.py SEED P [ENV=VAL ...]"""
import json
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "..", "work")
sys.path.insert(0, WORK)
import extls  # noqa: E402

out_path, script, seed, p = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
for kv in sys.argv[5:]:
    k, v = kv.split("=", 1)
    os.environ[k] = v
os.environ["ALLORBITS"] = "1"
MAXDEG = int(os.environ.get("MAXDEG", "4"))
state = {"orbits": []}
orig_prepare, orig_coeffs = extls.prepare, extls.coeffs_at


def prepare(R, names, num, unk, p_):
    state["num"] = {k: int(v) for k, v in num.items()}
    state["unk"] = list(unk)
    return orig_prepare(R, names, num, unk, p_)


def coeffs_at(F, prep, cvals):
    state["cvals"] = [[int(c) for c in x.coeffs()] for x in cvals]
    if F.phi.degree() > MAXDEG:
        return None
    return orig_coeffs(F, prep, cvals)


def record(F, Pv):
    state["orbits"].append({"phi": [int(c) for c in F.phi.coeffs()], "deg": F.phi.degree(),
                            "unk": dict(zip(state["unk"], state["cvals"])),
                            "P": [[int(c) for c in x.coeffs()] for x in Pv]})


def ls_ext(F, gens, Pv, kmax=4, seed=1):
    if gens is None:
        return -1, None, []
    record(F, Pv)
    return orig_ls(F, gens, Pv, kmax=kmax, seed=seed)


def c2_ext(F, gens, Pv, seed=1):
    if gens is None:
        return {"skipped": True}
    record(F, Pv)
    return orig_c2(F, gens, Pv, seed=seed)


orig_ls, orig_c2 = extls.ls_ext, extls.c2_ext
extls.prepare, extls.coeffs_at, extls.ls_ext, extls.c2_ext = prepare, coeffs_at, ls_ext, c2_ext
sys.argv = [script, seed, p]
try:
    runpy.run_path(os.path.join(WORK, script), run_name="__main__")
finally:
    state["p"] = int(p)
    state["script"] = script
    state["seed"] = int(seed)
    json.dump(state, open(out_path, "w"))
    print("dumped %d orbits to %s" % (len(state["orbits"]), out_path))
