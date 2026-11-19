Last updated 2026-11-19 07:25 by M46 (Claude Fable 5.2)

# M46 result: (b10) for (AX)(i): cleared over p0 except the orbit O*; Gate B passed; (b10) not proved

Brief: `MISSION.md`. Statements and proofs: `theorem.md`. Log: `NOTES.md`. Evidence words as in `rules/COMMON.md`.
Nothing refereed.

## Outcome

(b10) is NOT proved, so generic validity of (AX)(i) over Q is still open. It now rests on ONE inequality at ONE point:
condition (O) at the orbit O* (below). Everything else at infinity over p0 = (1, -2, 3/2) is cleared with exact
computations: the four boundary curves and two isolated orbits persist for all p (explicit families), the first
stage-10 residual clears the generic point of every curve including C1, and the four other special points (z5,
z_axis, z6, C1 n C5) are cleared by a semicontinuity lemma (Lemma E) that makes uniformity in p automatic. Gate A done;
Gate B passed at the first weighted level (the known escape on h0 = s0 is reproduced exactly); step 3 of the brief
ended at O* as the prior-art check predicted, but with a precise remaining statement and no weighted regimes.

## Results

| # | Statement | Evidence | File |
|---|---|---|---|
| 1 | Lemma R: at a boundary zero on a persistent boundary family of dimension d (0 or 1), rank [L1 / J0] = 5 - d excludes points of X' nearby (contains M43 Lemma 3 and the rank-4 variant). | proved (short; not refereed) | theorem.md Sec. 1 |
| 2 | Lemma E: with c(p) the ideal of a flat family of reduced boundary curve germs at a persistent point and L(p) = length(c(p)/I(p)): L(p0) finite and L(p) >= L(p0) on a dense set implies no point of X' near. L(p0) = 0 needs nothing else; L(p0) = 1 needs only a rank bound for all p. | proved (not refereed) | theorem.md Sec. 2 |
| 3 | Persistence for ALL p: C2 (rational cuspidal cubic, cusp z5, O* at t = 1, independent of s0), C6, C4, C3, C5, C1 are common zeros of all 19 symbolic B-tops; explicit formulas. C4 = C3 exactly on g0 - 2h0 + 2s0 = 0; C4 leaves on g0 = 2h0. | exact, two engines (flint from the core file; Singular from the summary file) | families.py, persist.py, persist_sing.py; theorem.md Prop 1 |
| 4 | Over p0 the boundary zeros of the 19 B-tops are exactly C1, C2, C5, C6, C3, C4. | exact (Singular minAssGTZ over Q, on 19 and on 5 rows) | decomp.py, runs/decomp/ |
| 5 | Rank survey over p0, 19 rows: rank A = 4 on all four curves except at z_axis, O*, z5, C1 n C5, z6; rank 5 at C3, C4. Stage 10 clears the generic point of C1 (with 5 rows rank 3 along all of C1). | exact, two engines (flint: gcd of all 58140 minors; Singular) | survey.py, survey_sing.py, runs/survey_sing_p0.txt |
| 6 | Generic ranks over Q(h0,g0,s0) at the persistent points: z_axis 3, z6 3, C1 n C5 2, O* 2, z5 3, C3 5, C4 5; explicit non-zero minors (z5: (h0 - s0)(2h0 + s0)(16h0 + g0) ...). | exact, two engines | symrank.py, symrank_sing.py |
| 7 | Theorem 1: every boundary zero over p0 except O* has a neighbourhood without points of X'. (z5: L = 0; z_axis, z6, C1 n C5: L = 1 with the rank bounds of row 6; the rest by Lemma R.) (b10) <=> (p0, O*) is not in the closure. | proved from rows 1-6 (local lengths: exact rank + ranks mod 2^31-1 as upper bounds + Macaulay's bound; z5 also Singular std) | theorem.md Sec. 5; dualmult.py, locmult.py, reduce3.py |
| 8 | O*: three smooth branches (C5, C6, C2) on a smooth surface; at p0 the Hilbert function of O/I is 1,3,5,7,7,6,6,3,3,... so L = 17 (2 boundary + 15); normal jets along C5: T_k = 6,13,19,24,27 (k = 2..6). Same numbers at 46 other parameter points (H; 40 of them random, `ostar_census.py`) and 2 (T_k). | CLAIM (mod 2^31-1; values at sample points) | reduce3.py, tk.py, runs/tk_*.txt, runs/ostar_census.txt |
| 9 | Condition (O): L(O*(p)) >= 17 for generic p. (O) implies (b10) (Lemma E), hence generic validity of (AX)(i) given (a), (c). | implication proved; (O) itself CLAIM (sample points) | theorem.md Sec. 6, 8 |
| 10a | Positive control of Lemma E: stage-9 rows at z5: L = 0 at p0 and at (1,-2,101/100), L = 2 at (1,-2,1) (= C3 and the escaping solution merging); all 19 rows at (1,-2,1): L = 1. | CLAIM (mod 2^31-1) | reduce3.py; theorem.md Sec. 7 |
| 10 | Gate B: on (1,-2,1+d) the stage-9 core has a solution with sigma = (11/24) d^2 + O(d^3), S = z5 + d (1,-6,-11/9,-11/6) + O(d^2) (a simple zero of the leading system; IFT). With all 19 rows no escaping branch at this level. On the whole plane h0 = s0: sigma = (9g0 - 4h0)/(24 g0 h0^4) (s0 - h0)^2 + ... (the branch solves the leading system identically in (h0, g0); simple zero at 11 points, hence generically). | exact (leading system: flint expansion, Singular solve at 11 points, sympy identity for all (h0, g0)); one engine per step | gateB.py, gateB_sym.py; theorem.md Sec. 7 |
| 11 | Structure: all 19 B-tops are jointly homogeneous in the eight variables; the full polynomials have no scaling symmetry (three genuine parameters); no coefficient polynomial vanishes at p0. | exact | basic.py, gradings.py |

Corrections to earlier statements: M43's "four boundary branches through O*" are three (C5, C6, C2); the fourth tangent
direction belongs to the embedded structure. z5 is the cusp of C2 (not just a point "on the sextic"). The "C4 anomaly
at (1,-2,2)" is the collision C4 = C3 on the plane g0 - 2h0 + 2s0 = 0.

## What failed and why (candidate DEAD entries)

- Simple multiplicity criterion (local length of a generic slice = multiplicity of the reduced curve) fails at
  z_axis (2 vs 1), O* (8 vs 3), z6, C1 n C5: the fibre scheme of the 19 polynomials has embedded points there for
  every p. Replaced by Lemma E (compare the embedded length with its generic value).
- A proof of (O): needs a LOWER bound of a local length at generic p = an upper bound of a generic rank = polynomial
  identities in three genuine parameters. Tried / estimated: Singular over Q(h0,g0,s0) (local std of the 19 rows at
  O*(p) truncated at degree 2: no answer in 240 s); bordered minors in flint (fine for ranks <= 5, hopeless for the
  82 x 82 needed); normal jets along C5 reduce (O) to T_6(p) >= 27 (a 1330 x 126 matrix over Q(p)[u]); first-order
  normal jets give only 12 of the 17. Sampling gives upper bounds for the generic value only.
- Unsliced Singular std (ds) of the 19 rows at a boundary point: > 10 min over Q, > 5 min mod 32003. Dual spaces by
  Macaulay matrices mod a prime (3-5 variables) take seconds and give rigorous upper bounds for lengths over Q.
- Singular pitfalls met: `(1)/2` is integer division; `t^2/2` is read as t^(2/2); clearing content separately for two
  layers of one row changes the rank of [L1 / J0] (caught by the two-engine comparison).

## Open ends

1. Condition (O) (theorem.md Sec. 6). Routes: (i) 17 dual functionals (or the 27 torsion functionals of the
   normal-jet module along C5, `tk.py`) with coefficients rational in p, by modular interpolation, then verified by
   substitution; the denominators are powers of the pivot minor (16h0 + g0)(96h0 - 11g0) s0^2 h0^3 g0^7; (ii) symbolic
   first-round residuals (syzygies of the B-tops over Q[p]) to shrink L before applying Lemma E; (iii) a weighted
   blow-up at O* followed by Lemmas R / E at the points of the exceptional divisor (M43's hidden syzygy would enter
   as one symbolic identity). No cluster request: I have no formulation with a predictable cost.
2. If (O) fails at p0 (it does not at the sample points), Lemma E says nothing; the truth of (b10) would then need the
   actual branches at O*.
3. The exceptional set is not explicit. Parameters where the local structure used here changes: the zero sets of the
   minors in theorem.md Prop 4 (they include the drop planes h0 = s0, 2h0 + s0 = 0, g0 = 2h0, and 16h0 + g0 = 0).
4. (c) rests on one engine (CORE10); completeness over p0 (row 4) on Singular alone.
5. Gate B: the escape formula is exact for generic (h0, g0) on the plane; where it degenerates (9 g0 = 4 h0, and where
   the zero stops being simple) is not analysed. The other drop planes (2h0 + s0 = 0 also shows at z5; g0 = 2h0 at C4;
   4h0 + 5g0 = 0 nowhere so far) are not analysed.

No cluster requests pending.

## Draft KNOWLEDGE entries (for the referee)

- Uniformity in parameters at infinity by semicontinuity. To exclude escape to a boundary point for all p near a
  slice p0, compare one local length at p0 (the embedded length L = length(c/I), c = ideal of the persistent reduced
  boundary curve) with its generic value: L(p0) = 0, or L(p0) = 1 plus a rank bound valid for all p, settles the
  point; no regime analysis is needed. The cost is a lower bound at generic p, which sampling cannot give. Scope:
  (AX)(i), four of five special points over p0; O* (L = 17) open. Evidence: proved lemma (unrefereed) + exact ranks.
- The h0 = s0 escape of the stage-9 core is exact: sigma = (11/24)(s0 - h0)^2 at (h0, g0) = (1, -2), to the cusp z5 of
  the boundary cubic C2, where the isolated boundary orbit C3 (z5 with h0 -> s0) merges. Upgrades K47 from numerical.
- Tool notes: dual spaces (Macaulay matrices mod a prime) instead of local standard bases; Singular number-literal
  and row-scaling pitfalls (above).

## STATUS suggestion (row (AX)(i), "Missing")

Replace the (b9) sentence by: `(b10) (sufficient with (a), (c)): over p0 the closure of the stage-10 family has no
point at infinity except possibly the orbit O* (M46 Theorem 1: exact survey, persistence of all six boundary
components for all p, Lemmas R and E; unrefereed); at O* it follows from condition (O): the embedded length 17 is
the generic value (CLAIM at sample points; swarm/M46/theorem.md Sec. 6)`.
