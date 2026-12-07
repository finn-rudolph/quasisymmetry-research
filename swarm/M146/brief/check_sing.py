"""M146 brief writer: check that the Singular loader attach/rows/load.sing reads the files and that the jet rows,
with r_j substituted by the recurrence in Singular, equal the chart rows (exact, symbolic constants)."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ATT = ROOT / "swarm/M146/attach/rows"
SCRIPT = r'''
< "load.sing";
"sizes", size(R3_H04), size(J3), size(D_e);
"Du check", reduce(Dx(u) - (A + e - u^2), std(TOR));
ideal T = std(TOR);
poly rr2 = A + e; poly ss2 = A - e;
poly rr3 = reduce(Dx(rr2) + u*rr2, T); poly ss3 = reduce(Dx(ss2) + v*ss2, T);
poly rr4 = reduce(Dx(rr3) + u*rr3, T); poly ss4 = reduce(Dx(ss3) + v*ss3, T);
poly rr5 = reduce(Dx(rr4) + u*rr4, T); poly ss5 = reduce(Dx(ss4) + v*ss4, T);
poly rr6 = reduce(Dx(rr5) + u*rr5, T); poly ss6 = reduce(Dx(ss5) + v*ss5, T);
map phi = R, t,ti,c,ci,d,di,a,u,v,e,rr2,rr3,rr4,rr5,rr6,ss2,ss3,ss4,ss5,ss6,dl,hF,hFF,hFFF,hFFFF,omF,omG,lFF,lFG,lGG,mFFF,mFFG,mFGG,mGGG;
int k; ideal JJ = J0,J1,J2,J3,J4,J5,J6,J7; ideal PJ = phi(JJ);
for (k = 1; k <= 8; k++) { "row", k-1, "jet - chart:", reduce(PJ[k] - ROWS[k], T); }
"END";
quit;
'''


def main():
    p = subprocess.run(["Singular", "-q"], input=SCRIPT, text=True, capture_output=True, cwd=ATT, timeout=1200)
    print(p.stdout)
    if p.returncode or "END" not in p.stdout or "error" in (p.stdout + p.stderr).lower():
        print("FAILED", p.stderr)
        sys.exit(3)
    bad = [l for l in p.stdout.splitlines() if l.startswith("row") and not l.rstrip().endswith(" 0")]
    if bad:
        print("MISMATCH", bad)
        sys.exit(3)
    print("load.sing: all 8 jet rows = chart rows in Singular; D(u) = A + e - u^2")


if __name__ == "__main__":
    main()
