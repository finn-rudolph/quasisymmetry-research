Last updated 2026-12-06 by the brief writer of M146 (Claude Opus 5.5)

# Dictionary for `invariant_curves_surfaces.md`

**Graph facts.** The statement is the part of the proof of (N) [2f15dd88] that deals with invariant varieties of
dimension 1 and 2, at fixed complex constants with w_0 h_F != 0:
- dim S = 2: the surface half of (T) at h_F != 0 [a282cf5c], i.e. No invariant surface at h_F != 0 (X84)
  [0e11e0c0] (with its inputs [1acb4528], [0d12eb98], [a5f03b8f], [b400eeac]), in the guarded rows form of
  [a282cf5c] (eight rows in C(S), D != 0 on C(S)) plus "t not constant".
- dim S = 1: (R5) for algebraic orbits (X75) [c398917b] restricted to fixed constants with h_F != 0, in the chart
  t c d != 0 (with the pole part of [58f63063] as its input): an orbit closure of dimension 1 has constant t.
Round 17's follow-up S2-1 (`rounds/R17/N_proof_map/proof_map.tex`, "Follow-ups", item 1) asks for one argument for
both. The statement is therefore already proved by the chain; the lane is asked for a new, single proof.

**Form chosen, against what the composition uses** (M142 `result.md`, REVIEW steps s5-s8, Link 6).
- The composition takes S = Zariski closure of a moving orbit in the 7-dimensional chart at the germ's own constants;
  the eight rows hold on it and D != 0 on C(S). If dim S = 1 it needs t constant ([c398917b]); if t is constant it
  uses [90f798f4]; if dim S >= 2 and t varies it uses (T). So the statement's three conditions (rows, D != 0, t not
  constant) are exactly the hypotheses available there; "t not constant" removes the [90f798f4] branch, which is not
  part of this problem. Without D != 0 the statement would also have to exclude curves or surfaces of stationary points
  with varying t, which the composition never needs.
- Constants: all complex, delta h_F != 0 (delta = w_0/(2i)). (N) needs only real h_F < 0, but after the dilation
  delta = 1 the physical h_F < 0 becomes a positive or non-real value (M142 Link 4), so the statement keeps all
  complex h_F != 0 and every delta != 0 (the lane may normalize delta = 1 itself).
- Chart and field: X88 `proof.md` Sec. 1 (section K = 1: Kb = 1/t, g = a, gb = (a + delta t)/t, Q = t c, Qb = d/t,
  r_j = Q^(j)/Q, s_j = Qb^(j)/Qb, eta = (r_2 - s_2)/2 = iJ/q), with D the level-<=4 field obtained by solving C3 for
  A = (r_2 + s_2)/2 and W11/i for D eta. The statement's "rows" are X88's eight outputs: R0 = 6 H03 = Xi_4 - h_FFF
  in the section, R1..R7 = W12/i, W21/i, H04, H13, H22, H31, H40, each normalized by K^(-m) at K = 1 (W rows without
  their i). These are (T)'s "eight fixed-profile rows".
- The file names in the statement refer to `swarm/M146/attach/rows/` (copied into the lane directory as `rows/`).

**Checks** (scripts and transcripts in `swarm/M146/brief/`, run through `swarm/sw run M146`).
- `export.py` writes the field, A and the rows from X88's `raw.py` (ACCEPTED engine) into the attached files.
- `check_own.py`: the attached field, A and all eight chart rows equal, coefficient by coefficient over Q with all 14
  constants symbolic, the X88 referee's independent engine `swarm/X88/review/own.py` (mirror section Kb = 1, own
  solution of C3 and W11; no X88 lane code). Transcript `check_own.txt`.
- `check_sing.py`: the Singular loader reads the files; the jet rows with r_j substituted in Singular equal the chart
  rows (symbolic). `laurent.py`'s self-check does the same in plain Python at random points. Transcript
  `check_sing.txt`.
- `facts.py`: R0 contains h_FFF only as -h_FFF; eta^2-coefficient of R0 is -16 c d t^2; D R0 != 0 (Xi_4 is not a first
  integral of the 7-dimensional field; the level-<=4 solutions are the orbits along which Xi_4 stays constant,
  [7f4c1a9f]); the field is free of h_FFF and the level-5 constants; R1..R7 are affine in the level-5 constants.
  Transcript `facts.txt`.
- Known solutions, `knownjet.py`: at four random rational stationary points of D (constant data, the Killing germs),
  after solving the field for h_FF and l_FF and R0 for h_FFF, the seven level-5 rows have rank 3 in the five level-5
  constants and the augmented rank is 3: consistent, as at a Killing germ (X73 reported ranks 3/4/4/5 for its
  recovery as a control). Transcript `knownjet.txt`.
- The project's engine `qslib` has no near-axis engine (as noted by X60's brief writer); the comparison engine is the
  X88 referee's. The trust base remains [c0286807] (level-5 source rows checked only at seven sample axes; S2-2).
