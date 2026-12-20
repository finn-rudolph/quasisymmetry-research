STATUS 12:46 | now: numerical periodic control for the two rows R20,R32 (reversible shooting) | since last: six V rows generated; constant-state map is a submersion in (P,A1,H40,H23,H32,H50) => no period-integral/monotone identity positive at second order (lemma, to be written); H^2 form Dw=w^2-2i Im(w) zeta; transport form R20=c0+Df-(2p+X)f | next: write result.md by 14:30

# M296 notes

Start 10:52 EST, deadline 14:51 EST (2026-12-20).

## Done so far (details go to result.md)

- `gen_rows.py`: six V rows from X312 `metric.rankone("V")` (keys (2,0),(3,0),(3,2),(4,0),(4,2),(4,3)), 2 s.
- `zeromode.py`: value of every row on constant states (p=X0, Y=(1/K0-K0 X0^2)/2).  Pivots on the constants:
  R20:-2 P, R32: A1/2, R30: 12 K0 H40, R43: 2 K0 H23, R42: 6 K0 H32, R40: 20 K0 H50 (triangular in that order).
  So the constant-state map (constants)->(six rows) is a submersion at every constant state.
  R43 is NOT zero on constant states off the even class (X0=j=H13=H23=H05=0).
- `rawcols.py`: R20 = c0 + Df - (2p+X) f with f=c1 the raw second curl coefficient (17 terms, first order):
  f = 4G' + 2XG + 2Kp + 2rY' + 4 r p tau - a X P + j F + (2e-1) z - 2 I^2 X  (r=1/K, a=F-2/K, z=KX, d3=0).
- Structure: w=X+i/K in the upper half plane, zeta=p+iY:  Dw = w^2 - 2i Im(w) zeta.  F = |w|^2/Im w is the norm of
  the parabolic Killing field w^2 d/dw, 2 sqrt G the speed relative to its flow.
  F-adapted frame: zeta = u (A+iB), u=-i(z+i)/(z-i), B = F'/(2F), A = (z'+F)/2 - zB;  G=A^2+B^2.

## Dead ends
- (none recorded yet)
