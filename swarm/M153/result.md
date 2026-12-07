# M153 result: scoping a formalization of the proof of (N)

Nothing was formalized; no proof assistant was available. Deliverables:
- `scoping.tex`: the document, 13 pages, compiles with pdflatex.
- `graph.py`: writes `graph.json` (63 nodes, 164 edges, with machine steps and library needs per node) and
  `graph.dot`; its printout is `graph.txt`.
- `modchain.py`: one measurement; transcript `modchain.txt`.

## Results

1. **Target graph after this round's choices** (heuristic as to completeness; read from the lanes' files by me and two
   read-only sub-agents; `graph.json`, scoping Sec. 1).
   - The closure of (N) has 44 proof nodes and 14 library nodes.
   - Choices:
     - (T) in rows form, so [d5aef20e] and [7f4c1a9f] are a conditional node, needed only if pruning (a) fails. No
       leaf evaluates Phi (sub-agent reading of every leaf).
     - Dominance by M148.
     - Four genuine rows from the PDE plus M145's (16).
     - X89 for threefolds.
   - Not needed for (N): Theorem 1 (iii), (C7), C8, the h_F = 0 parts, X88 (IV)/(V), the Hilbert polynomials, and the
     reverse inclusion and tangency of [beca9ab9]'s ideal (6).

2. **Size** (heuristic; scoping Sec. 2; `graph.txt`).
   - Basis: 1-3 Lean lines per word of proof text, plus library estimates.
   - Restated: about 70k-167k Lean lines, of which 22k-46k are library. That is 3-15 person-years at 200-500
     lines/week.
   - As written: 93k-233k lines, because [b400eeac] needs smooth proper models and foliations (L-SURF) and
     [0d12eb98] 5(b3) needs Fuchs theory and analytic continuation (L-FUCHS).

3. **Library map** (web survey of mathlib master e4b540f; names checked against the source or the index, not by
   compiling; scoping Sec. 2.2).
   - Present: Nullstellensatz, Noether normalization, resultant with its zero test and Bezout identity, Weierstrass
     preparation, Hensel, Chevalley's extension of valuations, unique extension of derivations (char 0), Zariski's
     main theorem, the analytic IFT, Picard-Lindelof with uniqueness.
   - Missing: Frenet/Bishop frames and tube coordinates; places of function fields and the expansion at a place;
     Newton polygons and Puiseux; dim = trdeg; harmonic implies analytic on R^3; analytic ODE solutions; reflective
     big-polynomial checking with known scaling.

4. **Modular guard measurement on M152's hardest closing** (exact; `modchain.txt`; internally checked).
   - The closing: alt. 2, branch W0 != 0, q != 0. The three eliminant inputs B_k have 192/322/480 terms (2/5/10 KB).
   - The resultants mod p take 0.1 s.
   - The formal Sylvester bounds are NOT attained: degree 445 and 554 against true degrees 413 and 516; W0-order 2
     and 3 against true orders 5 and 7. So "everything mod p" is not a sound certificate without the exact extreme
     coefficients.
   - Exact over Z: 4678- and 5945-bit coefficients, 43 s and 91 s (flint).
   - Sound routes, natively:
     - (A) store the eliminants (about 0.6 MB) and verify them at 1001 integer points, Sylvester determinants of order
       47 and 52, about 40 s; then gcd mod p;
     - (B) CRT with 115 + 142 primes (Hadamard bounds 7077 and 8794 bits), about 13 s.
   - The stored Bezout identity over Q would be about 0.6 GB (brief).
   - Recommendation: (A) for a kernel; and M152's format should store each eliminant's exact degree and order.

5. **Trust base** (scoping Sec. 3). Every machine step is classified I / Rev / Rel / M / H in `graph.json`. In the
   restated closure the counts are 5 / 26 / 18 / 4 / 1.
   - No decisive step rests on a modular computation alone; several rest on a single engine.
   - There are two certificate-format gaps:
     - steps with symbolic exponents: M137's 210 strata, the indicial tables, X73's weight regions, the weight
       intervals of [90f798f4];
     - the 2198-fibre census of [0e11e0c0], where nothing is stored.

6. **Analyticity-free, psi-free top layer** (my restatement, internally checked only; scoping Sec. 5 item 4).
   - The prime ideal comes from Noetherian stabilization over subarcs.
   - Global constancy comes from ODE uniqueness at the stationary point P* (a zero of D), with (C6) on overlapping
     arcs when Q = 0 on Gamma.
   - Ellipticity is definiteness of the derivative of the closed form B x u at p.
   - Then (N) needs B in C^k (k about 10), not analyticity. This removes L-ANA and the analytic ODE theory. C^2 to
     C^k is Weyl's lemma on R^3 (missing in mathlib).

7. **Order** (scoping Sec. 4).
   - Start now: M0, the pilots P1-P6; and M1, the first milestone: (N) from (C1)-(C6) as axioms, with Sec. 1's
     definitions, about 6-15k lines including the curve and vector-calculus library. In parallel, generic library
     work: places of function fields, curves, the certificate library.
   - Then: M2, chart algebra and X88 (I), (III); M3, the place lemma and curves; M4, X89 and M148.
   - M5, a separate track: the hierarchy from the PDE.
   - Surfaces wait for M146-a.

8. **Changes ranked by payoff** (scoping Sec. 5):
   1. One valuation argument for curves and surfaces. It removes L-SURF, L-FUCHS and the census.
   2. Certificates designed for kernels: stored eliminations, exact-guarded closings, parametric-exponent cells.
   3. One row system: the raw-to-canonical dictionary proved once, and true jets at D-regular places.
   4. An analyticity-free top layer.
   5. Valuations instead of compactifications in X88 (III) and M148 Prop. 1.
   6. trdeg as the dimension throughout.
   7. Smaller items.

9. **Where a counterexample could still live**, lowest-graded first (scoping Sec. 6):
   1. the translation of Sec. 1;
   2. steps checked only mod p or by a single engine: alt. 1, alt. 3's spinning residue, X75 `alt1_jets` inside
      5(a), Kovalevskaya, the census;
   3. symbolic-exponent verdicts that exist only in transcripts;
   4. 5(b3) and [b400eeac], if not restated;
   5. hand steps inside certificates;
   6. trusted Python/flint/Singular.

10. **Corrections for the graph and the lanes** (from the sub-agents, spot-checked by me in the cited files):
    - [0e11e0c0]'s note in `knowledge/graph/0e11e0c0.md` says that x = k +- i beta t is excluded by X73's one-slope
      theorem. In X84 `algebraic_centre.md`, the one-slope theorem covers f = +-1 (l. 7). The family r = +-i is
      excluded by the transverse determinant (l. 54-57).
    - M152 `lemma.md` Sec. 6 says that only 5(a) uses clause F. X78 `logarithmic_unbounded.md` l. 43 (5(b)) also uses
      the Taylor flow; C8 does too, per the sub-agent (not checked by me).
    - `swarm/X84/position_infinity.txt` (committed) is a timed-out run.
    - Every leaf except M152's and M148's computes on X73's raw rows. [8af2d63b] lives at Q = Qb = 0, outside the
      canonical chart. A raw-to-canonical dictionary is needed (node C3).

## Structure (heuristic)

The algebraic core (chart, place lemma, X89, M148, curves) is within reach of mathlib plus about 10k lines of generic
valuation and function-field library. The analytic content is concentrated in two places:
- the hierarchy from the PDE (tube calculus);
- two surface leaves (5(b3), [b400eeac]).
The first is generic library work. The second should be removed by the single-argument lane rather than formalized.
The binding constraint for the certificate layer is unknown: kernel scaling of reflective polynomial checking at
10^4-10^5 terms. That is pilot P1.

## What failed

- The cheap modular certificate for M152's last alt.-2 closing (guards from formal Sylvester bounds) fails. The
  bounds are not attained, because of common points at W0 = 0 and infinity. The failure is shown for this closing
  (exact). The guarded version with exact extreme coefficients works (routes A, B).
- No kernel costs could be measured (no toolchain).

## Unfinished

None running. Pilots P1-P6 are specified in scoping Sec. 3.4 for a follow-up with elan and mathlib, using 4-8 GB.

## Ideas not pursued

- Isabelle for the certificate layer if P1-P3 fail in Lean. It has verified executable Groebner bases, subresultants
  and factorization.
- Measure the size of stored syzygies for X89's symbolic echelon (P5): about 1 h on the workstation, without Lean.
- Try writing clause F's uses with clause R (a differential indeterminate v with dv = 1), as M152 Sec. 6 suggests.
