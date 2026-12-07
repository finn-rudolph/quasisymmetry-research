#!/usr/bin/env python3
"""Referee of M155: the twisted form of the eight rows and four field residuals, computed in Singular
(independent of check.py's twisted_of_terms / tw_basic).  r_j -> C_j*ci, s_j -> E_j*di, u -> C1*ci, v -> E1*di,
e -> (C2*ci - E2*di)/2; D(u) = r2 - u^2, D(v) = s2 - v^2, D(e) = (r3 - u r2 - s3 + v s2)/2, D(a) = A1.
Then: the minimal clearing exponents (max powers of ci, di, ti) and the cleared polynomials
c^m d^n t^g * B reduced modulo (c ci - 1, d di - 1, t ti - 1) (must be free of ci, di, ti).
Also checks D_u = A + e - u^2, D_v = A - e - v^2 (field.txt), and D_c = c(u + sigma), D_d = d(v - sigma).
Output: review/twisted_rows.json  {name: {"minclear": [m,n,g], "poly": str}} for the clearing given on the
command line (default: the lane's).
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from qslib import singular

ROWS = Path(__file__).resolve().parents[2] / "M146" / "attach" / "rows"
OUT = Path(__file__).resolve().parent / "twisted_rows.json"
CONSTS = "dl,hF,hFF,hFFF,hFFFF,omF,omG,lFF,lFG,lGG,mFFF,mFFG,mFGG,mGGG"
# the lane's clearing exponents (c^m d^n t^g); my script also prints the minimal ones
LANE = {"R0_Xi": (0, 0, 0), "R1_W12": (0, 0, 1), "R2_W21": (0, 0, 2), "R3_H04": (0, 0, 0), "R4_H13": (0, 0, 1),
        "R5_H22": (0, 0, 2), "R6_H31": (0, 0, 3), "R7_H40": (0, 0, 4), "Du": (1, 1, 1), "Dv": (1, 1, 1),
        "De": (2, 2, 2), "Da": (0, 0, 0)}

script = f"""
ring R = 0, (t,ti,c,ci,d,di,a,u,v,e,r2,r3,r4,r5,r6,r7,s2,s3,s4,s5,s6,s7,{CONSTS}), dp;
execute(read("{ROWS}/field.txt"));
execute(read("{ROWS}/rows_jet.txt"));
poly chkU = D_u - (A + e - u^2); poly chkV = D_v - (A - e - v^2);
poly sigma = dl*t + 2*(c - d);
poly chkC = D_c - c*(u + sigma); poly chkD = D_d - d*(v - sigma);
ideal TORR = t*ti-1, c*ci-1, d*di-1; TORR = std(TORR);
{singular.emit("chk", "list(reduce(chkU,TORR), reduce(chkV,TORR), reduce(chkC,TORR), reduce(chkD,TORR))")}
poly Bu = (r2 - u^2) - D_u; poly Bv = (s2 - v^2) - D_v;
poly Be = (r3 - u*r2 - s3 + v*s2)/2 - D_e;
ring S = 0, (t,ti,c,ci,d,di,a,T1,A1,C1,C2,C3,C4,C5,C6,C7,E1,E2,E3,E4,E5,E6,E7,{CONSTS}), dp;
map phi = R, t,ti,c,ci,d,di,a, C1*ci, E1*di, (C2*ci - E2*di)/2,
          C2*ci, C3*ci, C4*ci, C5*ci, C6*ci, C7*ci, E2*di, E3*di, E4*di, E5*di, E6*di, E7*di, {CONSTS};
ideal TOR = t*ti-1, c*ci-1, d*di-1; TOR = std(TOR);
list B = phi(R0_Xi), phi(R1_W12), phi(R2_W21), phi(R3_H04), phi(R4_H13), phi(R5_H22), phi(R6_H31), phi(R7_H40),
         phi(Bu), phi(Bv), phi(Be), A1 - phi(D_a);
"""
cl = []
for i, nm in enumerate(["R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40",
                        "Du", "Dv", "De", "Da"]):
    m, n, g = LANE[nm]
    script += f"""
poly b{i} = reduce(B[{i+1}], TOR);
intvec mc{i} = deg(b{i}, intvec(0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0)),
               deg(b{i}, intvec(0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0)),
               deg(b{i}, intvec(0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0));
poly q{i} = reduce(c^{m}*d^{n}*t^{g}*b{i}, TOR);
{singular.emit(f"min_{nm}", f"mc{i}")}
{singular.emit(f"inv_{nm}", f"list(deg(q{i}, intvec(0,1,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0)), size(q{i}))")}
{singular.emit(f"poly_{nm}", f"q{i}")}
"""
run = singular.run(script, timeout=900, max_rss_gb=3, cores="0-11")
print(run.summary())
if not run.ok:
    print("NOT OK:", run.reason); sys.exit(3)
v = run.values
print("field checks (must be 0,0,0,0):", v["chk"])
out = {}
for nm in LANE:
    print(f"{nm}: minimal clearing (ci,di,ti degrees) {v['min_'+nm]}; lane {LANE[nm]}; after clearing: "
          f"inverse degree, terms = {v['inv_'+nm]}")
    out[nm] = {"minclear": v["min_" + nm], "lane": LANE[nm], "poly": v["poly_" + nm]}
OUT.write_text(json.dumps(out))
print("written review/" + OUT.name)
