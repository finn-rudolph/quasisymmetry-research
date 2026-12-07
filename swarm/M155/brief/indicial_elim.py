"""Eliminate the constants from (leading equations, hF - 1, dl*dli - 1, k x k minors of the first-variation matrix)
to get the indicial polynomial in rho (M155 brief writer, first test).
Usage: indicial_elim.py FILE.sing [k] [noA] [cols=AA,UU,WW]
(k = minor size, default 3; 'noA': drop the column AA, since Da gives (2 - R rho) A = 0)."""
import sys
from pathlib import Path
from qslib.singular import run, emit

src = Path(sys.argv[1]).read_text()
k = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 3
noA = "noA" in sys.argv
first, rest = src.split("\n", 1)
src = first.replace("), dp;", ",dli), dp;") + "\n" + rest
W0E = "w0" if "w0," in src.split("\n")[0] else "1"
body = src + f"""
int n = nrows(M);
ideal I0 = LEAD, hF-1, dl*dli-1;
option(redSB);
ideal S0 = std(I0);
{emit("lead_dim", "dim(S0)")}
{emit("lead_size", "size(S0)")}
{emit("lead_basis", "S0")}
matrix MM = M;
"""
if noA:
    body += """
matrix M2[n][2];
int i; for (i=1; i<=n; i++) { M2[i,1] = M[i,2]; M2[i,2] = M[i,3]; }
MM = M2;
"""
body += f"""
ideal Mi = reduce(minor(MM, {k}), S0);
Mi = simplify(Mi, 2);
{emit("nminors", "size(Mi)")}
ideal J = S0 + Mi;
ideal E = eliminate(J, dl*hF*hFF*hFFF*hFFFF*omF*omG*lFF*lFG*lGG*mFFF*mFFG*mFGG*mGGG*dli*AA*UU*WW*{W0E});
{emit("elim", "E")}
list FE = factorize(E[1]);
{emit("factors", "FE")}
ideal JJ = LEAD, hF-1, dl*dli-1, Mi;
matrix T = lift(JJ, E[1]);
string Ts = string(T);
int nT = size(Ts);
{emit("lift_chars", "nT")}
"""
r = run(body, timeout=1500, max_rss_gb=2.5)
print("ok:", r.ok, r.reason, f"{r.seconds:.1f} s")
if r.ok:
    for key, val in r.values.items():
        print(f"== {key}: {val[:3000]}")
else:
    print(r.errors[-2000:], r.output[-3000:])
    sys.exit(3)
