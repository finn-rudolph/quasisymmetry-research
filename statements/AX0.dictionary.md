Last updated 2026-11-28 18:37 by M116 (Claude Opus 5.5)

# AX0.md: dictionary for referees and brief writers

`statements/AX0.md` is, byte for byte, `~/Code/astra-AX0/STATEMENT.md`, which is the same file as
`swarm/M115/astra/STATEMENT.md` (sha256 f866c8bf...). M113 wrote it and finished at 00:29 on 28 Nov. It has not
changed since: the experiment started at 00:30 and read exactly this text. The writer's record is
`swarm/M113/NOTES.md` (with `MISSION.md`).

## The graph fact it states

- (AX0) [67940337] (partial), with parts (AX0)(i) [ea4faafd] and (AX0)(ii) [ec5ecdc5], in finite form: each part at
  some finite stage. The fact states stage 10. M34 states stage 9, where (AX0) fails: (i) at certified real jets
  [6aa2ca0d], and (ii) at 1554 exceptional h mod p [c0355e38].
- It is the input of Theorem A0 [881d8f5d], proved as an implication.

## Form

The form was checked against Theorem A0's proof, M34 `theorem.md` Sec. 3 (`swarm/M113/NOTES.md`, "Source and form"):
- **Stage.** Each part has its own stage L >= 4, which may depend on the part and on (h, s, g1), g1 included. Only
  real jets count. The reason: the Taylor polynomials of the analytic normalised field at the crossing lie in
  J_L(h, s, g1) for every L (M26 Lemma 28; analyticity from X53 REVIEW verdict 1).
- **Conclusions.** (ii) gives exactly the five numbers the proof uses, together with s = 0 from (i). Lemma F0
  (M34 Sec. 2) then applies.
- **Parameter scope.** All real (h, s, g1) with g1 != 0, because the local implication ("u is Killing") needs all of
  them. For "no QS field" alone, h != s would suffice in (i) (X53 REVIEW verdict 5, noted on [881d8f5d]). The
  statement does not use that restriction.

## Conventions (statement -> graph)

The engine is model J: X29's `inv_model.py` on X13/X12's assembly, driven as in `swarm/M34/ax0_par.py` and
`swarm/M48/j48.py`.

| Statement | Graph / engine |
|---|---|
| frame: (N1) grad chi(0) = e_z, (N2) d_x d_z chi(0) = 1, (N3) u(0) = e_z, (N4) W(0) = 0 | model J / M26 frame. This differs from `AX.md`, where B(0) = e_y |
| jets: pairs (chi, u) in P_L x V_{L-1}; the conditions of 4.2 | model J's stage-L system, row for row (test A); its invariant columns are a basis of P_L x V_{L-1} (test B) |
| stage L | engine stage L, the same number. The graph's "(AX0) at stage 10" is J_10 here |
| h = d_x d_y chi(0); s = S_{u,xy}(0) = (h + t)/2 | the second jet (0, h, 1, h, 2s - h) of [67940337] (tests C, C2) |
| g1 = d_x d_y G(0); W(x,0,0) = 2 g1 x + O(x^2) | g_1 = [x^1] gamma = the engine's dyG_series[1] = M48's g_1 (tests D, D2). In M40's model, kappa_6 = 30 g1 ([c4630cbc]; [67940337] notes) |
| (ii): varsigma'(0), u_y''(0), u_z''(0), u_y'''(0), u_z'''(0) | M34's five targets (alpha_y, alpha_z, [x]varsigma, d_x^3 u_y, d_x^3 u_z) = the engine's (ay, az, s1, uy3, uz3). Test D2, symbolic: varsigma'(0) = s + (ay + u_y''(0))/2, u_y''(0) = s1 - ay, u_z''(0) = -az - 2hs, u_y'''(0) = 6 uy3, u_z'''(0) = 6 uz3. The map is invertible on s = 0 |
| the experiment's g, d_n, v_n, a_n, c_n (its PROOF.md) | g = g1; d_n = [x^n] u_z, v_n = [x^n] u_y, a_n = [x^n y] chi, c_n = [x^(n-1) y] u_x. On h = 0, d2 = -z, where z = k3v3 is the coordinate of X47 and M55 (`swarm/M115/REVIEW.md`, "Dictionary") |

## How it was checked against the code

All checks are exact over Q unless marked otherwise.

- `swarm/M113/stmt.py` implements the statement's definitions from the text alone; it imports no engine code.
- `swarm/M113/compare.py` compares `stmt.py` with model J. Output: `swarm/M113/runs/compare.txt`, 114 checks OK, no
  failure.
  - A: at L = 2-10, on random invariant rational jets that are neither solutions nor in normal form, each engine row
    equals the statement's coefficient, and every other coefficient is zero. This comparison at non-solutions does
    the work of a negative control.
  - B: the jet spaces agree for L <= 10.
  - C, C2: the normal form; W(0) = 4(h - r), so (N4) is equivalent to r = h.
  - D, D2: g1, W along the line, and the targets (the map above), symbolic in the kernel coordinates.
  - E: positive control at s = 0: exact jets in J_L(h, 0, g1) for L = 6, 8 and 10 have their targets equal to 0.
- `swarm/M113/m94jet.py` is a numerical positive control with s != 0, in 600-bit balls (`runs/m94jet.txt`; the jet is
  `runs/m94jet_52560m.txt`).
  - M94's certified real stage-9 jet comes from a third model (M40/M56, through qslib's JetSys(9)). Under the
    statement's definitions it lies in J_9(h, s, g1), with residuals <= 6e-173 and g1 = 0.2073.
  - So the definitions reproduce the stage-9 failure [6aa2ca0d].
- M115 reused `stmt.py`: `swarm/M115/review/eq23.py` builds the generic jet from it, and `review/m94eval.py`
  evaluates at M94's jet.
- **Not checked:** the claim itself, which is the experiment's job.

Used by: `~/Code/astra-AX0/` (copies in `swarm/M115/astra/`); review `swarm/M115/REVIEW.md`.
