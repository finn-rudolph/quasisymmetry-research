# Review of M137: the two inputs of algebraic (R5) at level five, recomputed by faces

Referee, 3 Dec. Read: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`, `a_proof.md`, `b_proof.md`,
`c_proof.md`, every script behind them (`engine.py`, `cells.py`, `bspec.py`, `b_cert.py`, `b_zero.py`, `slice2d.py`,
`a_fam.py`, `c_fam.py`, `a_coroll.py`, `run_all.sh`) and every transcript. Context: `swarm/X73/curvature_ends.md`,
`swarm/X73/small_curvature.md`, `swarm/X75/alt1_zero.md`, `swarm/X75/result.md`, `swarm/X75/REVIEW.md`; graph facts
[58f63063], [4033d044], [90f798f4]. Scripts and logs of this review are in `review/`. Nothing was committed and the
graph is unchanged. The lane ended by itself after 50 min of its 4 h.

**Summary.** Everything the lane states holds as stated. No error was found.

- (A), (B) and (C) reproduce exactly: all 40 transcripts, identical apart from timings.
- I wrote my own engine in X73's section K = 1 (gauge weights applied, rows loaded by my own loader). It agrees with
  every face M137 uses, in order and polynomial, at a representative point of **every** stratum of every family
  (506 strata: 234 of (B), 210 of (A), 62 of (C)), plus 161 hand-picked points.
- Every stratum was decided again in Singular with all six rows at once. The verdicts match the lane's, branch for
  branch.
- The cells partition every exponent triangle (own area, overlap and dominance check).

**Grades.** (A), (B) and (C) are ACCEPTED, and so are the optional h_FF / h_FFF / real elliptic parts, re-derived
from my own faces. So [58f63063] can be upgraded to ACCEPTED as a whole, and **X75's algebraic (R5) has no missing
input left: ACCEPTED** (see Important).

## Verdicts

Evidence terms used below:

- **Own engine** (`review/indep_faces.py`, `review/indep_C.py`) is written from my own derivation of the frame and
  jets, in X73's section K = 1 with gauge λ = k^{−1/2}:
  - K0 = 1, Kb0 = k, g0 = x + 1/k, gb0 = kx − 1;
  - Q0 = (2x − ℓ + 1/k + z)/(4k), Qb0 = k(2x − ℓ − 1/k − z)/4;
  - Q_{j+1} = (D + A)Q_j, Qb_{j+1} = (D − A)Qb_j, A = ℓ + 1/k − z;
  - each row is multiplied by k^{w/2}, with gauge weights C3 0, W11 0, W12 1, W21 −1, H03 3, H04 4; the weights
    are asserted from the row data;
  - P and N are formed after this normalization.

  M137 works in the symmetric Frenet section K = Kb = √k, so the two engines share no jets, no section and no
  code. They share only the row files `swarm/X64/lane/polys/C3.txt` and `swarm/X73/brief/res_L45.json`. Those were
  confirmed from the definitions on by X73's referee, and again by X75's referee (own moving frame, relative order
  10). My loader is my own; M137 uses the X75 referee's `bishop_series.load_rows`.
- **Re-decision** (`review/redecide_*.py`) takes M137's parametric groups (checked against the own engine as
  above) and M137's stratum geometry (`cells.refine`, `b_cert.stratum_params`, `slice2d.Family.param`). The algebra
  is my own:
  - Singular eliminations onto the free exponents, from all six rows at once with the guard;
  - rational roots of the eliminant, with recursion.

  The lane uses sympy lex bases on row subsets.
- **Rerun** means `review/rerun_all.sh`: every command of `run_all.sh` on a copy of the lane's scripts
  (`review/rerun/`, `engine.py` ROOT patched for the depth). 125 s on cores 0-3, all exit 0. "Identical" means
  identical apart from timing lines.

All runs were `SW_MEM_GB=3 swarm/sw run M137 swarm/M137/review/<script>` on cores 0-3, one at a time, each under
3 GB.

### 1. (A) The pole part of X73's table [58f63063]

**Statement** (`a_proof.md`, `result.md`). Take a level-five solution, w_0 ≠ 0, with an algebraic orbit and
nonconstant k, normalized to β = 1. At every place over k = ∞ one of X73's alternatives holds:

1. x, ℓ bounded with x² → h_F. For h_F ≠ 0, R = lim ℓ/x is 1 or 2 with bounded torsion, or the torsion has exact
   order √k with R = 2, or R = 4/3 with Y = 4. For h_F = 0, x, ℓ → 0.
2. x and τ bounded, ℓ²/k → −1 (d = 1/2: L² = −1; q = 0 or q < −1/2).
3. m = 1/2, ℓ/x → −2, Dx/x² → −1, with the three rows of (T, S, ω_F):
   - (−9, 0, 40/9) and (583/5, 0, −200/583), with q ≤ 0 or z ≡ 0;
   - (−57904/3711, S ≠ 0, −145/8) at q = 1/2;
   - in all three, 2ℓ_FG + ω_Fω_G = 0 and m_FGG = −ℓ_GGω_F.

**Sharpening.** X73 allows S = 0 for every q < 1/2. The faces exclude 0 < q < 1/2: on the edge m = 1/2,
0 < q < 1/2, W11 + P + N are inconsistent.

**Grade.** ACCEPTED.

**Evidence.**
- Rerun identical: `a_U`, `a_U1`, `a_U10`, `a_U2b/u(0)`, `a_B`, `a_B0`, `a_B2b/u(0)`.
- Own engine, every stratum (`review/sweep_AC.py` → `review/sweep_AC.txt`, 294 s together with (C)): the faces
  agree in all 210 strata:

  | family | U | U1 | U10 | B | B0 | U2b, U2u | U2b0, U2u0 | B2b, B2u | B2b0, B2u0 |
  |---|---|---|---|---|---|---|---|---|---|
  | strata | 6 | 71 | 9 | 75 | 13 | 11 each | 3 each | 3 each | 1 each |

  Each stratum is represented by one point with small denominators, checked to have the stratum's tuple of top
  groups. The face there is the stratum's face evaluated at that point.
- Own engine, 81 chosen points (`review/indep_run.py A` → `review/indep_run_A.txt`, 65 s): ALL FACES AGREE. My
  own Singular verdicts reproduce every survivor:
  - alt 3: (9ω_F − 40)(583ω_F + 200) = 0 with ω_F = −40X²; at q = 1/2, ω_F = −145/8 and 57904X² + 3711 = 0;
  - alt 1: (L − 2X)²(L − X) at q ≤ 0; at q = 1/2, (L − 2X)(3L − 4X) and (L − 2X)(Z² − 4);
  - alt 2: L² = −1;
  - the cancelling components Z = ±(2m + 1)X/m (U1, q = m) and L² = Z² (B, q = d);
  - every exclusion, including the new one at q = 1/4.
- Re-decision (`review/redecide_A.py`, 28 s; `review/redecide_zero.py`, 6 s): survivors and exclusions agree
  with the lane family by family:

  | family | excluded | survives |
  |---|---|---|
  | U | 6 | 1 |
  | U1 | 63 | 8 |
  | U10 | 8 | 1 |
  | U2b, U2u, U2b0, U2u0 | 11, 11, 3, 3 | 0 |
  | B | 47 | 28 |
  | B0 | 6 | 7 |
  | B2b, B2u, B2b0, B2u0 | 3, 3, 1, 1 | 0 |

- Partitions (`review/partition_check.py` → `review/partition_check.txt`): for U, U1, U2b, U2u, B, B2b and B2u,
  the cell areas add up to the triangle, pairwise overlaps have area 0, and every open cell has a single strict top
  in every row.
- Coverage read line by line:
  - U: x of order m > 0, ℓ of any order d, corrections kept, z through the slope equation; the nominal z
    coefficient X(X + mL) on d = m is the U1 split.
  - U1, U2: a small Frenet quadrupole Qb^F (or Q^F) = s gives z = 2x − ℓ − 1/k − 4s (or 4s − 2x + ℓ − 1/k).
    My engine imposes it this way and then computes in K = 1.
  - B and B2: x bounded with no correction (Dx fixed by the slope equation). For d ≤ 0, h_F = a_0² when q < 1
    and h_F = a_0² − Z at q = 1; for d > 0 (ℓEx need not tend to 0), h_F stays free.
  - The domains q < 1 + 2m (U1) and q < 1 + d (B, d > 0) follow from the slope constraint.
- Every entry left is contained in an X73 entry that X75 excludes (ACCEPTED: X75 REVIEW verdicts 3, 4, 5, 6).

**Missing.** Nothing.

### 2. (B) X75's h_F = 0 classification

**Statement** (`b_proof.md`). At an alternative-1 pole with h_F = 0 (normalized β = 1): r > 0 is the decay order
of (x, ℓ), X = lim k^r x, L = lim k^r ℓ (one may vanish, not both), V = X(X − rL), and q is the order of
z = k(Dx + x²) when z ≢ 0. Then:

- h_FF = h_FFF = h_FFFF = 0;
- the place is one of: the corner r = 1/4, q = 1/2; r = 1/2 with X = L/2 ≠ 0, V = 0, ω_F = 4 and q < 0 or z ≡ 0;
  or r = 1, q = −1, Z = V ≠ 0;
- at r = 1/2 and r = 1, ℓ_FF, m_FFF and m_FFG are as stated.

This is parametric in (r, q), with the strata X = 0, L = 0, V = 0 and z ≡ 0. It sharpens X75: at r = 1, V = 0
and z ≡ 0 are excluded, and at r = 1/2, V ≠ 0 is excluded.

**Grade.** ACCEPTED.

**Evidence.**
- Rerun identical (`b_cert`, `b_zero`).
- Own engine, every stratum (`review/sweep_B.py` → `review/sweep_B.txt`, 190 s), 234 strata, all agree:
  - 20 stage-1 strata of the (r, q) triangle (corner included) and 24 stage-2 strata;
  - 101 stage-1 and 89 stage-2 intervals and cut points of z ≡ 0.

  At every stage-2 point the stage-1 tops of C3, W11, P, H03 and H04 are checked to be the constant forms
  −h_FF, 4(ℓ_FF + o² − 6o + 12), … **corrections included**. This is what makes the stage-2 substitution exact.
- Own engine, 34 chosen points (`review/indep_run.py B` → `review/indep_run_B.txt`, 26 s): ALL FACES AGREE. Own
  Singular verdicts:
  - r = 1/2 interior: survives with ω_F = 4;
  - r = 1, q = −1: survives, and its degree-9 eliminant in ω_F equals the lane's;
  - z ≡ 0 at r = 1/2: ω_F = 4 and ω_G = 0;
  - everything else excluded.
- Re-decision of every stratum, all six rows at once:
  - `review/redecide_B.py` → `review/redecide_B.txt`, 6 s: stage 1 passes exactly the lane's strata to stage 2
    (the cell r > 1/3, the edge r = 1/3, the two line edges r > 1/4 and the vertex (1/3, 1/3)) and excludes every
    other non-corner stratum. In stage 2 the survivors are the cell 1/3 < r < 1 with
    X = rL, at r = 1/2 only, and the line vertex (1, −1).
  - `review/redecide_Bzero.py` → `review/redecide_Bzero.txt`, 15 s: z ≡ 0 leaves only r = 1/2, X = rL.
- Partitions of both stages: `review/partition_check.txt`, OK.
- Slope constraint read: z/k^{1−2r} → V gives q ≤ 1 − 2r, Z = V on the line, and V = 0 (branches X = 0 or X = rL,
  guard L) in the interior and for z ≡ 0. So L = 0 occurs only on the line, where it is covered (guards X,
  X − rL).
- X75 REVIEW verdict 6(d) asked for "an own parametric-in-r recomputation … at least on the boundary strata X = 0,
  L = 0 and V = 0". M137 is that recomputation, and this review checks it in a third engine.

**Missing.** Nothing. The corner, r = 1/2 and r = 1 are then excluded by X75 verdicts 6(a)-(c) (ACCEPTED).

### 3. (C) X73's zeros of k

**Statement** (`c_proof.md`). At every zero of k (nonconstant, algebraic orbit, levels ≤ 5, w_0 ≠ 0, β = 1, ρ = 1/k):

- A = lim x/ρ and B = lim ℓ/ρ are finite, with (A² − 1)((B − A)² − 1) = 0;
- the ρ^{−1}-scaled Frenet quadrupoles tend to (A + 1)(A + 1 − B)/4 and −(A − 1)(A − 1 − B)/4;
- every C1 face is divisible by H = (A² − 1)((B − A)² − 1); after division by H, the lex basis of C3, W11 and H03
  is X73's (8A⁵ − 25A³ + 17A + 108B, (A² − 1)³).

**Grade.** ACCEPTED.

**Evidence.**
- Rerun identical: 20 families and the 4 ω_G = 0 stage runs.
- Own engine:
  - every stratum (`review/sweep_AC.py`), 62 strata, all agree: CU 6, CU1 7, CU10 1, CB 16, CB0 2, CU2b/u 5 each,
    CU2b0/u0 1 each, the ω_G = 0 stage 3 + 1 each, CB3b/u 1 each, CB4b/u 3 each, CB4b0/u0 1 each;
  - 46 chosen points (`review/indep_C.py` → `review/indep_C.txt`, 91 s): ALL FACES AGREE.
- C1: every face is divisible by H, and the ideal with the guard H ≠ 0 is the unit ideal. My basis of (faces/H) of
  C3, W11 and H03 is [A² − 12AB + 16B² − 1, B³] (degree ordering). It is the same ideal as the lane's and X73's lex
  basis: the sympy lex bases are equal.
- Re-decision with partition check (`review/redecide_C.py`, 29 s; `review/redecide_zero.py`): the verdicts agree
  with every lane transcript:
  - CU 6/1, CU1 6/1, CU10 1/0 (excluded/survives);
  - CU2b/u 2/3: every survivor lies at t < −m, where every face is a multiple of ω_G(2m − 1), so ω_G = 0; the
    vanishing components CU2b0/u0 0/1, likewise;
  - the ω_G = 0 stage 3/0, and 1/0 for the vanishing component;
  - CB 15/1 (q = d, Z = −LA, giving A = ±1), CB0 2/0, CB3b/u 1/0, CB4b/u 3/0, CB4b0/u0 1/0.
- The ω_G = 0 substitution is exact: ω_G is a profile constant, and the stage-1 faces of CU2 at t < −m are constant
  multiples of ω_G(2m − 1) with m > 1 (checked on `c_CU2b.txt` and in the own engine at t = −5).
- Coverage read: CU / CB / C1 by the order of x and ℓ; CU1 by the nominal z coefficient; CB's slope constraint
  ρz = x² − h_F − ℓEx. CB3 uses the Riccati equation Db = h_F − b² − 4ρQb. CB2 is a coarser parametrization that
  the proof does not use (CB3 and CB4 cover it), so I did not sample it.

**Missing.** Nothing.

### 4. Optional parts of (A): the h_FF formula, the h_FFF count, the real elliptic corollary

**Statement** (`a_proof.md`, last section). The family B faces at (d, q) = (0, 1/2) and (0, 0) give:

- X73's h_FF formula h_FF/h_F = 6 + 3R/2 − ω_F − 2a_0ω_G − (6R − 3)Y/4;
- H03 linear in h_FFF with a constant coefficient, and even in Z, so at most six h_FFF values;
- for h_F < 0, the a_0-linear coefficients −8h_Fℓ_FG (R = 1, 4/3, with ω_G = 0 forced) and
  −8[81h_Fℓ_FG + 23(h_Fω_F + h_FF)ω_G]/81 (R = 2).

**Grade.** ACCEPTED.

**Evidence.** Rerun identical (`a_coroll.txt`). Re-derived from **my own** K = 1 faces with my own algebra
(`review/coroll_own.py` → `review/coroll_own.txt`):
- the C3 face equals the formula exactly (ratio 1; the lane's ratio 4 is the section's normalization);
- the q = 0 face is the formula at Y = 0;
- H03 has h_FFF-degree 1 with constant coefficient −1/6 (the lane's −16 in its normalization) and is even in Z;
- both linear coefficients come out exactly as stated.

**Missing.** Nothing.

### 5. Incidental: the corner faces fix h_FF = h_FFF = h_FFFF = 0 there too

**Grade.** ACCEPTED (own engine at (1/4, 1/2), `review/indep_run_B.txt`: C3 = −h_FF, and H03, H04 as printed). Not
needed: the corner is excluded by X75 verdict 6(a).

### 6. Method claim: "exact over Q, internally checked, own engine (no X73/X75 code)"

**Grade.** Correct.
- The only external import is the X75 referee's row loader (`engine.py` line 28), as the brief allows.
- Exponent decisions use rationality of the exponents (Puiseux places on the normalization of an algebraic orbit),
  which is valid in the stated scope.
- The face lemma (`b_proof.md`, Setting) is correct: every group coefficient converges, and corrections tend to 0.
  It needs no hypothesis on tied groups that carry corrections.

## Errors and overstatements

None of substance. Presentation points:

1. `b_zero.txt` line 115 prints the basis of the last row subset tried (W11 + P + N: ω_G(6ω_F − 23)), not the
   C3 + H03 + H04 basis that gives ω_F = 4. Together they force **ω_G = 0** at r = 1/2, z ≡ 0. `b_proof.md` only
   says "the trace rows add ω_G-relations"; the statement could say ω_G = 0. This does not matter for (R5), because
   r = 1/2 is excluded anyway.
2. `b_cert.txt` lines 119 and 221: the basis printed for the r = 1/2 survivor is only the guard, because `presolve`
   substitutes ω_F = 4 before the basis. ω_F = 4 appears only in `b_proof.md`'s table. My elimination prints
   [ω_F − 4] (`review/indep_run_B.txt`).
3. `a_proof.md` excludes U1 on m = 1/2, 0 < q < 1/2 by W11 + P + N (`a_U1.txt` line 119). N gives
   X² ∈ {−1/9, 5/583}. With these, W11 becomes −16q³ − 75q² − 93q − 14 and 80q³ + 1003q² − 163q − 4326 (up to
   factors). Their real roots are −2.51, −2, −0.17 and −12.3, −2.19, 2, so none lies in (0, 1/2). The exclusion
   therefore holds for real exponents too (relevant to item 2 of Next steps).
4. `result.md` says "Not refereed; 'independent' is for a referee to say". Independent it is, from the jets on (see
   verdict 6).

## Relation to the graph

**[58f63063] (X73 zeros and poles of k): upgrade to ACCEPTED.** The statement is unchanged. Proposed evidence
entry:

> [exact | ACCEPTED] Recomputed in full by M137 in its own parametric faces engine (symmetric Frenet section;
> exponents and Euler-derivative corrections as ring symbols; exact tropical refinement; lex Gröbner decisions):
> the pole part (families U, U1, U2, B, B2 with their vanishing components), the zeros of k (CU, CU1, CU2, CB, CB3,
> CB4, C1), the h_FF formula, the six-value h_FFF bound and the real elliptic corollary. No disagreement with X73.
> Sharper: in alternative 3, S = 0 occurs only for q ≤ 0 or z ≡ 0 (X73 allowed every q < 1/2). The M137 referee
> checked the faces in a third engine (X73's section K = 1, own code) at a point of every stratum of every family,
> re-decided every stratum in Singular, and checked the partitions. Files: `swarm/M137/a_proof.md`,
> `swarm/M137/c_proof.md`, `a_fam.py`, `c_fam.py`, `a_<family>.txt`, `c_<family>.txt`, `a_coroll.txt`. Verdicts:
> `swarm/M137/REVIEW.md`.

**New fact (proposed by X75's referee, not yet in the graph): (R5) for algebraic orbits (X75), now ACCEPTED.** Use
the text of `swarm/X75/REVIEW.md` "Relation to the graph", with two changes:
- the h_F = 0 bullet reads "alternative 1 with hF = 0, where the faces leave decay orders 1/4 (only with q = 1/2),
  1/2 and 1 (parametric in (r, q), all strata X = 0, L = 0, V = 0 and z ≡ 0; M137), by the corner unit, beta^2 = 0,
  and three units";
- the grade line reads:

> [exact | ACCEPTED] (X75 REVIEW verdict 1; inputs by M137, `swarm/M137/REVIEW.md`). The alt-2, alt-3 and hF != 0
> exclusions were cross-checked in X75's referee's own Bishop and Frenet engines. The pole table [58f63063] and the
> hF = 0 classification were recomputed parametrically by M137 (`swarm/M137/b_proof.md`, `b_cert.txt`,
> `b_zero.txt`) and checked by M137's referee in a third engine at every stratum.

**[4033d044] ((R5)):** in "Missing", item (b) becomes "(b) settled for algebraic orbits: (R5) for algebraic orbits
(X75) [new id], ACCEPTED". Items (a) and (c) are unchanged.

**Sharpenings worth a note under the new fact** (all ACCEPTED, none needed for (R5)):
- at an h_F = 0 alternative-1 pole, r = 1 forces q = −1 with Z = V ≠ 0;
- r = 1/2 forces V = 0;
- r = 1/2 with z ≡ 0 forces ω_G = 0.

No accepted fact is contradicted.

## Open questions

1. **Which of M137's exclusions survive for real exponents?** The decisions use rational roots of the eliminants
   in the exponents, which is valid for algebraic orbits. A transcendental orbit can approach k = ∞ along a
   trajectory with irrational power or logarithmic asymptotics. Every unit-ideal verdict holds for all real
   exponents; the others need real-root tests. The answer marks which pole balances a transcendental orbit can
   still realize (X75 REVIEW Next step 4, X78's polar points).
2. At the (B) vertex r = 1, q = −1, ω_F satisfies a degree-9 polynomial (`b_cert.txt` line 180, reproduced). It
   does not matter for algebraic (R5), but it is an exact constraint in case that balance reappears in the
   transcendental analysis.

## What it answers

- **The brief's question is answered fully.** Its goal was to bring X75's algebraic (R5) from "accepted in outline"
  to ACCEPTED by an own recomputation of its two inputs: (A) the pole part of X73's table, and (B) the h_F = 0
  classification, parametric with the boundary strata. Both are recomputed, and so is the optional (C). The
  results agree with X73 and X75, and sharpen them.
- **Premise check.** This was the right short task: it was X75 REVIEW's Next step 1. It closes item (b) of
  [4033d044] at full grade. It does not move the frontier. (R5) on the guarded chart now rests only on (T), the
  transcendental orbits in E_6 with closure dimension 2-3 (X78), and on the complex strata K Kb = 0 and one-sided
  Q = 0, which this brief explicitly left out.
- **For the equilibrium problem.** An algebraic non-Killing level-5 solution with w_0 ≠ 0 does not exist, at any
  constants, for real data. A real counterexample to (N) at level 5 must have a transcendental orbit closure.

## Tools and techniques

- **Parametric faces engine** (`engine.py`, `cells.py`, `slice2d.py`, `b_cert.py`). Its pieces:
  - exponents are ring symbols, and the Euler derivatives of normalized leading functions are correction symbols;
    a function whose derivative an equation fixes gets none;
  - the face is the top group at corrections 0;
  - an exact tropical refinement in homogeneous coordinates includes the points at infinity;
  - each stratum is decided by lex Gröbner bases with guards and rational roots in the exponents;
  - constants fixed by correction-free constant top groups are substituted exactly before the next stage.

  It turned X73's and X75's hand-organized case analyses into a short, complete certificate (all of (A)-(C) in
  about 2 min). It is reusable for any leading-balance classification with two free exponents.
- **Two-section cross-check.** Because the rows are gauge homogeneous, the same faces can be computed in two
  sections: here the symmetric Frenet section K = Kb = √k, and K = 1 with weight k^{w/2}. This gives an independent
  re-derivation from the jets on at little cost. The sweep over a representative point of every stratum is cheap
  (a few minutes).

## Important

1. **[58f63063] can be upgraded to ACCEPTED, and X75's algebraic (R5) fact can be entered as ACCEPTED.** Both
   missing items of X75 REVIEW verdict 1 are now met: [58f63063] ACCEPTED, and an own parametric re-derivation of
   the h_F = 0 classification. Item (b) of [4033d044] is settled at full grade.
2. No accepted fact is shown wrong or incomplete.

## Next steps

1. **Graph merge:** enter the texts above.
2. **Real-exponent rerun of M137's certificates** (short: about 1 h, 4 cores, 3 GB). Replace the rational-root
   test by real-root isolation in `b_cert.decide`, and add logarithmic correction families where an eliminant has
   an irrational root. The output is the list of pole balances that a transcendental orbit could still approach.
   This is the polar-point input that X75 REVIEW Next step 4 asks for. Coordinate it with X78's referee report.
3. **Use `slice2d.py` for X78-type questions.** That includes the zero-sum boundary family of
   `regular_position_prime.md` (c + d = 0) and the irregular divisors over the (c, d) plane. Both are leading-balance
   classifications with two exponents, which this engine handles directly (the lane's estimate: 1-2 h per new
   family set).

## Reproduction (review)

| script (in `review/`) | output | time | result |
|---|---|---|---|
| `rerun_all.sh` | `rerun_all.log`, `rerun/*.txt` | 125 s | 40 transcripts identical |
| `indep_run.py B` | `indep_run_B.txt` | 26 s | 34 points, faces agree, verdicts agree |
| `indep_run.py A` | `indep_run_A.txt` | 65 s | 81 points, faces agree, verdicts agree |
| `indep_C.py` | `indep_C.txt` | 91 s | 46 points, faces agree, verdicts agree; C1 basis = X73's |
| `partition_check.py` | `partition_check.txt` | seconds | all partitions OK |
| `sweep_B.py` | `sweep_B.txt` | 190 s | 234 (B) strata, faces agree |
| `sweep_AC.py` | `sweep_AC.txt` | 294 s | 210 (A) and 62 (C) strata, faces agree |
| `redecide_B.py`, `redecide_Bzero.py` | `.txt` | 6 s, 15 s | (B) verdicts = lane's |
| `redecide_A.py`, `redecide_C.py`, `redecide_zero.py` | `.txt` | 28 s, 29 s, 6 s | (A), (C) verdicts = lane's |
| `coroll_own.py` | `coroll_own.txt` | seconds | optional parts re-derived |

Run as `SW_MEM_GB=3 swarm/sw run M137 swarm/M137/review/<script>` from the repository root. `review/rerun/` is a
copy of the lane's scripts and transcripts (408 KB); it may be dropped when committing.
