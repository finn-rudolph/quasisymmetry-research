STATUS 01:32 | now: finished; result.md is final | since last: result.md brought up to date (status paragraph, s5 table, s6.2a with the lemma 'finishing modulo p' and Proposition F, s8 ideas, s9 commands/outcomes); quick proof scripts re-run and matching; last time-boxed attempt (order-5 column of the slice table over Q, elimination ordering) did not finish and is recorded as such; INBOX empty | next: nothing running; open case and next steps are in result.md s6.2a and s8

## Log
- 21:58 read RULES/BRIEF/rows. Loaders pass.
- 22:00 Framework: F=C(S), discrete valuation nu, D = z^k D', D' primitive. Transversal (D'z unit) vs invariant (D'z in zO).
  Lemma A: positions units + transversal => a,u,v,eta regular (hand: E1,E4 for a; E2,E5 + integrality of eta for u; same v).
- 22:05 Case (2,1) (dim S=2, dim B=1): boundary point of velocity curve has a!=0 => by K3 (3) tangent of B is (-2:Y:0)
  or (-2:0:Y) in log coords => d=d0, c=c0+(omF-4)/(24 d0 t) (or mirror). On that surface (t,a) are coordinates;
  Du and Deta identities give ideal in (c0,d0,kap,consts) containing d0^4 (family 1), c0^4 (family 2). proof/fam21.sing
- 22:15 Structure: with b=a+dl*t: Db = hF-b^2+2 dl t d; G+- = g +- sqrt(hF) K solve the same 2x2 system
  (phi1' = -2Q phi2, phi2' = -2Qbar phi1), Wronskian = 2 sqrt(hF) dl. So dl*hF != 0 <=> two independent solutions.
  16cdt*A is a polynomial in (a,b,c,d,u,v) (t enters only via cdt and dl*t=b-a).
- 22:25 explore/: all-large grading: top forms P_l(T=dl*t,c,d,a,u,v,e) parameter-free (Ptop.txt), top field Ftop.txt.
  std of (P_0..P_7) in 7 vars too slow (>300 s mod p). Fixed points of top flow with Tcd!=0: mu=1: two points
  (c+d=-59/58, 37T=16(d-c), 116d^2+118d-29=0); rows' top forms do not vanish there; mu=0: none.
- 22:38 explore/grad1.out: table of constants occurring in leading forms for gradings (th_t,th_c,th_d,th_V).

- 22:46 survey explore/trop1.py, trop2.py (generic numeric constants, mod p): poles of t, box |orders|<=3: 3617 leading-form
  signatures, 3407 inconsistent, 210 survive (e.g. inflection type (t,c,d,a,u,v,e)=(1,1,-1,1,0,0,0), k=0). Map only, not proof.
- 23:10 lost 20 min: alllarge_fix.sing first version had F_T/T instead of F_T and ran a lift on a non-unit ideal. Fixed.
- 23:12 explore/bopen.res: mod 32003 the ideal (P_l, Dtop P_l at T=1, w*c*d-1) is the unit ideal (113 s). Q version running
  (proof/alllarge_open.sing -> alllarge_open.out).
- 23:16 proof/inflection_lead.py: in stratum th=(1,1,-1,1,0,0,0) leading forms of R0..R7 contain only dl, omG and vanish
  identically after a=-dl*t. proof/structure_check.py: Db = hF-b^2+2 dl t d and the formula for 16cdt*A hold exactly.
- 23:18 scaling stratum th=(-2,1,1,1,1,1,2): lead(R0) = -a^3(2 lFG + omF omG); lead(R3..R7) = -(1/24) binom(4,j) t^-j a^4
  (3 mFGG + 2 omG lFG + 3 omF lGG + omF omG^2): conditions on constants (not robust).

- 23:44 INBOX empty. Zero-of-t survey done: 2326 leading systems, 2292 inconsistent, 34 consistent (generic constants mod 32003; map, not proof). Survivors: (i) pi=0 (k=1): t->0 with c->0 or d->0, velocities finite; (ii) t->0, c,d poles, u,v poles; (iii) pi>0 types.
- 00:01 INBOX empty. Inflection stratum: coordinates zeta=1/t, x=tc, y=d/t. Order 1 exact (inflection_sub.sing). Series mod p (inflection_series.py): rho_q=0 for q=0,1,2 for all rows, rho_3 proportional to one function (ratios depend only on x,y), R7 also rho_3=0. So inflection cannot be excluded by a low-order local argument; constants hFF,lFF,lFG,lGG enter at order 3.
- 00:15 INBOX empty. inflection_sym.sing (Singular, parameters = constants + point) gives exact orders 1-3 in 62 s; earlier bug (solved coefficients lost their z-weight) fixed. Order 4 running (order 4 solved after 227 s, rows pending).
- 00:20 Exact Theta3 cross-checked against inflection_series.py (independent, mod p) at 4 random points: rho_{0,3}*2^18*5*x^3*y^2*phi^2 = Theta3. Note inflection_sym.sing works with rows cleared by x^p*y (p=1,2,2,3,3,3,3,3), so its printed denominators differ from the true c_l by these monomials. Theta3 is jointly affine in (hFF,lFF,lFG,lGG); coefficient of lFF = -163840*dl*(20y+dl)*x^3*y^2*phi^2. Determinants of the linear systems: 5*dl*x^2y^2phi^4 (n=1), 16x^4y^4phi^6 (n=2), 324x^4y^4phi^6 (n=3).
- 00:27 INBOX empty. Rank table (inflection_rank.py, on Theta3=0): order 4: all rows 2, six rows without level-5 constants 1, R2+R7 2; order 5: 7; order 6: 8.
- 00:48 INBOX empty. Slice data (field constants (3,5,7,2,11,13,17,19), x0=2,y0=5; unknowns a0,u0,eta0,mFGG,mGGG,mFFG,hFFF,mFFF): dims 7,5,2,empty for orders <=3,4,5,6 (mod 32003; over Q confirmed for <=4, order 5,6 running). o4test in 6 variables mod p did not finish in 10 min (removed).

01:04  inflection_slice_minors.sing: FREE (16 constant-free conditions) = curve in (a0,u0,eta0); REST 15 rows affine in the 5 constants, orders 4,4,5x5,6x8. Mod 32003: FREE + minors of rows (1,3,4,5,8,9), (1,3,4,5,9,10) = unit ideal, <1 s. Over Q: first attempt hit 100 s limit (cpu shared with two other jobs); rerun in background with 1000 s.

01:23  Prop F (exact): FREE (16 constant-free conditions, a curve) + two 6x6 minors of [M|b] (rows 1,3,4,5,8,9 and 1,3,4,5,9,10; 106 terms each) = (1) over Q on both slices. Method: exact reduced GB of (FREE, minor1) over Q (zero-dim, vdim 89, 3 s), p-integral, then unit ideal mod 32003 => unit over Q (free Z_(p)-module, determinant of multiplication by minor2 is a p-adic unit). Checked also with p=10007 (slice a) and 30011 (slice b). Direct Q computation (minors3) confirmed after 508 s. Weighted-homogenization certificate (cert, cert2) does not apply: zeros at infinity mod p. num5: order 5 solved at 325 s, time limit before residuals. Idea noted in result.md s8: same lemma for Prop D and for x0,y0 symbolic.

01:28  Final state. Proved: Theorem 1, Lemma A/Cor A1, s2.3, Prop C, Prop E (all constants, delta != 0), Prop F (two numeric slices, exact). Not proved: the statement for S generically finite over B; Prop D over Q (mod 32003 only); column q_max=5 of the slice table over Q (mod 32003 only). Unfinished runs recorded in result.md s9: inflection_slice_test over Q (order-5 step), inflection_slice_exact, inflection_num5, alllarge_open over Q, alllarge_probe.