"""Referee's second-engine check of M163 Theorem F at the lane's rational Killing datum (killing.py seed 1).

Singular (exact over Q, through qslib.singular.run) evaluates, from the chart rows and field of rows/ with all 14
constants symbolic, the gradients of the seven field components and of R0..R7 with respect to the 7 chart variables
(chain rule through ti, ci, di) and the 14 constants at the point; the ranks are computed here with Fractions
(own Gaussian elimination).  Checks: D(p) = 0, R_i(p) = 0; rank [dR0 Lam^k]_{k<7} = 7 (F.1, observability of Xi_4
alone), det Lam != 0; total space: rank [dR Lamt^k]_{k<21} = 11, i.e. Zariski tangent space of V(D^k R_i) of
dimension 10 = dim of the Killing family (F.2).
Usage: python killing_indep.py SINGDIR
"""
import os, sys
from fractions import Fraction
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
from qslib import singular
SINGDIR = sys.argv[1]
P = dict(t="-1", c="-7/3", d="-3/2", a="-77/24", u="35/12", v="-35/12", e="0")
K = {'dl': '5/4', 'hF': '9289/576', 'hFF': '87035/144', 'hFFF': '6571640467/82944', 'hFFFF': '-4197146806129699/79626240',
     'omF': '3/2', 'omG': '-3/2', 'lFF': '-79276397/34560', 'lFG': '-9/4', 'lGG': '4/5', 'mFFF': '-6375106175459/1105920',
     'mFFG': '-21561636227/46080', 'mFGG': '-9/4', 'mGGG': '-1/2'}
CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
inv = lambda s: str(1 / Fraction(s))
imgs = [P["t"], inv(P["t"]), P["c"], inv(P["c"]), P["d"], inv(P["d"]), P["a"], P["u"], P["v"], P["e"]] + \
       ["r2", "r3", "r4", "r5", "r6", "s2", "s3", "s4", "s5", "s6"] + [K[c] for c in CONST]
script = '< "load.sing";\nideal IEV = ' + ", ".join(imgs) + ''';
proc AP(poly f, ideal im) { map mm = basering, im; return(mm(f)); }
proc dv(poly f, int k)
{
  if (k == 1) { return(diff(f,t) - ti^2*diff(f,ti)); }
  if (k == 2) { return(diff(f,c) - ci^2*diff(f,ci)); }
  if (k == 3) { return(diff(f,d) - di^2*diff(f,di)); }
  if (k == 4) { return(diff(f,a)); }
  if (k == 5) { return(diff(f,u)); }
  if (k == 6) { return(diff(f,v)); }
  if (k == 7) { return(diff(f,e)); }
  return(diff(f, var(k + 13)));   // k = 8..21: the constants dl..mGGG are variables 21..34
}
list FLD = D_t, D_c, D_d, D_a, D_u, D_v, D_e;
list RWS = R0_Xi, R1_W12, R2_W21, R3_H04, R4_H13, R5_H22, R6_H31, R7_H40;
int i; int k;
for (i = 1; i <= 7; i++) { print("VAL F" + string(i) + " " + string(AP(FLD[i], IEV))); }
for (i = 1; i <= 8; i++) { print("VAL R" + string(i-1) + " " + string(AP(RWS[i], IEV))); }
for (i = 1; i <= 7; i++) { for (k = 1; k <= 21; k++) { print("GF " + string(i) + " " + string(k) + " " + string(AP(dv(FLD[i],k), IEV))); } }
for (i = 1; i <= 8; i++) { for (k = 1; k <= 21; k++) { print("GR " + string(i-1) + " " + string(k) + " " + string(AP(dv(RWS[i],k), IEV))); } }
'''
cwd = os.getcwd(); os.chdir(SINGDIR)
try:
    r = singular.run(script, timeout=1800, max_rss_gb=3.5, cores="0-7")
finally:
    os.chdir(cwd)
if not r.ok:
    print("SINGULAR RUN NOT OK:", r.reason, r.error_lines[:5]); sys.exit(3)
GF = [[None] * 21 for _ in range(7)]; GR = [[None] * 21 for _ in range(8)]; vals = {}
for l in r.output.splitlines():
    p = l.split()
    if not p: continue
    if p[0] == "VAL": vals[p[1]] = Fraction(p[2])
    elif p[0] == "GF": GF[int(p[1]) - 1][int(p[2]) - 1] = Fraction(p[3])
    elif p[0] == "GR": GR[int(p[1])][int(p[2]) - 1] = Fraction(p[3])
print("D(p) = 0:", all(vals["F%d" % i] == 0 for i in range(1, 8)), "; R0..R7(p) = 0:", all(vals["R%d" % i] == 0 for i in range(8)))
def rank(M):
    M = [row[:] for row in M]; rk = 0; ncol = len(M[0])
    for col in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][col] != 0:
                f = M[i][col] / M[rk][col]; M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk
def vecmat(v, M): return [sum(v[i] * M[i][j] for i in range(len(v))) for j in range(len(M[0]))]
Lam = [row[:7] for row in GF]
print("rank Lambda =", rank(Lam))
rows = []; v = GR[0][:7]
for k in range(7):
    rows.append(v); v = vecmat(v, Lam)
print("F.1: rank [dXi4 Lambda^k]_{k<7} =", rank(rows))
Lt = [row[:] for row in GF] + [[Fraction(0)] * 21 for _ in range(14)]
big = []
for i in range(8):
    v = GR[i][:]
    for k in range(21):
        big.append(v); v = vecmat(v, Lt)
rk = rank(big)
print("F.2: rank [dR_i Lamt^k]_{i<8, k<21} =", rk, "=> Zariski tangent space of V(D^k R_i) in U x C^14 has dimension", 21 - rk)
