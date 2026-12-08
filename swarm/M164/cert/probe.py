"""M164 Part 1: timing probes for a subset of the census rows.  Usage: probe.py KEYS MODE RING [TIMEOUT] [CHAR]
KEYS: comma list (H30,W30,W31,H41) or 8 / 7.  MODE: std | liftstd.  RING: block ((dp(3),dp(1)) over Q[r]) | param
(Q(r)).  CHAR: 0 (default) or a prime.  Prints the basis size, vdim over the parameter field, whether it equals the
conic ideal, and (liftstd) the cofactor sizes of the elements with leading monomial u, v, z^2."""
import os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from qslib import singular
P = dict(l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines())
SETS = {"8": ["H30", "W30", "W31", "H40", "H41", "H42", "H43", "H44"],
        "7": ["H30", "W30", "W31", "H41", "H42", "H43", "H44"]}
keys = SETS.get(sys.argv[1]) or sys.argv[1].split(",")
mode, rng = sys.argv[2], sys.argv[3]
timeout = float(sys.argv[4]) if len(sys.argv) > 4 else 600
ch = int(sys.argv[5]) if len(sys.argv) > 5 else 0
conic = "u-r*v, z-(4*r^2+2)*v+2*r*(r^2+1), v^2-4*r*v+2*(r^2+1)"
if rng == "block":
    body = f"ring A={ch},(u,v,z,r),(dp(3),dp(1)); short=0; ideal I=" + ",".join(P[k] for k in keys) + ";\n"
else:
    body = f"ring A=({ch},r),(u,v,z),dp; short=0; ideal I=" + ",".join(P[k] for k in keys) + ";\n"
if mode == "std":
    body += "int t0=timer; ideal G=std(I); int t1=timer;\n"
else:
    body += "matrix T; int t0=timer; ideal G=liftstd(I,T); int t1=timer;\n"
    body += "int bad=size(ideal(matrix(I)*T-matrix(G)));\n" + singular.emit("identity_fails", "bad")
body += singular.emit("seconds", "t1-t0") + singular.emit("size", "size(G)")
if rng == "block":
    body += f"ring B=({ch},r),(u,v,z),dp; short=0; ideal G=imap(A,G); ideal SG=std(G); ideal C={conic}; ideal SC=std(C);\n"
else:
    body += f"ideal SG=G; ideal C={conic}; ideal SC=std(C);\n"
body += singular.emit("vdim", "vdim(SG)") + singular.emit("equal_conic", "size(reduce(SG,SC))==0 && size(reduce(C,SG))==0")
if mode == "liftstd":
    body += "setring A; intvec wr=0,0,0,1; poly lm; int k; int i; int tot;\n"
    body += "for(k=1;k<=ncols(G);k++){ lm=subst(leadmonom(G[k]),r,1);\n" if rng == "block" else "for(k=1;k<=ncols(G);k++){ lm=leadmonom(G[k]);\n"
    body += "  if(lm==u || lm==v || lm==z^2){ tot=0; for(i=1;i<=nrows(T);i++){tot=tot+size(T[i,k]);}\n"
    body += "    print(\"SEL \"+string(k)+\" lead \"+string(leadmonom(G[k]))+\" terms \"+string(size(G[k]))+\" cofactor terms \"+string(tot)+\" chars \"+string(size(string(T[1..nrows(T),k]))));} }\n"
t = time.monotonic()
out = singular.run(body, timeout=timeout, max_rss_gb=1.6)
print(keys, mode, rng, "char", ch, out.summary(), flush=True)
for line in out.output.splitlines():
    if line.startswith("SEL"):
        print(line)
if out.ok:
    for k, v in out.values.items():
        print(k, v)
if not out.ok:
    print(out.error_lines[:6]); print("NO ANSWER"); raise SystemExit(3)
print("wall", round(time.monotonic() - t, 1))
