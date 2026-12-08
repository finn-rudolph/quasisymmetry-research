"""M164 Part 1, route C: liftstd of the census rows over Q[r] in the block order (dp on u,v,z) > (dp on r).
Usage: liftstd_block.py SET [TIMEOUT]   SET: 8 (all eight rows) | 7 (M160's set without H40) | comma list of keys.
Writes, for the basis elements whose leading monomial in (u,v,z) is u, v or z^2, the element and its cofactor column
to scratch/M164/liftstd_<SET>.txt (Singular text), and prints sizes.  The cofactor identity is checked inside
Singular here and independently (python-flint) by verify_cert.py."""
import os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from qslib import singular
P = dict(l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines())
SETS = {"8": ["H30", "W30", "W31", "H40", "H41", "H42", "H43", "H44"],
        "7": ["H30", "W30", "W31", "H41", "H42", "H43", "H44"]}
name = sys.argv[1]
keys = SETS.get(name) or name.split(",")
timeout = float(sys.argv[2]) if len(sys.argv) > 2 else 600
tag = name.replace(",", "_")
outf = ROOT + "/scratch/M164/liftstd_" + tag + ".txt"
body = "ring A=0,(u,v,z,r),(dp(3),dp(1)); short=0; ideal I=" + ",".join(P[k] for k in keys) + ";\n"
body += "matrix T; int t0=timer; ideal G=liftstd(I,T); int t1=timer;\n"
body += "matrix chk=matrix(I)*T-matrix(G); int bad=0; int i; int j;\n"
body += "for(j=1;j<=ncols(chk);j++){if(chk[1,j]!=0){bad++;}}\n"
body += singular.emit("seconds", "t1-t0") + singular.emit("size", "size(G)") + singular.emit("identity_fails", "bad")
body += "intvec wr=0,0,0,1; poly lm; int k; string sel=\"\";\n"
body += 'link l=":w ' + outf + '";\n'
body += "for(k=1;k<=ncols(G);k++){ lm=subst(leadmonom(G[k]),r,1);\n"
body += "  if(lm==u || lm==v || lm==z^2){ sel=sel+\" \"+string(k);\n"
body += "    write(l, \"ELEMENT \"+string(k)+\" LEAD \"+string(lm));\n"
body += "    write(l, \"G \"+string(G[k]));\n"
body += "    for(i=1;i<=nrows(T);i++){ write(l, \"C \"+string(i)+\" \"+string(T[i,k])); }\n"
body += "    print(\"SEL \"+string(k)+\" lead \"+string(leadmonom(G[k]))+\" rdeg \"+string(deg(G[k],wr))+\" terms \"+string(size(G[k])));\n"
body += "    for(i=1;i<=nrows(T);i++){ print(\"  cof \"+string(i)+\" terms \"+string(size(T[i,k]))+\" deg \"+string(deg(T[i,k]))+\" rdeg \"+string(deg(T[i,k],wr))); }\n"
body += "  } }\n close(l);\n"
body += singular.emit("selected", "sel")
t = time.monotonic()
out = singular.run(body, timeout=timeout, max_rss_gb=1.6)
print("set", name, keys, out.summary(), flush=True)
for line in out.output.splitlines():
    if line.startswith("SEL") or line.startswith("  cof"):
        print(line)
if out.ok:
    for k, v in out.values.items():
        print(k, v)
if not out.ok:
    print(out.error_lines[:6]); print("NO ANSWER"); raise SystemExit(3)
print("output", outf, "wall", round(time.monotonic() - t, 1))
