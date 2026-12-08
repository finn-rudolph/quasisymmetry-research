"""M164 Part 1: Singular lift of the three conic generators over F_p(r) or Q(r) for a subset of the census rows.
Usage: lift_param.py KEYS CHAR [TIMEOUT] [OUT]   Prints time and cofactor sizes; with OUT writes the cofactor matrix
(Singular text, one entry per line 'C i k <entry>') to OUT."""
import os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from qslib import singular
P = dict(l.split(" ", 1) for l in open(ROOT + "/swarm/M164/brief/census8.txt").read().splitlines())
SETS = {"8": ["H30", "W30", "W31", "H40", "H41", "H42", "H43", "H44"],
        "7": ["H30", "W30", "W31", "H41", "H42", "H43", "H44"]}
keys = SETS.get(sys.argv[1]) or sys.argv[1].split(",")
ch = int(sys.argv[2]); timeout = float(sys.argv[3]) if len(sys.argv) > 3 else 600
outf = sys.argv[4] if len(sys.argv) > 4 else None
conic = "u-r*v, z-(4*r^2+2)*v+2*r*(r^2+1), v^2-4*r*v+2*(r^2+1)"
body = f"ring A=({ch},r),(u,v,z),dp; short=0; ideal I=" + ",".join(P[k] for k in keys) + f"; ideal C={conic};\n"
body += "int t0=timer; matrix T=lift(I,C); int t1=timer;\n"
body += "int bad=size(ideal(matrix(I)*T-matrix(C)));\n"
body += "int i; int k; int tot=0; int mx=0; for(i=1;i<=nrows(T);i++){for(k=1;k<=ncols(T);k++){tot=tot+size(T[i,k]); if(deg(T[i,k])>mx){mx=deg(T[i,k]);}}}\n"
body += singular.emit("seconds", "t1-t0") + singular.emit("identity_fails", "bad") + singular.emit("terms", "tot") + singular.emit("maxdeg", "mx")
body += "string sT=string(T);\n" + singular.emit("chars", "size(sT)")
if outf:
    body += f'link l=":w {outf}";\n'
    body += 'for(i=1;i<=nrows(T);i++){for(k=1;k<=ncols(T);k++){write(l, "C "+string(i)+" "+string(k)+" "+string(T[i,k]));}} close(l);\n'
t = time.monotonic()
out = singular.run(body, timeout=timeout, max_rss_gb=1.6)
print(keys, "char", ch, out.summary(), flush=True)
if out.ok:
    for k, v in out.values.items():
        print(k, v)
else:
    print(out.error_lines[:6]); print("NO ANSWER"); raise SystemExit(3)
print("wall", round(time.monotonic() - t, 1))
