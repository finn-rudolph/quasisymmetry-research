# Review of X116: cell (ii) on a formal germ, a proof of `QS.GermCellII`

Referee (Claude Opus 5.5), 10 Dec 2026, 18:10-18:40, cores 4-7, under 1 GB. Read: `BRIEF.md`, `BRIEF_NOTES.md`,
`NOTES.md`, `result.md`, `check.py`, `field_faces.py`, `affine.py`, `make_certificate.py`, the three certificates,
`check.txt`; against the frozen `lean/QS/Statements/GermCellII.lean`, `QS/Defs/IsGerm.lean`, `Places.lean`,
`TStarChart.lean`, `TStarSystem.lean`, `TStarTerms.lean`, `QS/Data/TStar4.lean`, the consumer
`QS/Proofs/NoTransversalTX.lean`, M176 `REVIEW.md` §1 items 5-6 and `b400eeac_place.md` §6, X114 `result.md`
("Fan"), X111 `REVIEW.md` §2, graph entries [29da3975] and [b400eeac]. My scripts and transcripts are in
`swarm/X116/review/`.

## 0. Summary

The lane proves the frozen statement as frozen, and more. Only three things are used: δ ≠ 0, the derivation clause of
`IsGerm`, and ord ψ(t) > 0. The proof is short and new:
- θ := −2D/ℓ is an Euler operator on K((τ)).
- Bounded primaries (x, and z when bounded) get the lower bound 0, and their coefficient there may vanish. Their
  θ-jets then have zero coefficient at that bound. This removes their exponents from the fan.
- Three residuals of the seven-component field (S, F, G) give a sign tree with 16 exclusions, one surviving cell
  (b = 1, z bounded, L² = −1) and one transfer (q = b > 1, P = ±L). Charts C and D exclude the transfer completely.

I checked everything that decides the result. I re-derived it independently from the frozen Lean tables:
- my own decoder and my own residual construction (different route, different engine) reproduce the lane's 131 + 108 +
  108 group polynomials exactly;
- my own exhaustive fan, an exact line-arrangement enumeration with Gröbner decisions, finds exactly the same survivors;
- genuine truncated Laurent series in the seven coordinates, with no jets and no face lemma, give the predicted lowest
  coefficient of S, F and G at 48 sample germs covering every leaf.

**Grade: ACCEPTED.** It follows that M176's item 5 is closed, and Theorem B_N [b400eeac] can become ACCEPTED. No
mismatch with the frozen statement.

## 1. Runs

All runs through `swarm/sw run X116` with `SW_CORES=4-7`.

| Script | Wall time | Result |
|---|---|---|
| lane `check.py` | 0.8 s | `PASS {'conclude': 1, 'empty': 1, 'exclude': 16, 'group comparisons': 866, 'transfer': 1}`, identical to `check.txt` (sha256 8cdf9dd6…) |
| lane `make_certificate.py` on a copy | 1.3 s | the three certificates byte-identical |
| own `review/mutations.sh` → `mutations.txt` (f70efad7…) | 5 s | regeneration identical; the checker fails closed under a changed face, a reweighted comparison witness, and a source change (−¼·ti → −9/32·ti in D_u, D_v, consistently in `field.txt` and the Lean tables) |
| own `review/indep_rows.py` → `indep_rows.txt` (a63d0807…), `indep_groups.json` (012bd21a…) | 1.5 s | Lean tables = `field.txt`; structure identities; S, F, G in charts Z, C, D; all keys and coefficient polynomials equal to the lane's certificate rows |
| own `review/own_fan.py` → `own_fan_all.txt` (3c4e0eec…) | 10.5 s | Z: 440 cells, survivors only (1, 0) with L²+1 and the ray q = b > 1 with L² = P²; C, D: 131 cells each, no survivor |
| own `review/own_fan.py F,G` → `own_fan_FG.txt` (e4fc7b8c…) | 9.3 s | the same; F and G suffice in all three charts once δ ≠ 0 is used |
| own `NO_DL=1 review/own_fan.py` → `own_fan_nodl.txt` (d074ef06…) | 9.8 s | without δ ≠ 0, 11 of the 35 cells in the open region q > b + 2 also survive (there all three faces are ∝ δ); nothing else changes, and the line q = b + 2 is still excluded |
| own `NO_DL=1 review/nodl_region.py` → `nodl_region.txt` | 6 s | without δ ≠ 0: 35 cells with q > b + 2, 24 still excluded; no new survivor with q ≤ b + 2 |
| own `review/series_check.py` → `series_check.txt` (27419aaa…) | 39 s | `ALL FACES AGREE`: 24 sample points × 2 seeds, 144 face predictions |

My code imports nothing from the lane or from M158. The decoder is my own (bijective base 24 per `TStarTerms.lean`),
and so are the sympy parser of `field.txt`, the residual construction, the arrangement, the decisions and the series
class.

## 2. Verdicts

### 1. The theorem (`result.md`, headline and §4 Conclusion)

**Statement.** Let k be complex constants with δ ≠ 0 (h_F arbitrary), K ⊇ ℂ algebraically closed,
ψ : ChartRing → K((τ)) a ℂ-algebra map, and V with ψ(D f) = V·dψ(f)/dτ for all f and ord ψ(t) > 0. If ord ψ(x) ≥ 0
and ord ψ(ℓ) < 0, then:
- 2 ord ℓ + ord t = 0;
- ord(tℓ² + 1) > 0;
- ord z ≥ 0.

No use of J k, V ≠ 0, h_F ≠ 0 or injectivity. This implies `QS.GermCellII` as frozen (sha256 df932668…, checked by the
checker and by me).

**Grade: ACCEPTED.**

**Evidence:**
- the proof, read line by line (items 2-5 below);
- the lane's exact certificates and checker, rerun;
- my independent derivation and fan (runs above).

**Scope:**
- every germ in the region, including x ≡ 0, x → 0, z ≡ 0, z → 0 and tℓ² + 1 ≡ 0;
- every K and every value of the 13 other constants.

δ ≠ 0 is needed by this argument: my no-δ run shows that at δ = 0 the faces of all three rows vanish on 11 of the 35
cells of the region q > b + 2.
This does not show that the statement fails at δ = 0 (open question 1).

**Missing:** nothing.

### 2. The germ setting (§2): Euler jet lemma and face lemma

**Statements.**
- θ = −(2/ℓ)∂ = (2t/(τt′))·τ d/dτ, with multiplier of order 0 and constant term 2/n.
- If ord f ≥ e, then ord θʲf ≥ e and [θʲf]_e = (2e/n)ʲ[f]_e.
- The face lemma at lower bounds: the coefficient of H at the least monomial bound is the sum over the tied monomials,
  zero groups included.

**Grade: ACCEPTED.**
- I read the proofs. They use only characteristic 0 (na_n ≠ 0) and the Laurent product.
- The normalization [f]_e = κ^(−e) coeff(f, e) with κⁿ = a_n is multiplicative at bounds, and [t]_n = 1.
- At the surviving cell, L² is independent of the choice of κ: L² = a_n·coeff(ℓ, −n/2)².

**Evidence beyond reading:** `series_check.py`.
- It evaluates the true field on arbitrary (non-solution) series: V = −ℓt/t′, u, v from D_c and D_d, η from D_u − D_v.
- It confirms the predicted lowest index and coefficient for every row, including:
  - the zero-coefficient top group (S, key ℓθx);
  - x of positive order;
  - z of positive order at q = 0;
  - c of positive order in chart C.
- This tests exactly what the lemmas assert, by another route.

### 3. The three residuals (§3)

**Statements.**
- S = ∂x − (h_F − x² − δtz/2).
- F = tcd((r+h)/2 − A).
- G = (tcd)²(∂η − D_e).

These are written in the Euler jets of t, x, ℓ and the chart primary (z, c or d), j ≤ 3, and vanish on every germ.

**Grade: ACCEPTED (exact).**

**My construction** (`indep_rows.py`) differs from the lane's:
- no auxiliary row A and no inverse symbols;
- U = c·u = ∂c − σc, R = c·r = ∂U − σU, W = d·v, H = d·h, N = 2cd·η = dR − cH;
- every table monomial is evaluated with its powers of t, c, d tracked exactly and cleared by (tcd)^K (asserted
  nonnegative);
- the chart is substituted before differentiating;
- sympy rings instead of flint.

The structure identities are checked from the Lean tables: D_t, D_c, D_d and D_a have their closed forms,
D_u − D_v = 2e − u² + v², D_u + D_v + u² + v² is free of e, and D_e is affine in e.

**Result:**
- Group counts: Z has S 3, F 24, G 104; C and D have F 23 and G 85 each.
- My keys and coefficient polynomials equal the lane's, keys of zero coefficient included.
- The highest jet index is 3.

### 4. The cover and its decisions (§4, `certificate_{Z,C,D}.json`)

**Statement.**
- In chart Z (b > 0, q ≥ 0) a trichotomy tree has:
  - 10 exclusions;
  - one conclusion at (b, q) = (1, 0) with L² + 1 = 0;
  - one transfer on q = b > 1 with L² = P²;
  - one empty branch.
- In charts C and D (b > 0, q < b) three exclusions each.

**Grade: ACCEPTED (exact).**

**Checker logic** (`check.py`, `affine.py`), read in full:
- Trichotomy splits by integer affine forms.
- Each of the 866 comparisons is an exact nonnegative combination of the cell premises, strict when it uses a strict
  premise.
- The top set is exactly the tied set: every non-top key is strictly dominated.
- The faces are recomputed from the recomputed rows, with the cell's equalities substituted.
- Every leaf satisfies a cofactor identity Σ C_r f_r = H·T over ℚ.
- The guards and exclusion targets are factored into:
  - a nonzero scalar;
  - L, δ;
  - P (in Z only with a certificate of q > 0);
  - affine factors with positivity certificates.
- The empty branch is certified by 0 > 0.

**Independent confirmation** (`own_fan.py`): an exact arrangement of every tie line that can be on top, plus the
domain boundaries and the affine factors of the elimination polynomials.
- Z has 87 vertices, 220 edges and rays, and 133 two-cells.
- Each cell is decided by a lex Gröbner basis with saturation by L, δ, and P where P ≠ 0 (q > 0 in Z, always in C
  and D).
- The survivors are exactly the lane's:
  - (1, 0), with basis {L + δw, L² + 1};
  - the ray q = b > 1 (cells at 4/3 and 2 and the three open pieces), with basis containing (L − P)(L + P).
- C and D have no survivor, also with rows F and G only, as the lane states.

I also verified by hand:
- the four two-face eliminations of the table in §4: (q+2)(q+3)q, 12, 3(b+3), and 2b(b+1)(b+2) at M = LP = 1/8;
- the "small" face L²b/64, to leading order, from the five ti-terms of A.

### 5. The cross-chart implication (§4)

**Statement.** At q = b > 1:
- [c]_m = (P − L)/4 and [d]_m = (−L − P)/4;
- so P = L forces ord c > ord ℓ, and P = −L forces ord d > ord ℓ;
- ord c and ord d are finite because c and d are units;
- the C and D trees exclude every germ with b > 0 and q_C < b (resp. q_D < b).

**Grade: ACCEPTED** (read: c = x/2 − ℓ/4 + z/4 − δt/8, x bounded, t of positive order).

### 6. Hypotheses actually used (§1)

**Grade: ACCEPTED.**
- Used:
  - clause 2 of `IsGerm`;
  - `0 < ord t`;
  - δ ≠ 0, only in the two slope leaves (factor δ in the guard);
  - `IsAlgClosed` only for κ.
- Not used:
  - J k;
  - V ≠ 0;
  - h_F ≠ 0.
- My runs agree: no exclusion of mine needed h_F ≠ 0, and δ ≠ 0 is needed only inside the open region q > b + 2 (11
  of its 35 cells). The lane uses it also on the line q = b + 2, where F and G would do without it.

### 7. Theorem B_N (§7)

**Statement.** M176 REVIEW §1 item 5, "cell (ii) for germs" at δ ≠ 0 and K algebraically closed, is item 1 above.

**Grade: ACCEPTED.** M176's germ (Lemma L over κ̄, ord ψ(t) = ν(t) > 0, ψ(x) bounded with transcendental residue,
ord ψ(ℓ) < 0) satisfies item 1's hypotheses. The conclusion is what M176 §6 uses: z bounded ⇔ c − d bounded, since t
is bounded. All other links are ACCEPTED (T, L, A, I). So **Theorem B_N is ACCEPTED**, at δ ≠ 0 and every h_F.

### 8. The Lean handoff (§6)

This is not a result. It is accurate as far as it goes. The lemma names it cites exist:
- `LaurentSeries.derivative_coeff` in `QS/Lib/LaurentParameter.lean`;
- `QS.laurentDerivation`;
- `QS.derivative_orderTop_of_ne_zero_exponent`;
- Mathlib's `HahnSeries.le_orderTop_iff_forall`, `orderTop_mul`, `coeff_mul_order_add_order`;
- `IsAlgClosed.exists_pow_nat_eq`.

It understates the largest part (item 3), and it does not say that jets beyond θ³ never occur. See §8 below.

## 3. Errors and overstatements

None that affects the result. Precisions:
1. **`field_faces.py` l. 134: the row S is entered by hand.** It is tied to the frozen field only through the identity
   asserted at l. 50 (D_a + (δ/2)D_t = h_F − x² − (δ/2)tz).
   - It is correct: my construction derives S from D_a directly and gets the same polynomial in all three charts.
   - A Lean lane should derive S from the D_a and D_t tables, not copy it.
2. **`result.md` §6 item 3, "a small polynomial interpreter".** The link from `field k` to S, F, G is the bulk of the
   formalization, not a small step: G has 718 terms in Z and 539 in C, D, with jets up to θ³ and D_e's 142 terms.
   Everything else is small.
3. **`NOTES.md`.** "The initial lane sync hit a read-only Git worktree index": the lane could not commit, and the
   orchestrator did. This is a process issue (§9), not a mathematical one.

## 4. Relation to the graph

- **[29da3975] (a) Cell (ii) on formal germs: from accepted in outline to ACCEPTED (exact), with a wider scope.**
  Proposed evidence entry:

  > [exact | ACCEPTED] Cell (ii) on formal germs from the field alone (X116 `result.md`; X116 REVIEW).
  > - *Statement.* Fix complex constants with δ ≠ 0, h_F and the other constants arbitrary. Let K ⊇ ℂ be
  >   algebraically closed, ψ: ChartRing → K((τ)) a ℂ-algebra map with ψ(Df) = V dψ(f)/dτ for all f and
  >   ord ψ(t) > 0. If ψ(x) is bounded and ord ψ(ℓ) < 0, then 2 ord ψ(ℓ) + ord ψ(t) = 0, ord(ψ(tℓ²) + 1) > 0 and ψ(z)
  >   is bounded (z = 2(c − d) + δt/2).
  > - No hypothesis on J, V ≠ 0 or h_F is used: the seven field components alone force cell (ii). This is the frozen
  >   Lean `QS.GermCellII` (in fact stronger).
  > - *Proof.*
  >   - θ = −2D/ℓ is an Euler operator: if ord f ≥ e, then [θʲf]_e = (2e/n)ʲ[f]_e, n = ord t.
  >   - The faces are taken at lower bounds, x and a bounded z at bound 0 with a possibly zero coefficient.
  >   - Three residuals S = Dx − (h_F − x² − δtz/2), F = tcd((r+h)/2 − A) and G = (tcd)²(Dη − D_e) are written in the θ-jets of
  >     t, x, ℓ and a chart primary (z, c or d).
  >   - An exact trichotomy tree in the exponent plane (b, q) = (−2ord ℓ/n, −2ord z/n) has 16 exclusions, the
  >     survivor b = 1, q = 0, L² = −1, and a transfer q = b > 1, P = ±L to the charts of c and d, which exclude
  >     their whole domains.
  >   - 866 comparisons are certified by nonnegative rational combinations; the leaves by cofactor identities over
  >     ℚ.
  > - *Evidence.* The lane's checker. The referee's independent residuals from the Lean tables equal the lane's group
  >   data. The referee's own arrangement fan with Gröbner decisions gives the same survivors. Truncated Laurent
  >   series in the seven coordinates confirm the faces at 48 sample germs.
  > - *Files.* `swarm/X116/result.md`, `check.py`, `certificate_{Z,C,D}.json`, `check.txt`, `swarm/X116/review/`.
  >   Verdicts: swarm/X116/REVIEW.md#2.

  The entry's "accepted in outline" item and its "Missing for ACCEPTED" (Frenet section, dilation, row dictionary)
  become obsolete. This route needs none of them.
- **[b400eeac], evidence "Theorem B_N": from accepted in outline to ACCEPTED (exact).** Replace "cell (ii) (accepted in
  outline)" by "cell (ii) on germs [29da3975] (ACCEPTED, X116)". Delete "Missing for ACCEPTED: the written germ
  setting of cell (ii) (lane candidate M176-a)". Theorem B (general) stays CLAIM.
- **Lean register.** `QS.GermCellII` has an accepted proof in words and certificates; its Lean proof is open.
  `NoTransversalTX` then waits only on X111's two type-(ii) lemmas (`typeII_canonical_chart`,
  `typeII_canonical_row_coefficients`), and `GermTypeIIFirst` on the same two.
- Nothing contradicts a fact. [58f63063] (curve places) is unchanged. The germ result reproves its cell (ii) part for
  curve places by another route, field only.

## 5. Open questions

1. **δ = 0.** At δ = 0 the faces of S, F and G all vanish on 11 of the 35 cells of q > b + 2 (`own_fan_nodl.txt`). Is there a germ at
   δ = 0 with x bounded and ℓ polar that is not of type (ii), for example with a spin pole of order q > b + 2? Or do
   higher coefficients still exclude it? This matters only if a δ = 0 statement is ever needed.
2. **The whole pole fan on germs.** Does the same lower-bound fan give the germ form of `CurvePoleCells` with a
   comparably small certificate? That would use x polar, the other pole regions, and R₁, R₂ where the field does not
   suffice. Through `PlaceLeaf` it would also give K2's curve statement (the brief writer's suggestion).

## 6. What it answers; premise

- **Wanted:**
  - a complete, line-by-line checkable proof of the frozen `QS.GermCellII`;
  - exact certificates;
  - a checker independent of the enumerator;
  - a Lean handoff;
  - the B_N question.

  All delivered, and the proof is stronger than asked.
- **Premise.** Right.
  - `NoTransversalTX` applies exactly this statement (`QS/Proofs/NoTransversalTX.lean` l. 72). It was the one input on
    `QS.N`'s tree there with no accepted proof in words.
  - The frozen statement's extra hypotheses (J, h_F ≠ 0, V ≠ 0) are harmless.
  - The brief rightly ruled out the transcendental-x₀ shortcut, which would not reach the frozen target.
- **What follows.**
  - Theorem B_N is ACCEPTED: entry II of [0e11e0c0](i) on the place route is closed in words.
  - On the Lean route, `NoTransversalTX` rests on GermCellII (now formalizable) and the two type-(ii) lemmas.
  - The truth of (N) is unchanged: it was already proved analytically.
- **What remains:**
  - the Lean proof of GermCellII;
  - X111's two type-(ii) lemmas;
  - Theorem B in general (CLAIM; alternatives 1 and 3).

## 7. Tools and techniques

- **Lower-bound Euler-jet faces.** Give a bounded primary the bound 0 with a possibly vanishing coefficient. Then its
  θ-jets of order ≥ 1 have coefficient 0 there. Its exponent, and its sub-cases (→ 0, ≡ 0), disappear from the fan.
  - The brief's region census had about 125 exclusions over five charts. This has 16 over three.
  - It applies wherever a fan has bounded variables: germ `CurvePoleCells`, K2's curve cells, the X113-type local
    computations.
  - It should be the default for future fans.
- **Clear denominators by monomials in c and d before the chart substitution.** The identities then stay valid
  when a candidate leading coefficient of c or d cancels. This replaces the quadrupole-chart case analysis by one
  cross-chart lemma.
- **The certificate format** realizes X114's kind-12 fan design: trichotomy tree, Farkas witnesses, recomputed faces
  with zero groups, guarded cofactors.
  - It needs neither vertex/ray presentations nor rational-root closings here: every exponent obstruction factors into
    affine forms of strict sign.
  - It is a good template for the generic kind-12 checker.
- **Referee-side: an exhaustive 2-D arrangement fan** (`review/own_fan.py`). It is exact, about 10 s, and independent
  of any hand-chosen tree. It can generate covers for such certificates, or audit them, in other two-exponent problems.

## 8. What a Lean proof lane needs (target: `lean/QS/Proofs/GermCellII.lean`, now `sorry`)

**From the hypotheses:**
- `hg.2.1` (ψ ∘ D = V·d/dτ ∘ ψ);
- `hg.2.2.2` (0 < ord t);
- `k.dl ≠ 0` from `hk`;
- `IsAlgClosed K` for κ;
- CharZero K from ℂ → K.

`hg.1`, `hg.2.2.1` and `k.hF ≠ 0` are not needed.

**General lemmas (no data):**
1. *Setup.*
   - ψ(t), ψ(c), ψ(d) ≠ 0 from the three inverse relations.
   - ψ(ell k) = −V·ψ(t)′/ψ(t), from `hg` on `coord .t` and ψ(curv)·ψ(t) = 1.
   - n : ℕ, n > 0, with ord ψ(t) = n.
   - κⁿ = coeff ψ(t) n.
2. *θ.* θ := (2t/t′)·d/dτ (or −(2V/ℓ)·d/dτ) is a derivation on `LaurentSeries K` with θt = 2t and ψ(D f) = −(ℓ/2)·θψ(f).
3. *Euler jets.* For e : ℤ with e ≤ ord f: e ≤ ord θʲf and coeff(θʲf, e) = (2e/n)ʲ·coeff(f, e). Only j ≤ 3 occurs in
   the rows. For e = 0, j ≥ 1 the coefficient is 0 (bounded x, bounded z).
4. *Bound product and face lemma.* If a ≤ ord f and b ≤ ord g, then a + b ≤ ord fg and
   coeff(fg, a+b) = coeff(f, a)·coeff(g, b). Then the finite-sum version: the coefficient at the least bound is the sum
   over tied monomials, and terms of larger bound are invisible. Mathlib has the exact-order version
   (`coeff_mul_order_add_order`); the bound version is a short lemma.
5. *Cross-chart lemma* (verdict 5) and *conclusion* (b = 1, L² = −1 and bounded z give the three clauses in `WithTop ℤ`).

**Data and its link to the frozen objects (the bulk):**

6. *Rows.* For each chart (Z, C, D), S, F, G as polynomials over ℚ in T, X₀..X₃, L₀..L₃, P₀..P₃ and the 14
   constants:
   - Z: 4, 65 and 718 terms;
   - C and D: 7, 63 and 539 terms (S unused there).

   Their evaluation at the germ's jets vanishes. Suggested route:
   - an MvPolynomial ring with the formal derivation θ̂ (T ↦ 2T, Y_j ↦ Y_{j+1});
   - evaluation commutes with θ̂ (`QS/Lib/PolynomialDerivationEval.lean`, `eval₂_mkDerivation`; or
     `QS/Lib/JetPolynomial.lean`);
   - the closed-form route of `review/indep_rows.py`, where every intermediate is a polynomial: U = c·u, R = c·r,
     N = 2cd·η;
   - table monomials evaluated with t, c, d powers cleared, which avoids inverse symbols;
   - the identities "ψ(c)ψ(u) = eval Û" etc. follow from `hg` on `coord .c, .d` and the closed forms of D_c, D_d and
     D_u − D_v (identities of the frozen `TermTable`s);
   - the vanishing of S, F, G follows from `hg` on `.a, .u, .v, .eta`;
   - the final polynomial identities can be kernel-checked as data.
7. *Groups.* Key (i, j′, −2h) and coefficient polynomial of every group, including zero groups (S's ℓθx group).
   - Z: 3, 24 and 104 groups; C and D: 23 and 85 each.
   - Computable from item 6 by the evaluation X₀ ↦ X, X_{j≥1} ↦ 0, L_j ↦ (−b)ʲL, P_j ↦ (−q)ʲP, T ↦ 1.
8. *Cover.*
   - Three trees: Z with 6 splits, 12 leaves and 1 empty branch; C and D with 1 split and 3 leaves each.
   - 866 comparisons, each a nonnegative rational combination of the cell's premises; `linarith` or kernel arithmetic
     over ℚ.
   - Work with b = −2·ord ℓ/n and q = −2·ord p/n in ℚ, and cast to K for the faces.
   - Split on `0 ≤ ord z ∨ ord z < 0` to set q = 0 or q > 0. P ≠ 0 is available only in the second case.
9. *The 16 exclusions, 1 conclusion and 1 transfer.* Each is a ring identity Σ C_r f_r = H·T over
   ℚ[b, q, X, L, P, consts], plus nonvanishing of H and T: L ≠ 0, P ≠ 0, δ ≠ 0, and positivity of affine factors
   cast to K.
   - 11 exclusions use one row: Z small (3×), large ell and large spin by F; the two slope leaves by S (δP/2); C and D
     small and large quadrupole by F.
   - 5 use F and G: in Z, polar spin below the tie (b = 1, 0 < q < 1), double tie (b = q = 1) and unit spin exponent
     (q = 1, 0 < b < 1); in C and D, the quadrupole tie (b + q = 2).
   - G's full support is needed only for these five leaves, but there it is needed in full: its 104 or 85 groups must be
     compared.
   - G cannot be avoided. By the Euler lemma, θF and θS have the faces of F and S times 2e/n, so they add nothing. At
     the five tie cells S's top group is the zero ℓθx group. The η component of the field enters only through G.

**Form.** With 19 leaves, a direct formalization is feasible: one lemma per leaf, comparisons from generated data.
A generic kind-12 checker with a soundness theorem pays off only if `CurvePoleCells` (K2) is done in the same format.
The certificates fit X114's "Fan" design. Two points differ:
- the cross-chart step is a written lemma (item 5), not data;
- no rational-root closings are needed.

**Size estimate.**
- Items 1-5: a few hundred lines.
- Item 6 is the risk: G is the largest polynomial, with third jets.
- Items 7-9: generated.

## 9. Important (do now)

1. **Graph:** [29da3975](a) from accepted in outline to ACCEPTED, with the wider scope (§4); [b400eeac] Theorem B_N
   from accepted in outline to ACCEPTED.
2. **Launch the Lean proof lane** for `QS.GermCellII` with §8 as its input. Item 6 (row vanishing from `field k`) is
   the part to plan for.
3. **Process:** the Codex lane could not commit in its worktree ("read-only Git worktree index"; the escalation
   request failed). The orchestrator committed at the lane's end. If other Codex lanes run in worktrees, their
   `swarm/sw sync` will fail the same way.

## 10. Next steps

1. **Lean lane `GermCellII`** (Codex, 4-8 h): §8. Start from `review/indep_rows.py`'s closed-form construction for
   item 6.
2. **Research lane: the germ form of `CurvePoleCells` by lower-bound Euler-jet faces** (Codex or Opus, 3 h, workstation,
   seconds of computation). Cover the whole exponent space of x, ℓ, z with R₁, R₂ where needed, in X116's certificate
   format. It would close K2's curve cells through `PlaceLeaf` and test the kind-12 checker on a second instance (open
   question 2).
