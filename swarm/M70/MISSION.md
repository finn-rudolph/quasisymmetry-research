Last updated 2026-11-22 12:29 by the brief writer of M70 (Claude Opus 5.5)

# M70: E_T as the container of (i)'s failure set: the odd core, E_T on planes, and (i) along a curve

You are lane M70 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`.

Model: Opus at maximum effort (a computation-led lane: the structural step the question asked for was found by the
prior-art check; what remains is exact symbolic work and measured formulations). Cores: as written by the orchestrator
into `swarm/.state/M70.cores`; 3 GB per process, `SW_MEM_GB` up to 6 for one run at a time when needed (say so in
`NOTES.md`; free memory on the workstation is short). Kind: **short exploration lane with a two-step gate** (item 2):
item 1 is required; items 2-4 continue only while the gate passes.

The aim of round 10, in the user's terms: understanding first, aimed at the bottleneck of Theorem 1, (AX)(i) on the
exceptional set Z of generic validity (fact fc3ae9bc) inside the elliptic region D_ell (fact 6394de0d).

Read `PRIOR_ART.md` first: its first test changed the question, and this brief is built on what it measured.

## Working style

- Think as long as the problem needs. Create `NOTES.md` at once, with a status line at its top, and write ideas and
  results into it as they come (each computation with its file and evidence word). A successor must be able to
  continue from `MISSION.md` and `NOTES.md` alone.
- Run `swarm/sw sync M70 <TAG> "<one line>"` after each notable result.
- The items below are a map. Follow a better lead when you see one and say why in `NOTES.md`.

## The question

As agreed by the orchestrator and the user (22 Nov 11:40), re-posed by the prior-art check:

M40 Theorem 2 (fact ae63ff29, ACCEPTED): if an invariant stage-9 jet y is the truncation of a stage-10 jet, then
v(y) = (q + 4hs, -q + (g - 4h)s) lies in Pi(y) = (dP, du11)(odd part of T_y N_9). Let E_T be the invariant stage-9
jets with g s != 0 and v in Pi (v != 0 there). Then the true failure set F of (i) (parameters with g s != 0 over which
an invariant stage-10 jet exists; (i) says F is empty) lies in pi(E_T), h0 = 0 included; and

    (i)   <=>   no jet of E_T extends to stage 10.

(Not "Z ⊂ pi(E_T)": generic validity's Z is not explicit. (i) holds off closure(pi(E_T)) ∪ {g s = 0} by Theorem 2
alone.) E_T is expected to be a curve (two conditions on the 3-dimensional stage-9 cover; locally a certified smooth
real curve, M65; census, `PRIOR_ART.md` T2). If E_T can be computed, (i) becomes a statement along one curve.

The questions: is E_T computable (its points over a plane, its degree and components, mod p; its equations)? Can (i)
be decided along it, mod p on a plane and then for all parameters, and what would make that exact over Q?

## What the prior-art check found (all CLAIM unless said; `PRIOR_ART.md`, `prior/`)

- **The odd core (T1).** In M40's linearised odd matrix M = [C | c_P | c_u] (28 x 32), 22 of C's 26 pivots are a
  constant times a monomial in (h, s) (symbolic in (h, g, s), mod 65521). After them the C columns o7_4, o8_0, o8_4,
  o8_5 vanish identically (rank C <= 26 as an identity) and a 6 x 6 matrix N remains: rows 12, 16, 18 (stage 8), 21, 22,
  27 (stage 9) of M40's engine, columns (o3_0, o3_2, o3_3, o4_2, P, u11), entries jet-dependent. Pi(y) = (dP, du11)
  (ker N(y)); y is in E_T iff rank [C' | v_P N_P + v_u N_u] = rank C' (C' = N's first four columns); H = {det N = 0}.
  det C_I is a monomial times a 4 x 4 jet-dependent minor, not a monomial on the cover.
- **K45 closed mod p.** After M40's even substitution N contains no free coordinate (7 slices at two primes, and
  symbolically mod 65521): E_T is a union of whole free families. N reproduces M40's rank C, rank M and "v in Pi" at
  all 46 orbits of 7 slices.
- **Sizes.** At a slice: even core 5 equations in (e3_1, e3_2, e3_3, e4_2, e4_4), <= 187 terms, degree <= 9; N's
  entries <= 190 terms, degree <= 9, in the same unknowns. On the plane h = 1, (g, s) symbolic, with M40's reduce_ff
  (constant and parameter pivots only): 11 equations in 11 unknowns (5 even, g, s, 4 kernel coordinates w), 432 to
  19 686 terms, degree 10-21.
- **Dimension (T2).** E_T points per plane O(1), H points about p per plane: h = 1 mod 37 (0 E_T, 15 H in 600
  points), 2h + 3g + 5s = 7 mod 43 (1 E_T, 9 H in 372), M40's h = 1 mod 53 (1 E_T, 18 H in 746). A curve, not proved.
- **A second E_T point (T3).** (23, 26, 11) mod 43: M40's slice test FAILS there; stage 10 excludes all 536 jets.
- **E_T on a plane (T4): walled in the direct form.** The square system on h = 1 (`prior/et_plane.py`): msolve SIGSEGV
  at 3 GB mod 53 (a bad prime for the core: 7 x 7) and at 6 GB mod 65521 (after 671 s). On lines (`prior/et_line.py`;
  11 equations in 10 unknowns, degree <= 16) SIGSEGV at 3 GB as well, through the known point mod 43 and on a generic
  line mod 65521, where stage 10 itself takes seconds to a minute. The odd sector is small; the kernel form over
  parameters is the wall, so the plane and line systems are not yet validated by a control.

## Items (a map)

1. **The odd core over Q, exactly (start here; required).** Redo T1 as a proof-grade computation: the odd matrix
   symbolic in (h, g, s) over Q (or by CRT at several primes with a check prime), the 22 monomial pivots recorded as
   guards (K58: every cleardenom content is a guard), the four identically zero columns, the 6 x 6 core N. Express
   the even sector by a monomial-pivot reduction as CORE10 does (K42; the slice core above is its specialisation) and
   N in the same unknowns, symbolic in (h, g, s): sizes. Prove as identities (over Q, or on the stated pivots' chart):
   rank C <= 26 (M40's t19 identity; M56's gap), and that N on the invariant locus does not depend on the five free
   coordinates (K45; then E_T's dimension is read on the zero section). Cross-check N against a second engine: M16's
   full Jacobian at F_p-rational jets (M40's `t16_bruteforce.py`, the referee's `full_tangent.py` idea) and the
   dictionary to CORE10 (q = 2 nr2, r = -2 ni2; facts 388e24d8, 892a2711). Understanding, optional: why exactly the
   columns o3_0, o3_2, o3_3, o4_2 survive (the odd analogue of CORE10's five unknowns; compare M64's dictionary and
   M66's odd functionals with complex pivots, fact eed8cb38), and the h = 0 chart (the pivots 3072 h, 8640 h s vanish
   there; the container covers h0 = 0, where the invariant stage-9 set is non-empty only on a curve, M64, I23).
2. **E_T on a line, then on a plane, mod p (the gate).** First a line through a known E_T point
   (`prior/et_line.py`: the s-line (23, 26, t) mod 43 contains (23, 26, 11); keep h fixed so that the odd-core pivots
   stay monomials in the parameter) and a generic line, in a form that fits 3 GB and finds the known point: without
   this control no plane result counts. Then E_T ∩ {plane} as a zero-dimensional system mod a 31-bit prime (6 GB for
   one run): its vdim d (the number of E_T jets over a generic plane, i.e. the h-degree of E_T), the eliminant of g
   and its factor degrees, the F_p-rational points; repeat on a second plane and prime. Formulations to try, measured,
   roughly in this order: item 1's CORE10-type core (smaller than reduce_ff's); the kernel coordinates w eliminated
   where an entry of C' is a unit on a chart (row 18's o4_2 entry is affine in e3_3 = -q/2 - 2s at slices,
   `prior/core_small.txt`); a split on rank C' (charts); the determinantal form (on the chart where a 4 x 4 minor of
   C' is non-zero, two bordered 5 x 5 determinants); weighted F4 (K70); variable orders. A route without F4: Newton
   lifting of the square system at a known F_p-point of E_T in F_p[[h - h*]] and a Padé / linear-algebra fit of the
   relation P(h, g) = 0 (the degree of that component; evaluations only). Positive control for a plane: a plane
   through a known E_T point (h = 23 mod 43; h = 1 mod 53 contains (1, 3, 39), but 53 is bad for the 22nd pivot)
   must contain it. Then stage 10 at the d points (M40's pointwise test, `m40_ext10.py`, or M63's F1..F5): this
   decides (i) on that plane mod p, off the guards: the first stage-10 plane decided mod p (K63: no direct F4 form
   reached a plane; X38 decided h0 = 3 at stage 11 by certificates, ~100 core-h).
   **Gate:** (a) the line control in 3 GB; (b) one plane in 3-6 GB. If (a) fails in every formulation, stop items 2-4
   and write the measured walls. If (a) passes and (b) fails, write the wall (formulation, F4 degree, memory) and ask
   for ONE cluster run (`rules/LANE.md`): the best formulation on one plane, one 31-bit prime, with a plane through a
   known E_T point as the control; the answer gives d and the plane's E_T points.
3. **The curve (if the gate passes).** pi(E_T) mod p: components and degrees (the g-eliminant over several planes
   h = c, by interpolation in h, or by item 2's Newton lifting); real components through D_ell (M65's certified point
   lies on one). Then (i) along E_T mod p for all
   parameters: the E_T system with h symbolic (one-dimensional) plus the stage-10 rows (or F1..F5), expected [1] off
   the guards. Compare I28's reading (on E_T only three of the five stage-10 conditions are left; heuristic): check its
   counts on the model.
4. **Exactness (assessment, not a campaign).** Say what would make (i) along E_T exact over Q and what it costs:
   multi-modular reconstruction of E_T's univariate representation over Q(h) (sizes d x h-degree) and resultants of
   the stage-10 functionals along it; K65-type certificates on the curve; or, for Theorem 1 only, a certified
   one-parameter real enclosure of E_T(R) ∩ D_ell (completeness of the real branches and the ends at s -> 0 and at
   infinity are the hard part; U15, M65's walk). Measure one step if it is cheap; otherwise estimate.

Not in this lane: censuses of F_p^3 beyond small control runs (M41 already found no stage-10 jet at any F_p-point;
a census of E_T adds no evidence for (i)); stage-10 plane campaigns without E_T (K63); the stage-9 cover's geometry
(M68).

## What is known (pointers; read the files)

- **M40**: `swarm/M40/theorem.md` Sec. 0-5 (normal form, Pi, Lemma 1, Theorem 2, the support reduction in Sec. 5),
  `result.md` Sec. 3-7 (tools, censuses, sizes), `REVIEW.md` verdicts 2, 3, 7, 8 (K45 gap) and Open ends. Engine:
  `m40_engine.py` (`Model(p, 9).build(h, g, s, params=...)`: symbolic parameters as in `prior/odd_core.py`),
  `m40_red.py` (`reduce_even`, `reduce_ff`), `m40_point.py`, `m40_slice.py`, `m40_ext10.py`, `t16_bruteforce.py`,
  `t10_kerform.py` (the old kernel form: unreduced, at a slice, crashed at 2.1 GB; do not repeat it).
- **The prior-art check's tools** (`prior/`): `odd_structure.py`, `odd_core.py` (symbolic odd core), `odd_core_slice.py`
  (core at slices, K45 check, comparison with M), `census_et.py` and `census_report.py` (E_T and H census on a plane),
  `ext10_check.py` (M40's slice and stage-10 tests at a point, temporary files outside the repository), `et_plane.py`
  (E_T on a plane h = c), `et_line.py` (E_T on a line), `core_small.py` (small entries of N). They write msolve files
  to `$M70_TMP`; keep such files out of the repository.
- **E_T over R and the collinearity reading**: M65 `result.md` Sec. 4 (the 56 x 56 square system, the certified point,
  the walk; Sec. 4.4 = I28), `REVIEW.md` verdicts 4-7; M56 `result.md`, `REVIEW.md` verdicts 1-2 (det S, the rank C
  gap).
- **Stage 10 at invariant jets**: M63 (facts d23b8cb5, 584ee5f0, f306189d: five functionals, the free directions),
  `swarm/M63/e4_functions.py` (F1..F5 in M40's engine); M64 (facts 892a2711, cf78fbd6: dictionary, CORE10's monomial
  pivots).
- **CORE10** (fact 73a41666; K42, K59): the even sector's monomial-pivot core, the model for item 1.

## What is wanted

- Item 1 in `result.md` with its evidence (exact, with a second engine at points), and its graph-ready statement.
- Items 2-4 as far as they go, with every wall measured (formulation, prime, memory, F4 degree, time).
- In `result.md` a section **"What this says about Z"**: is pi(E_T) a computable curve, its degree and components
  (mod p), what (i) along it needs, and the case table of the container (K33: g s != 0, h = 0, the pivot guards,
  rank C' < 4, s -> 0, infinity), each item with its evidence word.
- Suggestions for the round's `IDEAS.md` and its ledger.

## What we learn

- **If it works:** the set where (i) can fail shrinks to an explicit curve pi(E_T) (mod p; its degree and
  components), (i) on one plane is decided mod p at stage 10 for the first time, and (i) for all parameters becomes
  one F4 run on a one-dimensional system, or a one-parameter problem for exact methods (K65) and for certified real
  numerics on D_ell.
- **If it fails:** the exact odd core (rank C <= 26, K45 closed, E_T as an explicit rank condition) as a lasting
  structural fact; the measured walls of E_T on a line and on a plane in each formulation (the odd sector is already
  known not to be the wall); and a cluster-ready formulation, or the reason none exists.

## Standards

- Evidence words of `rules/COMMON.md`. Samples never speak for all parameters (K20); "for all parameters" needs the
  parameters symbolic and every pivot recorded as a guard (K19, K58).
- A claim that would change a fact of the knowledge graph (rank C <= 26, K45, the odd core, any statement about (i)
  on a plane) needs a second, independently written engine at least at one point (K57): M16's full Jacobian, CORE10
  through the dictionary, or JetSys (`swarm/M65/s12_jetsys.py`).
- Controls: a plane decided via E_T must contain a planted or known E_T point when one is on it; a "no E_T point" on
  a line must be paired with a line through a known point (K64-type control).
- Keep "E_T" (stage 9, the container) and "F" (stage 10, the failure set) apart in every statement, and "explains" and
  "decides" apart. Give the container its case table and implication directions (K33).
- Tool pitfalls: `knowledge/INDEX.md` (lint every msolve input; `OMP_NUM_THREADS` under `ulimit -v`; `-S` does not
  saturate; kill only your own processes, by PID). Small primes can be bad for the odd core's pivots (53 is: one pivot
  vanishes): check the pivot list at every prime.

## Limits and stop criterion

- Cluster requests as the work needs them (the cluster is free; the user, 22 Nov), each well-formed: measure the
  local formulations of item 2 first (Gate), so that a request names a formulation that is known to start. Write only inside
  `swarm/M70/`; logs `.txt`, nothing over 2 MB.
- Stop when item 1 is done and items 2-4 are taken as far as they go, or when your context is nearly used. Then write
  `result.md` and sync with a final line.

## Required reading

- `PRIOR_ART.md` (this lane) and `prior/`.
- `swarm/M40/theorem.md`, `result.md`, `REVIEW.md`; `swarm/M65/result.md` Sec. 4 and `REVIEW.md` verdicts 4-7;
  `swarm/M56/REVIEW.md` verdicts 1-2; `swarm/M60/PRIOR_ART.md` (lead 1); `swarm/M68/PRIOR_ART.md` (Answer in brief).
- Facts (`swarm/sw facts show <id>`): ae63ff29, 0e3b3ff8, accd84a5, 45dd7b17, 13aaadad, c9108d5f, 388e24d8, f306189d,
  73f54d5f, fc3ae9bc, 6394de0d, 73a41666.
- `knowledge/INDEX.md` and the entries K7, K19, K20, K28, K42, K45, K54, K57, K58, K63, K64, K65, K70, K71 in full;
  `knowledge/attempts.md`, section (AX)(i).
- `rounds/R10/IDEAS.md`: I28, U2, U5, U14, U15, I23.
