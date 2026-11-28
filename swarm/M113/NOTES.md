Last updated 2026-11-28 00:31 by M113 (Claude Opus 5.5)

# M113: how ~/Code/astra-AX0/STATEMENT.md was checked

## Source and form

- (AX0) [67940337] as restated at stage 10 after M48 (`swarm/M34/theorem.md` Sec. 3 states stage 9, where it is
  false); model J = X29's `inv_model.py` driven as in `swarm/M34/ax0_par.py` / `swarm/M48/j48.py`.
- Weakest form that Theorem A0's proof (`swarm/M34/theorem.md` Sec. 3) uses: the Taylor polynomials of the analytic
  normalised field at the crossing are in J_L(h, s, g_1) for EVERY L (M26 Lemma 28; analyticity: X53 verdict 1), so L
  may depend on the part and on (h, s, g_1), g_1 included; real jets only. The proof needs s(x0) = s'(x0) = 0 and
  u_0''(x0) = u_0'''(x0) = 0 (then Lemma F0): (ii)'s conclusion is exactly these five real numbers.
- Kept: all real (h, s, g_1) with g_1 != 0 (the local implication "u Killing" needs them all). Not used: X53 verdict 5
  (nested surfaces force h != s at a simple zero), which would drop the line h = s from (i) and h = 0 from (ii) if
  only "no QS field" is wanted.
- Frame as in model J / M26 (B(0) = e_z), not the astra-AX statement's B(0) = e_y. Targets written as
  varsigma'(0), u_l''(0), u_l'''(0) (the same line quantities as the (AX) statement); they equal M34's five targets
  (alpha_y, alpha_z, [x]varsigma, d_x^3 u_y, d_x^3 u_z) up to an invertible linear map on s = 0 (test D2).

## Checks (all exact over Q unless said; `runs/compare.txt`, 114 OK, no failure; `runs/m94jet.txt`)

`stmt.py` implements the statement's definitions from the statement alone (no engine import; harmonic extension,
equations, (N1)-(N4), parameters, W along l, line quantities). `compare.py`:
- A: random invariant rational jets (all levels random), L = 2..10: every row of the engine's stage-L system (X13/X12
  assembly) equals the corresponding coefficient of the statement's equations; no other coefficient is nonzero.
- B: the engine's invariant columns are a basis of P_L x V_{L-1} level by level (parity, harmonicity, independent
  dimension count), L <= 10.
- C, C2: levels <= 2 are forced by (N1)-(N3) and the stage-2 equations (sympy); W(0) = 4(h - r) on stage-3 jets,
  symbolic in (h, r, t), so (N4) <=> r = h, the engine's second jet (0, h, 1, h, 2s - h).
- D, D2: on stage-4 (and stage-5) jets in normal form, symbolic in h, s and the kernel coordinates:
  g_1 = engine's dyG_series[1] (= M48's g_1 polynomial); W(x,0,0) = 2 g_1 x + O(x^2); varsigma'(0) =
  s + (d_x d_y u_x + d_x^2 u_y)(0)/2; the engine's targets ay, az, s1, uy3, uz3 in the stated relations.
- E: positive control s = 0: exact rational jets in J_L(h, 0, g_1), L = 6, 8, 10 (engine with the u kernel
  coordinates 0, chi kernel coordinates random; engine equations vanish); stmt confirms membership, g_1 != 0, targets 0.
- `m94jet.py`, positive control s != 0 (numerical, 600-bit balls): M94's certified real (AX0) stage-9 jet (third
  model: M40/M56, via qslib JetSys(9)) is in J_9(h, s, g_1) under stmt: residuals <= 6e-173, s = -0.11304,
  g_1 = 0.20732 = W'(0)/2. So the stated definitions reproduce the known failure of stage 9 (6aa2ca0d).

Not checked: the claim itself (that some L works); that is the experiment.
