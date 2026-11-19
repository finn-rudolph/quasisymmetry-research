Last updated 2026-11-19 06:28 by M50 (Claude Opus 5.5)

# M50 notes: second engine for hypothesis (c) (CORE10)

Status: FINISHED 06:28 (all four steps + symbolic version). Final account: result.md. Lane stopped.

## Done
- `e50.py` (independent exporter, own c-jet elimination with constant pivots at a point): stage <= 10 at p0 mod
  2147483629 in 1.3 s. Raw rows per stage 4, 4, 12, 12, 24, 24 (T, D coefficients of degree w-4; sigma-even ones and
  degree 0 checked to vanish). After the c-jet elimination: 1, 2, 8, 8, 18, 18 conditions = 55, the same counts as
  qexp's symbolic export. The top c-jets enter linearly with constant coefficients at every stage (checked).
- First-principles check of the coordinate map (`--linecheck 7`): on l, u = grad F x grad G / W gives u.B = 1,
  u_y B_z - u_z B_y = a(X), F'/(2F) = k(X), W/(2 k b^6) = g(X) of (E0), all to X^7, at p0 mod p. So the adapted
  variables are the line functions of M25 Lemma 3 (gamma_3 formula and (E0) confirmed on Cartesian fields).

## Plan
1. `e50.py`: independent exporter (K38 style). Builds chi from the adapted jets (map written from M25 theorem.md
   Lemma 3 / Sec. 2.1 and M27 theorem.md Sec. 1, not from qexp code), computes B, F, G, H, T, W, D in Cartesian
   Taylor series, outputs the Taylor coefficients of T, D of degree w-4 (stage w <= 10) with c-jets as variables.
   Self-check of the coordinate map from first principles: on the line, a = u_y B_z - u_z B_y with u = grad F x grad G / W,
   and g = W / (2 k b^6) must reproduce the input a(X) and g(X) of (E0).
2. c-jet elimination (own code), then at 3 random points + p0, mod a large prime, stage by stage:
   I_w(mine) = I_w(qexp) for w <= 9 (Singular std/reduce both ways), and for w = 10 (I_10 = [1] at generic p, so
   ideal equality is empty) span(NF(stage-10 rows mod std(I_9))) equal for both exporters.
   qexp reference: `swarm/M31/runs/i3_L10.json` (symbolic export, 55 rows, generated after the last change of qexp.py).
3. Line p0 + t(2,3,5): Singular elimination in CORE10's order from e50's conditions; pivots factor-checked; core compared
   with CORE10 restricted to the line.
4. Hash-check patch proposal for `swarm/M46/m46lib.py` `load_core`.
- Step 2 (`cmp2.py`, batch `step2_all.sh`, output `runs/step2.txt`): e50 vs qexp's symbolic export (i3_L10.json)
  specialised, mod P = 2147483629, at p0 and (7/3, 11/5, -13/6), (-17/9, 23/7, 5/12), (29/8, -31/10, 19/13); the second
  point also mod 2147483587. AGREE at all five: I_9(e50) = I_9(qexp) (each side's rows of stage <= 9 reduce to 0 modulo
  the other's, after the triangular elimination of the 14 stage-9 unknowns + Singular std of the 5-variable core;
  reduced bases of the two cores identical), and the stage-10 rows span the same space modulo I_9 (rank 9 = 9 = joint).
  Negative controls (Re c_3 doubled at X^7, X^4): both DISAGREE (X^7: a8v, nr8, nr9, ni8 no longer cancel; X^4: rows of
  stage <= 9 not in the other ideal, stage-10 ranks 9/18/25). Evidence: CLAIM (mod p, sample points).
  Note: std of the intermediate ideals I_7, I_8 (positive-dimensional, 11-15 variables) does not finish in Singular in
  minutes (`runs/diag.out`); hence the triangular route.
- Step 4: patch proposal `m46lib_hash.patch` (pins sha256 6760dd27...1063 of coresym_L10.json.gz and tags the cache
  with it; stale or untagged cache rebuilt). Tested on a scratch copy: builds in 8 s, cache hit, stale tag rebuilt,
  content identical to M46's present cache (sha256 f1b3a245...).
- Coordinate map exact over Q at p0 and (7/3, 11/5, -13/6) (`linecheck_q.py`, `runs/linecheck_q.txt`).
- Step 3 input: `e50line.py 1,-2,3/2 2,3,5` (60 s, 0.2 GB): 55 conditions on the line over Q[t]; c-jet block
  determinants const * g0^e (e = 2, 0, 1, 4, 8, 14 for stages 5..10); top jets a8, a9, m8, m9, s7 cancel.
  Checked against qexp at 2 random points of the line mod P (`cmp_linepts.py`, `runs/cmp_linepts_p0_235.txt`): AGREE.
- Step 3 elimination (`elim_line.py`): first version with t as a ring variable and guard stripping by division was
  far too slow (Singular's division by 1 + 2t is quadratic in the size); now t is a parameter (Q(t)), exact
  substitution v = -rest/cf and cleardenom. Running; log `runs/elim_p0_235.txt.core.log`.
- Step 3 elimination DONE (`elim_line.py`, Singular, t a parameter, 57 s; log `runs/elim_p0_235.txt.core.log`, core
  `runs/elim_p0_235.txt.core`): all 18 unknowns eliminated in CORE10's order, each pivot row linear in its unknown with
  coefficient = constant * h0^a g0^b s0^c on the line (exact factor test in Q(t)); 16 of 18 monomials identical to
  core10.log, a6v (g0^2 s0 vs g0 s0) and nr6 (h0 g0^3 vs h0 g0) differ by powers of g0 only. s6v absent from the result,
  no eliminated unknown left; 19 polynomials remain (7 of stage <= 9, 12 of stage 10).
- Core vs CORE10 on line 1 (`cmp_core.py`, `runs/cmp_core_p0_235.txt`): not literally proportional (2 of 19 e50 polys
  proportional to CORE10 polys; CORE10's #2 and #14 are proportional to each other on the line), but at 3 random t mod
  P: the stage-<=9 parts generate the same ideal (reduced std equal, vdim 536 both) and the stage-10 parts span the
  same 5-dimensional space modulo it (ranks 5, 5, joint 5); stage-10 ideal [1] for both. AGREE.
- Line 2 (p0 + t(-6,2,9)): `e50line.py` 56 s; conditions agree with qexp at 2 random t (`runs/cmp_linepts_p0_m629.txt`);
  Singular elimination: identical pivot pattern (18/18 monomial, same exponents as line 1), s6v free, 19 left
  (`runs/elim_p0_m629.txt.core.log`); core vs CORE10 AGREE as for line 1 (`runs/cmp_core_p0_m629.txt`).
- Negative controls of cmp_core (`runs/cmp_core_negctl.txt`): s1v^2 added to one e50 stage-10 core poly -> ranks 5/6/6
  DIFFERENT; added to a stage-9 one -> stage-9 ideal becomes [1] (vdim 0), DIFFERENT. Both detected.
- Symbolic export DONE: `e50line.py sym` (3 min, 0.45 GB; `runs/e50sym.txt`): 55 conditions, block determinants
  const * g0^e as on the lines; output `runs/line_sym.sing.out` (6 MB, not in git; regenerate with the command).
- SYMBOLIC elimination DONE (`elim_line.py runs/line_sym.sing.out runs/elim_sym.out sym`, Singular over
  Q(h0, g0, s0), 99 s, 0.13 GB): all 18 pivots const * h0^a g0^b s0^c with the SAME exponents as on the two lines,
  s6v free, no eliminated unknown left, 19 polynomials (7 + 12). Summary `runs/elim_sym_pivots.txt`; core
  `runs/elim_sym.core.out` (6.8 MB, not in git).
- Content check (`cdchk`, rerun of all three eliminations; symbolic core byte-identical): the only non-monomial content
  ever removed is 8h0 - g0 of the raw stage-7 row D[0,3,0] (on the lines 13t + 10 and 5t - 1). qexp's D[0,3,0] has
  the same content (`content_sym.py`, `runs/content_sym.txt`). So e50's elimination is valid off
  h0 g0 s0 (8h0 - g0) = 0, p0 included.
- Symbolic core vs CORE10 (`cmp_core_sym.py`, `runs/cmp_core_sym.txt`): 2 of 19 proportional over Q(h0,g0,s0); at 3
  random points mod P: stage-9 ideals equal (vdim 536), stage-10 spans equal mod it (rank 5). AGREE.
- Raw rows symbolic (`cmp_raw_sym.py`, `runs/cmp_raw_sym.txt`): 9 of 55 e50 rows proportional over Q(h0,g0,s0) to
  qexp rows (stages 5, 6 all; stage 7: 6 of 8); later rows differ by I_{w-1} elements (c-jet pivots).
- Pitfall (KNOWLEDGE K31 candidate): in Singular `continue` inside a `for` loop skips the increment (infinite loop;
  tested). Singular `division` by a non-monomial (1 + 2t) is quadratic in the size: use a parameter ring (0,t) and
  cleardenom instead.
