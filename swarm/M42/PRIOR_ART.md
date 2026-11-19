Last updated 2026-11-18 21:45 by the prior-art checker of M42 (Claude Opus 5.5)

# M42 prior-art check: generic validity (A) and the tangent cone along the symmetric family (B)

Checks: scratch scripts on `swarm/M31/qexp.py`, `slices.py`; msolve mod 65521 and 32003, one dimension also with
Singular; cores 16-19, each run under 5 min. Nothing written in the repository except this file.

## Closest earlier attempts

- **M31** (`theorem.md` Sec. 6, `NOTES.md` 09:02-09:26): route (A) itself. Both cheap properness tests failed
  (weighted top forms degenerate for all weights in {1..4}^5; mixed volume of the stage-9 square system 628 > 536,
  `hc_mv9.jl`); "toric / tropical analysis needed (not done)". Referee: logic right (`referee_round3.md` l. 1862). No
  facial system or defect was ever computed. Opus's panel answer lists such properness tests under "would not try".
- **(B)**: M27 Lemma F is this linearisation for j >= 2 (levels 1, 3; Remark 1: j = 0, 1 need level 5). M35 proposed
  exactly (B) ("Optional B", `NOTES.md` item 4: "a tangent-cone statement only ... not (AX_p)") and did not do it. M31's
  reduced linear ideal of (ii-a) at 79 slices already implies generic full rank. M32's det M is another linearisation
  (odd directions at all invariant stage-9 jets, far points included: lane M40). K1: rank + IFT rigidity near symmetry.

**What is new**: (A) the toric step M31 did not do; (B) J and Sigma with symbolic parameters. Nothing else.

## Checks run here

1. p0 = (1, -2, 3/2): stage 9 = 5 polynomials in (s1, s2, nr2, nr3, ni2), zero-dimensional of degree 536 at both
   primes; stage 10 `[1]`. p0 is a full-degree point (CLAIM mod p).
2. Facial systems at p0 and (3, 5, 7), both primes. in_A(f_i) = nr2^(d-1) l_i(ni2, nr2, s1), the five linear forms of
   rank 3: **no torus root at A** (none on the face A and B either). **in_B has a curve of torus roots** (dimension 1
   after nr2 = 1, degree 15 at both slices; Singular: dimension 1). No B-form lies in the torus saturation of the
   other four, so no row operation with monomial multipliers cancels one. The lost roots are an excess intersection
   along a curve at infinity, not a sum of isolated facial roots.
3. J along L (s0 an unknown, random rational a) at nine (h0, g0), including 16h0 + g0 = 0 and 8h0 + g0 = 0: full
   column rank 19 on all non-symmetric coordinates that occur, and **already at stage 9 (16 of 16)**. At h0 = 0 one
   top-level tail (s6, ni7) = (-7, 1) (Lemma F's mode); with "full column rank" as the definition, Sigma would contain
   the whole plane h0 = 0.

## Logic

(A) is sound in this form. Take X9 = the stage-9 core with symbolic parameters (pivots non-zero at p0), X10 inside it,
and K = Q(h0, g0, s0). The proof needs:
- (a) a set S of 536 simple stage-9 points at p0, none satisfying stage 10, exact in that system;
- (b) **an upper bound: the generic fibre over K-bar is finite, of length <= 536.**

The implicit function theorem and (b) together put a point of S on every dominant component, so none of them lies in
X10. Hence E is in a proper closed set over Q (and its real points in a proper real-algebraic set). Slices and lines
only give D >= 536, which is free.

Usability: Theorem A uses (AX) only at the crossing data, so a non-explicit E is usable. But Theorem 1 off E needs
(i) and (ii-a) both generic; (i) alone gives only s0 = 0. The theorem is no nonexistence result unless E is made
explicit. Properness near p0 is reusable (box certificates).

(B) is correct but only local: neighbourhoods of points of L \ Sigma, not uniform in a. It says nothing on the far
536 / 338 sheets that carry (AX), nor on any open set of (h0, g0, s0). It holds already at stage 9, so it cannot
explain why stage 10 is needed.

## Expected failure mode

(A) stops at the B-face excess. A Bernstein count needs an excess-intersection or refined tropical analysis with
three symbolic parameters, and the symbolic supports may exceed the slice supports (628 was measured at slices). The
likely end is no upper bound, i.e. nothing proved. (B) succeeds in hours, with a risk of being overstated as "(AX)
off Sigma".

## Cheapest decisive first test

Fable's facial-system test is done (check 2). The next hour: look for a torus-equivalent reformulation (blow-up
along the B-curve, or adjoining its equations) with MV = 536 on the symbolic supports and no facial root at p0. If
one exists, Bernstein's theorem gives (b) and openness gives properness near p0. If none appears quickly, (A) is a
research problem in excess intersection.

## Recommendation

**Launch with the changes below**, time-boxed:
- (A) for part (i) only; stop if MV is not brought to 536 within about 3 h.
- (B) as a side item of at most 2 h.
- (ii-a) only after (i) is done.

## Corrections to the brief

1. Degree lemma = upper bound over K-bar (finite generic fibre of length <= 536 in C^5, symbolic core). Drop "or the
   weaker degree >= 536": it proves nothing.
2. A carries no facial roots and B a curve of them. Replace "do they account for 92" by: a reformulation with
   MV = 536, or the B-curve's excess contribution over K. Slice counts are evidence only.
3. The exact slice must be in the system of the cover: an exact RUR at p0 (536 simple points, stage 10 non-zero at
   each, gcd test), checked once off `qslib` (K40). X29's certificate is in the (chi, u) jet model.
4. (ii-a) is not "the same with 338". It has no exact slice yet and has the 5-dimensional symmetric component, and
   sheets that fall into L at the slice are lost (L lies in X10). Make it a second phase.
5. "Theorem 1 off a proper set" needs (i) and (ii-a); the (ii-b) line 16 h0 + g0 = 0 goes into E.
6. (B): J has columns s0, s1..s6, nr2..nr7, ni2..ni7 over Q[h0, g0, a2..a7], and its rank is full already at stage 9.
   - Drop "why nominal stages 9-10 decide first" and the level-5 motivation.
   - Define Sigma modulo top-level tails.
   - State that the result is local.
   - Sigma is a weak target list for M41, because E_10 comes from the far sheets.

Scratch scripts (not kept): `/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/prior_M42/`
(`slice_p0.py`, `fB.py`, `redB2.py`, `lin_L.py`).
