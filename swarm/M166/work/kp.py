"""M166: local test (orders 2, 3) and/or the 15 pair cuts at a planted (kappa, P) read from a run transcript
(lines 'KAPPA name=residue ...' and 'P name=residue ...'; the first such pair, or the n-th with IDX=n).
Usage: swarm/sw run M166 swarm/M166/work/kp.py FILE p [local|pairs|both|ls|c2] [seed]"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m166lib as L  # noqa: E402

path, p = sys.argv[1], int(sys.argv[2])
what = sys.argv[3] if len(sys.argv) > 3 else "both"
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
idx = int(os.environ.get("IDX", "0"))
ks, ps = [], []
for line in open(path):
    if line.startswith("KAPPA "):
        ks.append({kv.split("=")[0]: int(kv.split("=")[1]) for kv in line.split()[1:]})
    elif line.startswith("P "):
        ps.append({kv.split("=")[0]: int(kv.split("=")[1]) for kv in line.split()[1:]})
kap, P = ks[idx], ps[idx]
print("kappa:", kap); print("P:", P)
print("generators at P:", L.check_point(kap, P, p))
if what in ("local", "both"):
    out = L.local_test(kap, P, p)
    print("LOCAL rank J = %d" % out["rank"], {k: v for k, v in out.items() if k in ("q", "qdet", "cubic")}, flush=True)
    if "cubic" in out:
        print("LOCAL q == 0 on ker J; cubic %s -> %s" % (out["cubic"], "dim_P Z = 1 (tangent cone in <= 3 lines)" if any(out["cubic"]) else "INCONCLUSIVE at order 3"))
    elif "q" in out:
        print("LOCAL q = %s -> %s" % (out["q"], "dim_P Z = 1" if any(out["q"]) else "?"))
if what in ("local", "both", "ls"):
    kmax = int(os.environ.get("KMAX", "8"))
    for sd in (1, 2):
        o, seq = L.ls_test(kap, P, p, kmax=kmax, seed=sd)
        print("LS direction %d: first nonzero order %s; l.e_j for j = 2.. : %s -> %s" % (sd, o, seq,
              "dim_P Z = 1" if isinstance(o, int) else "inconclusive to order %d" % kmax), flush=True)
if what == "c2":
    print("LOCAL corank-2 (orders 2, 3):", L.corank2_higher(kap, P, p), flush=True)
if what in ("pairs", "both"):
    res = L.all_pairs(kap, p, seed=seed, tag="kp%d" % os.getpid(), log=lambda s: print(s, flush=True))
    bad = [k for k, v in res.items() if v != "UNIT"]
    print("SUMMARY: %s" % ("all 15 cuts UNIT" if not bad else "not unit/unfinished: %s" % bad), flush=True)
    if any(res[k] == "UNFINISHED" for k in res):
        sys.exit(3)
