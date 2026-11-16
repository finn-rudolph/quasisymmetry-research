# M22 notes (stellarator-symmetric vacuum QS: zero strain along the symmetry line)

**Status (15 Nov, ~21:55, FINAL):** see `result.md` (summary, evidence levels) and `theorem.md` (proofs).
PROVED: Lemma 1 / Corollary 3 (S_u = O(rho^2) on a symmetry line with F' != 0 => u Killing), Proposition 2 (zero line
strain = osculating Killing fields; base case <=> u|_l affine), Proposition 4 (exact helical rank-one family, second
jets a h^2 = k (r - h)), and the conditional theorem (B, R => cases (2), (3)).
CLAIM (exact mod p on fixed second jets / planes, a few slices in characteristic 0): B(9) (zero strain ALONG the
line forces the Killing 2-jet; false at stage 7) and R(9) (dG = 0 along the line with strain != 0 only on the helical
hypersurface, there G = 0 to visible order at L = 9, 11, 13; complex-only extra locus 4h^2 + k^2 = 0).
OPEN: B and R for all real second jets (full parametric runs exceed 2 GB; `cluster/README.md`), R at all stages,
Q certificates, X29's pointwise statement, the pressure analogue. Rounds 1-5 below are the working history.

## Setting
E: Delta chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1. sigma(x,y,z) = (x,-y,-z), chi odd, u anti-invariant,
line l = x-axis. On l: B perp l, u perp l, grad F parallel l, G = 0, S_u has the single component S_x,perp
(perp = direction orthogonal to l and B). rho = distance to l.

## Round 1 (hand derivations, not yet machine-checked)
1. Zero strain on l <=> Du|_l = omega(x) x  with omega = e_x x u0'(x), u0 = u|_l. The osculating Killing field K_x is
   constant along l iff u0'' = 0. First normal derivative of S on l: S_1 = alpha (e_x e_x - e_perp e_perp),
   alpha = -u0''.(y,z).
2. INDUCTIVE STEP (n >= 2): if S = O(rho^n) then u = K + w, w = O(rho^(n+1)); leading part w_(n+1)(x; y,z);
   tr S = 0 and S B = 0 force w_(n+1) = c(x) y^(n+1) e_x (y = coordinate perp to l and B0(x)): exactly X27's example
   u = (4y^3,0,1). Then Lop(S) = div(S grad F) + 2 Hess chi : grad_B S (M21 Lemma A) at order rho^(n-1) gives
   F'(x) c(x) n y^(n-1) = 0. So c = 0 where F' != 0. Hence S = O(rho^2) on l  =>  S = 0 to infinite order => u Killing.
3. BASE CASE: need u0'' = 0. Level-2 relation: u0' = Hess_perp(F) u0 / F' on l (from u(F) = 0 and zero strain).
   Stage-5 (Lop at order rho) gives ONE linear relation (*) between alpha_y, alpha_z with coefficients from the
   3-jet of chi; the other stage-5 condition fixes a level-4 junk coordinate. More relations needed: go deeper.

## Plan
- write the inductive-step lemma with a machine check (theorem.md);
- base case: exact jet computation at a line point (invariant stage-L system + line conditions s^(j) = 0),
  first over fixed zero-strain second jets (mod p), then structure / parametric; M20's level-set form
  (Codazzi + L1 on the level set chi = 0, reflection across l) as the second angle.

## Round 2 (exact computations, mod p; CLAIM level)
Tools: `line_model.py` (X29's InvariantModel + the line conditions [x^j](d_y u_x + d_x u_y)(x,0,0) = 0 for levels
3..L-1, top level compatibility-only), `sweep_line.py` (msolve over slices), `show_eqs.py`, `elim7.py`,
`to_singular.py`, `line_param.py` (X29's ParametricModel + line conditions; free subset of a, h, omega = r).
- Level 3 with the line condition: 3 kernel coordinates k3v0 (Killing potential freedom; W = -8 k3v0 - 4 on the
  slice (1,1,1,1,-1)), k3v1 = -alpha_y/2, k3v3 = alpha_z/2; u_2 is determined by (alpha_y, alpha_z) as predicted:
  u_2 = (x(alpha_y y + alpha_z z), -alpha_y (x^2+y^2)/2 - alpha_z y z, alpha_z (y^2 - x^2)/2).
- Stage 5: ONE relation, linear in alpha: (k3v0 - 3/2) k3v1 + (6 k3v0 + 3/2) k3v3 = 0 on that slice (the relation (*)).
- Stage 7 (slice (1,1,1,1,-1), p = 32003): 15 equations in 7 active variables, dimension 3, degree 32; the
  elimination ideal in the level-3 coordinates is (*) alone. So non-Killing zero-line-strain jets exist at stage 7.
- Stage 9: 46 equations, 9 active variables; leading ideal [k3v1, k3v3, k4v1, k4v2]: the variety is the Killing
  family (free: k3v0, k4v0, k5v0, k6v0, k7v0). T*alpha_y - 1 and T*alpha_z - 1 give the unit ideal. Same on
  (2,1,1,-1/2), (1,-3,1/2,-2), (3,1/2,1,2/3), (1/2,2,1,-3), (-1,1,1,5), the umbilic (1,0,1,1) and the axis slice
  (0,1,1,2) (msolve < 1.5 s each). File runs/sweep_sw1_p32003_L9.json.
- Second prime, seeded sweep (`sweep2.py`, runs/sweep2_L9_p65521_seed1.{txt,json}): 46 zero-strain second jets at
  stage 9, p = 65521 (16 special: a = 0 incl. W = 0, h = 0, r = 0, k = -1, a = h = r = 0; 30 random rational):
  alpha_y and alpha_z in the radical on ALL of them (unit ideals), 168 s in total.
- POSITIVE CONTROL: on the slices (a,0,0,0) (k = 0, F' = 0) the explicit non-Killing solution chi = z,
  u = (xy, a - (x^2+y^2)/2, 1) with zero line strain exists, and the model finds it: T*alpha_y - 1 is NOT unit there
  (alpha_z still forced to 0). So the unit ideals are not an artefact of the line conditions.
- Which equations matter (slice (1,1,1,1,-1)): the equations of degree <= 6 are not enough, degree <= 7 (42 of 46)
  suffice; the first 29 equations in order of generation suffice. No small subsystem.
- Parametric attempt 1 (`line_param.py`, a = 1, h and omega = r free, X29's ParametricModel, protected parameters):
  52 equations, 17 variables, degree <= 11, 21704 terms; msolve crashed (rc -11) / timed out at 300 s. With h
  localised the pure-python build exceeds 300 s. No conclusion. Parametric pivots at stage 7 are multiples of h.
- Exact-Q attempt on the slice (1,1,1,1,-1): Singular `lift` over Q did not finish in 100 s (`slice_cert.py`).

## Remark on what the base case needs (for a field)
A field with S = 0 on l and u not Killing has alpha != 0 on a dense open subset of l (Lemma 1), so its real stage-9
line jets are non-Killing at all those points; B(9) must therefore hold for EVERY real second jet (a,h,r) (k = 1 by
scaling; k != 0 near the axis by X27 Lemma A): a parametric statement, or an exceptional parameter set shown empty.
Note: u Killing already means that B is Euclidean-symmetric ([u,B] = 0), so for the search (no non-symmetric QS
field) Lemma C of X27 is not even needed once zero line strain => Killing.

## Round 3: route 4, the dG = 0 alternative (W = 0 along the line), CLAIM level (exact mod p) + exact family
Tools: `wline_model.py` (InvariantModel + the conditions [x^j] d_y G (x,0,0) = 0, j <= L-4; formula
d_y G = 4 chi_xy (B_y chi_xy + B_z chi_xz) + 2 (B_y^2 chi_yyy + 2 B_y B_z chi_yyz + B_z^2 chi_yzz) on the line,
checked against X13's W = ranktwo()), `sweep3.py`, `wline_gb.py`, `wline_family.py`, `helical_check.py`.
- dG = 0 along l  <=>  g(x) = 0  <=>  W = 0 on l  <=>  H = B(B(F)) = 0 on l (in M20's chart F_tt(psi,0) = 0: the
  field strength along every field line through l has a degenerate critical point there).
  At the axis crossing: grad_perp G = -2 F0^(3/2) Q J kappa (X27 (3),(4)), so dG = 0 there iff Q_perp,perp = 0
  (Q is diagonal in (e_x, e_perp) by parity); by M1's transport of Q the rank of Q is constant along the axis.
- Sweep (stage 9, p = 32003, `runs/sweep3_L9_p32003_seed1.txt`): second jets (a,h,k,r,t) with strain s != 0 and
  W = 0 along the line: 40 slices unit (no such jet), 4 non-unit, all with a = 0, h = r (where W = 4k^2(h-r) = 0
  is forced by the 2-jet). Their varieties are LINEAR with one free coordinate per level, also at stages 10, 11.
- Explanation: the helical family chi = d phi + c Z (cylindrical coordinates about an axis A perpendicular to l),
  u = alpha(R) d_phi + beta(R) d_Z with alpha d + beta c = 1 and alpha(R) ARBITRARY: exact solutions of E,
  stellarator-symmetric about every radial line through A, G = 0 identically (so W = 0), strain on the line
  s = (R^2 c^2 + d^2) alpha'(R)/(2 R c) != 0 unless u is Killing. Its second jets fill the hypersurface
      a h^2 = k (r - h)      (normal form with |B0| = 1; `helical_check.py`, exact sympy).
  At a = 0 this is h = r; at h = 0 (purely toroidal, c = 0 limit: chi = phi, u = d_phi + w(R) d_Z) it is r = 0.
- Confirmed: slices on the hypersurface with a != 0 ((1,1,1,2,1), (1,1,1,2,-5), (2,1,1,3,0), (1/2,3,2,21/4,1),
  (1,0,1,0,1), (2,0,1,0,-3)) are non-unit; (1,1,1,2001/1000,1) is unit.
- On the hypersurface the stage-L W-line variety (L = 9, 11) is linear and at random points of it (random values
  of ALL free kernel coordinates) G = B.grad F vanishes identically through the computed degree (7 at L = 9 for
  (1,1,1,2,1); 9 at L = 11 for (1/2,3,2,21/4,1); 6 of 7 at the axis slice (0,2,1,2,0)), W likewise
  (`wline_family.py`). So with s != 0 the W-line jets are jets of fields with |B| constant along field lines.
- Positive controls for the W-line model: (a,0,0,r,t) (constant B, u = (psi_y, -psi_x, 1)) and (a,0,1,0,t)
  (purely toroidal with u = d_phi + w(R) d_Z) are non-unit, as they must be.
- Consequence (CLAIM): a stellarator-symmetric vacuum QS field with dG = 0 along l has either zero strain along l
  (then Round 2 + Lemma 1: u Killing), or G = 0 identically near the line points with s != 0 (to every order
  tested), i.e. |B| constant along field lines: on tori with dense lines |B| is then constant on the tori.
- Stage 13 on (1,1,1,2,1): the W-line variety is still linear (k3v2 = -3/2, free k3v1, k4v2, k5v1, k6v2, k7v1,
  k8v2, k9v1) and G vanishes identically through degree 11 (all computed) at random points
  (`runs/wline_family_L13.txt`). So (R) holds at L = 9, 11, 13 on the exceptional slices tested.
- The hypersurface is the degeneracy of the normal Hessian of F: with g = 0 on l the level-2 relations give
  Hess_perp(F) u0 = F'(u0' - 2 s e_perp), Hess_perp(F) B0 = -F' B0', and det Hess_perp(F) = 0 <=> a h^2 = k (r - h).
  (For the helical family F = F(R), so Hess_perp F has rank one.)
- PARAMETRIC along a line (`wline_param.py`, X29's ParametricModel + pseudo-elimination with parameter-only pivots
  + Rabinowitsch guards): (a,h,k,t) = (1,1,1,1), r free, stage 9, p = 32003: core 29 equations in (r, 4 kernel
  coordinates); with the guards s != 0 (r + 1), Phi != 0 (r - 2) and the pivot factor (r - 17/4) the ideal is (1)
  (0.95 s). The pivot slice r = 17/4 is unit by itself. So on this line the exceptional set is exactly r = 2.

## Round 4: second primes, parametric attempts, cluster package
- Both sweeps repeated at the other prime on the same slice lists: B(9) on 46 slices at 32003 AND 65521 (all ok;
  `runs/sweep2_L9_p{32003,65521}_seed1.txt`); R(9) on 44 slices at both primes (40 unit; the same 4 slices with
  a = 0, h = r non-unit; `runs/sweep3_L9_p{32003,65521}_seed1.txt`).
- Parametric B(9), `core_param.py` (pseudo-elimination with parameter-only pivots, content in the pivot factors
  stripped, Rabinowitsch guards): h free (a = r = 1): core 46 equations, 10 variables, 52443 terms, pivots = powers
  of h; msolve rc -11 after ~280 s under the 2 GB cap (both tests). (h, omega) free: 11 variables, 131812 terms, rc -11
  after 70 s. a free (h = r = 1, chart a != 0, symbol solved over Q(a), 108 s build): 11 variables, 87437 terms, no
  further pivots; not solved locally. No conclusion from any of these: memory, not mathematics.
- Parametric R(9), `wline_param.py`: line r (a = h = k = t = 1): UNIT with guards s, Phi, pivot (r - 17/4); the pivot
  slice is unit by itself. Plane (h, r): core 24 equations in 6 variables, 15200 terms, pivot factors h and
  h^2 + ... ; msolve timed out at 400 s (no crash). Linearisation in the monomials of the kernel variables is rank
  deficient (11 of 22), so maximal minors give nothing (`wline_minors.py`).
- Exact Q on the slice (1,1,1,1,-1): Singular `lift` (Q and F_p) does not finish in 100 s; `std` over Q was given
  25 min (see below for the outcome). msolve's F4 needs 0.4 s mod p, Singular's Buchberger is the bottleneck.
- Cluster package: `cluster/README.md` (generator commands for the msolve inputs of the parametric B and R jobs,
  expected answer [1] for each). ASK posted.

## Round 5: characteristic 0, small-field exhaustive scans, a complex-only exceptional locus
- Characteristic 0 (msolve, multi-modular GB over Q, probabilistic): B(9) unit on (1,1,1,1), (2,1,1,-1/2), (0,1,1,2),
  (1,0,1,1), (1/2,2,1,-3), (3,1/2,1,2/3); R(9) unit on (1,1,1,1,1), (2,1,1,1,2), (1/2,-1,1,3,1) and non-unit
  ([k3v2]) on the helical slice (1,1,1,2,1) (`slice_q.py`, `runs/slice_q.jsonl`).
- B(9) also holds on zero-strain slices lying ON the helical hypersurface ((1,1,1,2), (2,1,1,3), (1/2,3,2,21/4),
  (0,2,1,2)): the ideal is the linear Killing ideal there too.
- Singular std over Q on (1,1,1,1,-1): no result in 25 min. No exact-Q certificate.
- Side question (zero strain at ONE point, no line conditions, W != 0 guard, stage 9): msolve timed out (200 s),
  undecided (`point_s0.py`).
- ROUTE 4, exhaustive line scans (`scan_wlines.py`): model with (h, r) free, (a,k,t) = (1,1,1); for EVERY h in F_p
  the r-line is decided over the algebraic closure (guards s != 0, Phi != 0, pivot factors; pivot slices checked
  separately).
    p = 103 (-1 a non-square): no non-unit line at all (`runs/scanwl_103.txt`).
    p = 101 (-1 = 10^2): non-unit exactly at h = 5 and h = 96, i.e. 4 h^2 + 1 = 0 (`runs/scanwl_101.txt`);
    p = 65521: h = 44909 = i/2 is non-unit, its 19 neighbours are unit (`runs/scanwl_65521.txt`).
  So R(9) has a COMPLEX-ONLY exceptional locus (at a = 1: h = +-i/2, two values of r on each): jets with W = 0 along
  the line, s != 0, off the helical hypersurface exist over C but not over R (as far as tested). First seen as the
  deviations (5,5), (5,56) of a point scan over F_101^2 (`scan_wplane.py`, stopped), where the rational slice
  (1,5,1,5,1) is unit at 32003, 65521, 103 and non-unit only at 101. Consequence: a parametric certificate for R (and
  possibly B) must be real-algebraic or carry such sum-of-squares guards (as for M18's quadric); added to
  cluster/README.md.
- The complex locus depends on k as 4 h^2 + k^2 = 0: p = 101, (a,k,t) = (2,1,1): h = 5, 96; (1,2,1): h = 10, 91
  (`runs/scanwl_101_a2.txt`, `scanwl_101_k2.txt`). More planes with -1 a non-square: p = 103, (a,k,t) = (3,1,2);
  p = 107, (1/2,1,-3), (-2,1,5), (5,1,0), (7,-1,1/3): no exceptional line (`runs/scanwl_103_a3t2.txt`,
  `runs/scanwl_107_*.txt`; see the DONE lines).
- BASE CASE with the Killing-potential coordinates SPECIALISED (`core_kappa.py`; k3v0, k4v0, ... set to random field
  elements, the low parameters free, pseudo-elimination, msolve with T*(alpha_y + c alpha_z) - 1 and pivot guards):
    h free (a = r = 1), p = 32003: unit (0.1 s; core in (h, k3v1, k3v3, k4v4));
    (h, omega) free: unit at a = 1 (p = 32003, 12 s), a = 1/2, a = 0, a = 3 with k = -1 (p = 65521, 3-13 s);
    a free (h = r = 1, chart a != 0), p = 32003: unit (0.2 s; guard a^2 + 16777);
    (h, omega, k3v0) free: msolve rc -11 after 382 s; (a, h) free: 255184 terms, rc -11 after 222 s;
    (a, h, omega) free: 549659 terms, rc -11 after 307 s (memory).
  So: for the chosen Killing-potential values, B(9) holds for ALL (h, r) in the algebraic closure off the guard curves
  (h = 0 and one conic-like curve depending on the chosen values), at each of the four a's. In the 8-dimensional
  space (a, h, r; k3v0..k7v0) the set E where B(9) fails is constructible; the fixed-slice runs show that its
  projection to (a,h,r) is not dense, these runs that its projection to (a; k3v0..k7v0) is not dense. (These are
  coordinate slices, so no bound on dim E follows; E could still be a thin set.)
- The exhaustive F_1009 point scans of two parameter lines for B(9) (`scan_line.py`): see the SCAN DONE lines in
  `runs/scan_h_1009.txt`, `runs/scan_omega_1009.txt` (slow: about 1.5 s per value).
- F_1009 exhaustive scan of the line (a,h,k,r,t) = (1,h,1,1,-1), EVERY h in F_1009 (fixed-slice model specialised
  from the parametric one, Killing-potential coordinates free, target alpha_y + c alpha_z): B(9) holds at all 1009
  points, no msolve failure (`runs/scan_h_1009.txt`, 2568 s). -1 is a square mod 1009, so a complex locus of the
  type 4h^2 + k^2 = 0 would have shown up: none for B on this line. The omega-line scan was started after it
  (`runs/scan_omega_1009.txt`, outcome there if it finished).
- 22:00: the orchestrator runs the parametric jobs (B_h, B_a, B_hw, R_hr) on the cluster (swarm/ORCH/cluster/JOBS.md);
  not rerun locally. Added to `cluster/README.md`: the corrected expectation for R_hr (non-unit because of the complex
  locus), the guarded variants (`--cguard`), variants without pseudo-elimination (`--nopseudo`, `line_param.py
  --export`: no pivot locus excluded), R with a free, and the 65521 replicas. ASK posted.
- EXACT Q (22:05): R(9) on all 40 off-hypersurface slices of the sweep: Singular `lift(I, 1)` is instant on these
  small systems (4 kernel variables, 27 equations); identities 1 = sum T_i E_i verified with flint on 35 slices, a
  non-zero rational constant equation on 5 (`cert_batch_w.py`, `runs/cert_batch_w_L9.{txt,json}`; single slice:
  `slice_cert_w.py`). B(9) on the axis slice (0,1,1,2,-2): Singular lift over Q finishes in under 2 min (7 kernel
  variables, 39 equations; multipliers with 6500-digit coefficients), both identities verified with flint
  (`slice_cert.py`, `runs/cert_a0_L9.verify.json`). On a != 0 slices (9 variables) Singular does not finish.
  theorem.md Proposition 5.
- B(9) exact over Q on four more axis slices: (0,1,1,1,-1), (0,2,1,2,-2) (h = r: singular Q, W = 0), (0,1,1,0,0),
  (0,1,1,-3,3): all lift identities verified (`cert_batch_b.sh`, `runs/cert_batch_b_a0.txt`). A 45-minute lift on
  the generic slice (1,1,1,1,-1) was started (`runs/cert_batch_b_generic.txt`).
- Axis plane a = 0 with (h, omega) and ALL kernel coordinates free (`core_param.py --pars 0,1,1,1,-1 --free h,omega`,
  p = 32003): core 45 equations, 9 variables, 22390 terms; msolve rc -11 after 370 s (alpha_z test) and timeout at
  400 s (alpha_y test): undecided locally (`runs/core_a0_hw_p32003_L9.txt`); added to cluster/README.md.
- F_1009 scan of the second line (a,h,k,r,t) = (1,1,1,w,-w), every w in F_1009: B(9) holds at all 1009 points, no
  failure (`runs/scan_omega_1009.txt`, 1399 s).
- Singular lift over Q on the generic slice (1,1,1,1,-1), 45 min limit: did NOT finish (timeout, rc 124, about
  1.3 GB resident at 23 min); no certificate (`runs/cert_batch_b_generic.txt`). (Its output file had been unlinked by
  a clean-up while it ran, hence the grep message in the log; the rc 124 is the timeout itself, so the outcome
  "not finished" is unaffected.) Exact-Q B(9) on slices with a != 0 remains open.
