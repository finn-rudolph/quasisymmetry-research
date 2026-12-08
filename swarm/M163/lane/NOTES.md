STATUS 00:58 | now: FINAL. result.md is complete: statements A-G first, relation to (T) with proofs, proofs, what is open, ideas not pursued (incl. the outcome of the one-mode continuation experiment), code table; no computation is running | since last: the last background run (v4, same path) was stopped by its time limit at |s| = 0.0052, same trend (noted in section 6) | next: nothing | inbox empty at 00:58

## Working notes

### Reformulations of (T)
- (T) <=> every irreducible component of Z_inf (largest D-invariant closed subset of Z) of dim >=2 lies in Stat(D)
  <=> Z_inf \ Stat(D) has dim <= 1 <=> finitely many invariant curves carry all nonconstant solutions in Z
  <=> every nonconstant solution is isolated modulo translation.
- Geometry: pair <=> harmonic chi with H=h(F,G), W=w(F,G). Canonical coords (F,G,chi): B = G d_F + h d_G + F d_chi,
  beta = dchi, mu = dF dG dchi / w, u = d_chi. Realization = flat metric g with g(B,.)=dchi, vol_g = mu.
  D-flow = chi-translation. S of dim>=2 = nontrivial family of realizations of the same profile.

### Exact facts found (scripts in work/, all run from the M163 directory with pyenv/bin/python work/NAME.py)
- syzygy_explicit.py: R4 = 4/t R3 + t c R1 - tau1 R0;  R5 = 6/t^2 R3 + (c+a/4) R1 + t c R2 + 1/4 DR1 - tau2 R0;
  R6 = 4/t^3 R3 + (2c/3+2d/3+a/6)/t R1 + (c-a/6) R2 + DR1/(6t) + DR2/6 - tau3 R0;
  R7 = 1/t^4 R3 + (c/6+d/6+a/24)/t^2 R1 + (c/4+d/4-a/24)/t R2 + DR1/(24 t^2) + DR2/(24 t) - tau4 R0;
  tau1 = -2cd+cu-dl*omG/6; tau2 = (-4cd+5cu/2-dv/2-dl*omG/2)/t; tau3 = (-2cd+2cu-dv-dl*omG/2)/t^2;
  tau4 = (cu/2-dv/2-dl*omG/6)/t^3.
- fibre.py: m-coefficient matrix A of (R1,R2,DR1,DR2): det A = -dl^8 Da Db / t^2; minors rows(1,2,3) ~ Db, rows(1,2,4) ~ Da,
  rows(1,2) unit. Generic rank of d(R0,R1,R2,R3,DR1,DR2)/dP = 6. On Da=0 (resp Da=Db=0) the m-system is inconsistent
  at a random point. At a Killing point the 6x7 Jacobian has rank 6.
- killing.py: at a random rational Killing point Lambda invertible, charpoly irreducible, Krylov rank of dXi4 alone = 7;
  total tangent space of invariant scheme (constants free) = 10 = Killing family.
- symmetries.py: weights; J[R0]=R0, J[R1]=-t R2, J[R3]=t^4 R7, J[R4]=t^2 R6, J[R5]=R5; D J = J D.
- level4_source_check.py: on C3=w11=(w11)'=0: K e12 - 3 Kb e03 = 0 (raw source rows).
- numerics (probe*.py): Y_m = {D^k R0 = 0, k<=m} drops by one each step at random constants (m<=6).
- resonant_exact.py [axi]: symmetric constants (omG=lFG=mFFG=mGGG=0), reversing map theta; at symmetric Killing points
  spec(Lam) = {0, +-l1, +-l2, +-l3}; 7 polynomial equations (E) for a surviving pair; Krawczyk-certified solutions:
  axi: t=-1, c=-0.18182166692841752700660534121920, dl=4c, omF=4.2903643951, lGG=3.8859602540, mFGG=-19.3876937188,
  mu=0.26276050250614302; helical: t=-1, dl=1, c=0.19027823893424293, omF=4.2859554047, lGG=2.9209323469,
  mFGG=-13.3724761633, mu=0.58836377386680558. Scaling by mu=i gives real data (t=1). dim T_p = 2 exactly (5x5 minor),
  Omega = det[Lam b1,Lam b2,Lam b3, D''[e1,e2]] != 0 (interval). 6x7 Jacobian has rank 4 there; fibre still a curve (num.).
- resonant_exact.py part 6: rho_j(R_i) = dR_i.q_j + 1/2 R_i''[e_j,e_j], q_j = -1/2 (Lam - 2 lam_j)^(-1) D''[e_j,e_j]; all nonzero
  (interval) at both data; axi: rho_1 = -1.2071, -2.6167, 2.6755, -0.4990; independent laurent script agrees (15 digits).
  Consequence (result.md Thm G.5): Z_inf = Killing family near (p*,kappa*) in the total space (arc + frequency argument).
- (T1) = dim T_p Z_inf <= 1 everywhere: FALSE. (T1') = same at nonstationary points only: open, implies (T).
- onemode.py (float): Killing data with exactly one surviving mode exist (general constants, real coords in the complex chart);
  dim T_p = 1, det(Lam - 2 lam) != 0, rho(R_i) != 0 at both examples found (seed 1). Fast evaluator: power tables per variable.
- zdim.py: Groebner dim of Z(kappa) mod 32003 does not finish (300 s random constants, 150 s dl=1 only): dropped.
- initforms.py: top jet-order part (weights u,v:1, eta:2) of all six generators is divisible by (u^2+uv-eta)(uv+v^2+eta)
  (= top parts of Du, Dv), constant-free; R0 = -16 t^2 c d eta^2 + ... (monic in eta up to a unit).

- onemode_real.py (float): REAL Killing datum (helical, torsion 0.471, non-symmetric constants) with one real surviving mode,
  dim T_p = 1, rho(R0) = 7.256, rho(R1) = -1.560+15.850i, rho(R2) = -conj(rho(R1)), rho(R3) = 1.283+2.764i: second-order rigid.
- onemode_curve.py: Taylor coefficients r_{i,k} of R_i along the invariant curve of D tangent to the mode (FFT sampling);
  r_{i,2} = rho; all r_{i,k} (k = 2..5) nonzero at the example. Real continuation to rho = 0 hits a fold near s = 0.48;
  complex continuation (onemode_curve_c.py) used instead.
- Theorem B items 3-4 have a general form (no derivation needed): irreducible incidence variety of dim N+1 with one point
  whose fibre has 1-dim tangent space => jumped fibres only over a closed set of codim >= 2.
- 1:2 resonance on the symmetric resonant curve between dl = (19/20)^4 and (19/20)^5 (det(Lam - 2 lam1) changes sign).

- onemode_curve_c.py: FIRST VERSION WAS WRONG IN METHOD (divided by current |dR_i| => non-holomorphic => complex paths hit folds).
  Corrected (constant ND0): phase 0.9 path reaches |s| = 0.006; |omG| grows as s -> 0 (log-log slope -0.44; exponent not decided);
  looks like the branch runs to infinity as s -> 0; not established. No datum with r_{i,2} = 0 reached.
### Lessons
- do not `cd` into work/ in a compound command (edits outside cwd get denied); run everything from M163 root.
- clock: check `date` often; my sense of elapsed time is unreliable.
- system python3 has no mpmath/numpy: every script that needs them must be run with pyenv/bin/python.
- background jobs: write output with `python -u ... > file` (no `| tail`), otherwise nothing is visible until the end.
