# Review of M176: [b400eeac] in place form, [0d12eb98] 5(b3), and the K4 statement sheet

Referee (Opus), 9 Dec 2026, 18:28-18:50, cores 2-3, 1 GB. Read: `BRIEF.md`, `BRIEF_NOTES.md`, `NOTES.md`,
`result.md`, `b400eeac_place.md`, `K4_sheet.md`, all four scripts; against M152 `lemma.md` §0, §6, §8 and REVIEW
verdict 3, M137 `a_proof.md`, `b_proof.md` (Setting) and REVIEW verdicts 1, 6, M158 `fan/table.txt`, X75 REVIEW
addendum 2026-12-05, X78 `logarithmic_unbounded.md`, M154 REVIEW verdict 1, M174's `Places.lean`, `CurvePoleCells.lean`,
`CurveNoPoleII.lean`, `PlaceCurve.lean`, `result.md` §9 and its referee's `REVIEW.md` §3-§8 (worktree, not merged),
`plan.md` K, `nodes.md`, NPN §§4-5. My scripts and transcripts: `swarm/M176/review/`.

## 0. Summary

The lane did what the brief asked. Lemmas T and L are short, complete and correct: I read them line by line and
grade them ACCEPTED. Lemma A, the arclength normal form in the seven chart variables, is ACCEPTED. Its argument is
right, and I reproduced its Kovalevskaya matrix by hand (rows t, c, d, a, u, v) and with my own engine (all rows).
Lemma I is ACCEPTED in chart form; my own exact engine checked it at random points. The one open step is the transfer of
cell (ii) of the curve classification to formal germs over an algebraically closed field. The lane graded it CLAIM.
I grade it **accepted in outline**:
- M137's proof is formal: the face lemma, rational exponents, and exact Gröbner and rational-root decisions over Q in
  symbolic leading coefficients.
- Nothing in it uses ℂ, convergence or a global function field.
- What is missing is the written germ setting: the Puiseux normalization, the Frenet section and the dilation on a
  germ.

So **Theorem B_N** (entry II does not occur) is **accepted in outline**. Theorem B (general) stays CLAIM.

The [0d12eb98] reading is ACCEPTED: (N) uses X78 l. 7-37 only. The K4 sheet is a sound basis for K4's statements,
with four corrections (§2). One finding of the lane matters for K2: clause F (`PlaceTaylor`) is off (N)'s route.

M174's referee found a zero-constant type-(ii) orbit. It is a positive control: it is exactly Lemma A's balance and
satisfies Lemma I. I checked it in my own code; all eight rows vanish on it (§1, item 4).

## 1. Verdicts

Runs (all on cores 2-3, `SW_MEM_GB=1`, through `swarm/sw run M176`):

| Script | Time | Result |
|---|---|---|
| lane `scripts/chart_kovalevskaya.py` | 1.3 s | identical to `chart_kovalevskaya.txt` (sha256 96581830…) |
| lane `scripts/kovalevskaya_fraction.py` | 0.1 s | identical (665d75e6…) |
| lane `scripts/type_ii_jetform.py` (N = 4), (N = 6) | 0.6 s, 0.8 s | identical (5e2afcbe…, cbc1bfe1…) |
| brief `brief/type_ii_check.py` | 0.8 s | identical apart from the timing line |
| own `review/own_kovalevskaya.py` → `own_kovalevskaya.txt` (45bf1fcc…) | 0.6 s | spectrum confirmed |
| own `review/own_lemma_I.py 6` → `own_lemma_I.txt` (b11db2e4…) | 9 s | identity holds at 12 random points |
| own `review/own_positive_control.py` → `own_positive_control.txt` (184a3684…) | 4 s | passes |

My three scripts share no code with the lane, M152 or `laurent.py`. Each has its own regex parser of the frozen row
files and its own series arithmetic.

### 1. Lemma T: exact shift over the generic point of the (t, x)-projection (`b400eeac_place.md` §2)

**Statement.**
- *Setting.* dim S = 2, with t and x algebraically independent. ν is a place of a finite extension F' of ℂ(S) with
  ν = e·ν₀ on ℂ(t, x), where ν₀ is the t-adic valuation.
- *(a)* The residue X of x is transcendental, and κ is algebraic over ℂ(X).
- *(b)* The exact shift is min(ν ℓ, ν Dx).
- *(c)* ν is transversal, with φ = −lc(ℓ)/ν(t), if ν ℓ < ν Dx. Otherwise it is tangent, with ∂̄X = lc(Dx).

**Grade: ACCEPTED.** I read the proof line by line against M152 Lemma 0 (ACCEPTED, M152 REVIEW verdict 3).
- Finiteness uses D ≠ 0 on S: ℓ = Dx = 0 would kill D on ℂ(t, x), hence on F.
- The bound k ≤ k₁ comes from t and x.
- Exactness: at k₀ < k₁, ∂̄X = 0 kills κ, and nφt₀ = 0 gives φ = 0. Then Lemma 0(b) gives shift ≥ k₀ + 1.
- (c) is read off at k₁.

Divisoriality is automatic, because the residue degree over ℂ(X) is finite. The trichotomy R / II / Lo of M154's
table is exhaustive at such ν: ν ℓ ≥ 0 and ν Dx ≥ 0 is R; ν ℓ < min(0, ν Dx) is II; ν Dx < 0 with ν Dx ≤ ν ℓ is Lo.
Nothing is missing.

### 2. Lemma L and Corollary L′: the formal leaf (§3)

**Grade: ACCEPTED.**
- (i) is Lemma 0(b) at f = z, plus the unit case through ∂̄ = 0.
- (ii): multiplicativity from the iterated Leibniz rule. The order and leading coefficient follow from the induction
  v^j(z^n g) ∈ n!/(n−j)! z^{n−j} g + z^{n−j+1}O, whose step I checked.
- (iii): the extension to Frac O, and agreement of two derivations along Ψ on O.
- L′: π∘D = D∘π and π(J) = 0.

Remarks for the Lean statements:
- The proof uses only `IsTransversal ν δ s`, ν trivial on ℂ and ν normalized. It needs neither divisoriality nor
  completions.
- With κ = ℂ it is `PlaceCurve` without completions. A curve place is transversal (M146 Fact 1), and the image is
  dense because Ψ(z) = τ and Ψ(c) = c.

### 3. Lemma A: the arclength normal form in the chart (§5)

**Grade: ACCEPTED (exact).** Steps 1-4 were read line by line.
- *Step 1.* ord V = 1 − n. The primitive s of 1/V has order n. τ₁ = γ^{1/n} w^{1/n} τ uses K algebraically closed,
  and the binomial series for the unit.
- *Step 2.* The rescaling gives a polynomial system. U_η is bounded because A is free of η. f(0, U(0)) = 0 forces
  U_η(0) = 0.
- *Step 3.* The least non-integral exponent r satisfies rW = 𝒦W. This needs only that no non-integer is an
  eigenvalue. The error terms O((U − P)²) and (∂_U f(s,P) − 𝒦)(U − P) are o(s^r), as written.
- *Step 4.* p = s(−4U_t)^{1/2}. x and c − d lie in K[[p]] because U_a(0) = 0 and U_c(0) = U_d(0).

Only the field is used, not J. That is right: the field equations hold on any germ by ψ∘D = V d/dτ∘ψ.

Evidence:
- The lane's two engines reproduce.
- My own engine (`own_kovalevskaya.txt`) uses its own parser of `field.txt`, all 14 constants symbolic. It finds:
  - every monomial of D(y_i) has chart weight ≤ m_i + 1, so f has no negative power of s (also M152 REVIEW verdict 3,
    clause G);
  - the top parts contain only ω_F among the constants, and ω_F drops out at U_a = 0;
  - f(0, U0) = 0 forces U_η(0) = 0;
  - the same matrix, with characteristic polynomial (λ+1)(λ−1)³(λ−2)(λ−3)(λ−4);
  - rank(𝒦 − I) = 4, so the eigenvalue 1 is semisimple with the three free data x₀, w₀, v₁.
- By hand from NPN §4 and the printed `A`, I derived:
  - rows t, c, d, a of 𝒦;
  - A_top(U0) = 2, so U_η(0) = 0;
  - row u = (4, 1, 1, −2, 5/2, −1/2, 1), and row v by symmetry.

  The η row is computed (two lane engines and mine), not derived by hand. Since `field.txt` *is* the frozen Lean
  derivation, an engine reading it is the right check here.
- Positive control (item 4): the zero-constant orbit is exactly the balance U ≡ U0.

### 4. Lemma I: first coefficients (§6)

**Statement.** In the canonical type-(ii) chart: [p⁻⁴]R₁ = −60v₁. At v₁ = 0,
2[p⁰](Dv − D_v) − [p⁻³]R₁/12 + [p⁰](Da − D_a) = 2x₀² − h_F.

**Grade: ACCEPTED (exact).** The evidence:
- the Frenet form, ACCEPTED (X75 `alt2.md` l. 27-31);
- the chart form in M152's engine (brief, rerun identical);
- the jet form at true jets in the lane's own engine (N = 4, 6, rerun identical);
- my own engine (`own_lemma_I.txt`): chart form from `rows_chart.txt`, exact rational arithmetic, absolute-precision
  tracking, every constant and free coefficient random. [p⁻⁵]R₁ = 0 and [p⁻⁴]R₁ = −60v₁ at 6 points. The combination
  equals 2x₀² − h_F at 6 further points with v₁ = 0, and the values are nontrivial (e.g. 117/160).

  This is a random-point check of a polynomial identity, not a symbolic proof; the lane's two symbolic computations
  cover that.

**Positive control** (M174 REVIEW §3, §8; `own_positive_control.txt`). At all 14 constants 0, the orbit
(t, c, d, a, u, v, η) = (−p²/4, 1/(2p), 1/(2p), 0, −1/p, −1/p, 0) with D = d/dp has these properties:
- it satisfies the field exactly;
- all **eight** rows vanish on it (M174's referee checked four);
- at the control constants δ = 1, h_F = 2 the field fails on it;
- Lemma I's chart formulas reproduce u, v and η from c and d;
- in Lemma A's variables it is exactly U ≡ U0.

So it is a type-(ii) germ in exact canonical form with V = 1, x ≡ 0 and v₁ = 0. Lemma I reads 2·0² = h_F = 0
there: consistent, though not a test of the coefficients.

### 5. Cell (ii) for germs: the transfer (§4)

**Statement.** Let δ ≠ 0, K algebraically closed, and ψ a germ with ψ(x) bounded and ord ψ(ℓ) < 0. Then
2 ord ℓ + ord t = 0, t ℓ² → −1, and z is bounded.

**Grade: accepted in outline** (the lane: CLAIM).

What I checked:
- M137's setting (`b_proof.md`, Setting; M137 REVIEW verdict 6) needs exactly three things:
  - every function is a Puiseux series in k, and D = ℓ k d/dk with ℓ ≢ 0;
  - the face lemma: group coefficients have limits, and the corrections E^j λ, E^j ζ tend to 0;
  - exponents are rational.
- All three hold on a germ ψ: ChartRing → K((τ)):
  - ψ(k) = τ^{−N}·unit, and an N-th root of the unit exists in K[[τ]];
  - ψ(ℓ) = −Vψ(t)′/ψ(t) ≠ 0;
  - "tends to 0" means positive order;
  - exponents are integers in τ.
- The decisions are exact over Q. They use `sp.groebner` and `sp.roots(…, filter="Q")` in `b_cert.py`, and grep
  finds no float, numpy or mpmath in M137.
  - The leading coefficients X, L, Z and the constants are symbols, so ideal membership and unit ideals hold over
    any field.
  - `presolve` only drops equations that fix a profile constant. Over K this only weakens the hypotheses.
- Family B, B0 with d > 0 leaves d = 1/2 (L² = −1, z bounded) and q = d > 1/2. The latter goes to B2b/u(0), where
  every stratum is excluded by C3 + W11 (M137 REVIEW verdict 1: 210 strata in the referee's own engine, partitions
  checked).
- M158's fan gives the same list (`table.txt`: the (ii) cells at m = 0, d = 1, and the cancellation cell (0, d, d)
  closed by the quadrupole charts). Its one float (`table.py` l. 136, `dpos`) is computed and never used.
- The X75 referee already found the classification local for convergent germs over ℂ (addendum 2026-12-05, step 4;
  the lane's quote is accurate). The new points, formal series and K ⊋ ℂ, are harmless for the reasons above.

**Missing for ACCEPTED:** the germ setting written out:
1. the uniformizer with ψ(k) = τ^{−N};
2. the symmetric Frenet section K = K̄ = k^{1/2} on the germ;
3. the dilation to β = 1 (scalars in ℂ, constants stay in ℂ);
4. the dictionary of M137's six section rows (C3, W11, W12 ± W21, H03, H04) to the field identities and R₀..R₃.
   This is shared with K2's curve form; it is not new here.

Alternatively, K2's germ form of `CurvePoleCells`, once proved, settles it.

### 6. Theorem B_N, the form (N) uses (§6)

**Statement.** δ ≠ 0, h_F arbitrary. S is as in Lemma T, and ν is a place of F' extending ν₀. Then ν ℓ ≥ 0 or
ν Dx ≤ ν ℓ.

**Grade: accepted in outline.**
- The composition T → L, L′ → cell (ii) → A → I → "2X² = h_F with X transcendental" is correct.
- Every link is ACCEPTED except item 5.
- x₀ = X: the constant term of ψ(x) in p equals that in τ, because ψ(x) ∈ K[[s]] ⊂ K[[τ]].

**Missing:** item 5's write-up. δ ≠ 0 enters only through cell (ii); h_F ≠ 0 is not used.

### 7. Theorem B, general form (§7)

**Grade: CLAIM.** The reduction (transversal place ⇒ germ ⇒ a curve cell) is right. The germ forms of alternatives
1 and 3 are not examined; their hand normal forms ("W₀ = ±1 by hand", Hensel choices; M174 `result.md` §9) need
their own transfer. It is not on (N)'s route.

### 8. [0d12eb98] 5(b3) is off the route (`K4_sheet.md` §1)

**Grade: ACCEPTED (reading).**
- X78 `logarithmic_unbounded.md` l. 7-37 is face algebra; I read it.
  - x is bounded through the top monomial of C₃, at every h.
  - The strict interval 1 < w < 2 is excluded by the normalized P₃ face: for each h it forces X algebraic,
    and at X² = h it is −1110X²/169 ≠ 0.
  - w = 2 is excluded by resultants, at every h.
- l. 39-68 uses the Taylor flow (l. 43, clause F, per M152 §6) and the continuation (l. 51-68). At moving centre
  [e7997b82] (hypothesis X ∉ ℂ) replaces them.
- l. 70's bounded-z case needs at moving centre only [a5f03b8f].
- The scan of `subwall.md`, `wall.md` and `regular_center.md` finds no Taylor flow, model or analytic tool.

### 9. Clause F off the route; [d5aef20e] not needed; chart rows are true-jet rows

**Grade: ACCEPTED (readings).**
- *Clause F.* M152 §6 and §8 list F only for 5(a), 5(b)'s sub-square-root interval and C8, all off the route.
  M154's sub-wall node and X83 use E, G, R.
- *[d5aef20e].* No route source uses Φ (grep for Φ, "first integral", "fibre" in X84, M164, X83, X78
  `regular_center.md`, M154 `subwall.md`, X73 `one_slope.md`).
- *True jets.* In `ChartRing`, s₂ = A − η = Dv + v² and r₂ = A + η = Du + u² by the definition of D. So statements
  in `J k` are true-jet statements. M152 REVIEW open question 3 concerns series ansätze, not the Lean objects.

### 10. The K4 statement sheet (`K4_sheet.md` §2-3)

**Grade:** a correct node list and faithful statement sketches, with the corrections of §2 below (statements, not
proofs; not compiled).
- The tree of §2 is complete: t constant, entry A, then R / II / Lo at the generic (t, x)-place (Lemma T makes the
  split exhaustive).
- [e7997b82] is indeed missing from `plan.md`, `nodes.md` and both closures (grep).
- The line numbers cited for `nodes.md` are right.
- The GTX equivalence (`ResidueIndep ν ![x]` with 0 < val t ⇔ ν = ν(t)·ν₀ on ℂ(t, x)) is correct.
- `TConstCurv` covers all dimensions, as the tree needs.

## 2. Errors and overstatements

1. **`K4_sheet.md` 2.5, "H₄₀ = 16R₃ … Four rows suffice" for [e7997b82].**
   - "H₄₀ = 16R₃" is a face-level correspondence on the sub-wall stratum ("H40 = 16 R3, equally 16 R7", M154 REVIEW
     verdict 1, Step 3), not a row identity.
   - NPN names R₇ = H₄₀ (the sheet's own §4: H₀₄..H₄₀ = R₃..R₇).
   - The graph statement of [e7997b82] assumes the eight rows, and M154 REVIEW Step 2 builds the stratum ideal from
     the spin-free parts of R₃..R₇.
   - **Correct:** "Rows: the faces of C₃, E₂, R₀, R₃ (H₄₀'s face is 16× R₃'s on this stratum), R₁, R₁ − tR₂ and the
     stratum ideal from R₃..R₇: M163 Theorem A needed (R₄..R₇ ∈ `J k`, explicit identities)."
2. **`K4_sheet.md` 2.2 `PlaceLeaf`: missing hypothesis.** ℂ → `ResField ν` and Ψ(c) = C c need ν trivial on ℂ.
   **Add** `∀ c : ℂ, c ≠ 0 → ν (algebraMap ℂ F' c) = 0` (or `IsPlace ν`). Divisoriality is not needed.
3. **`K4_sheet.md` 2.3 and G1: the guard on the constants.**
   - K2 states `CurvePoleCells` at `k.dl * k.hF ≠ 0`, while 2.3 says `k.dl ≠ 0`. Either state 2.3 at
     `k.dl * k.hF ≠ 0` (enough for (N)) or ask K2 for G1 at `k.dl ≠ 0` (M137's scope).
   - The zero-constant orbit shows that no guard can be dropped from a germ *exclusion* (germ `CurveNoPoleII`). G2
     (conclusion 2X² = h_F) needs no guard and holds on the orbit.
4. **`b400eeac_place.md` §4 and `K4_sheet.md` 2.3 cite "CurvePoleCells case (ii)".** Carry M174 REVIEW edit 1 (§5)
   into any germ form of the whole statement: the x → 0 branch of cell (ii) is X = 2h_F L, not X = 2L. The lane's G1
   (2 ord ℓ + ord t = 0, tℓ² → −1, z bounded) does not contain that relation and is unaffected.
5. **`result.md` §0 item 1, "a complete proof in the form (N) uses"**: complete except the cell (ii) transfer. The
   lane's own table says so; the headline should read "complete modulo the transfer of cell (ii) to germs (§4)".
6. **`result.md` §2**, "every curve-place statement that is proved by exact algebra over Q holds on it" (graded
   heuristic by the lane). This is true for M137's face classification. It is not automatic for statements whose
   proofs use a global step (`arclength.md`'s last paragraph) or hand normal forms chosen by Hensel arguments
   (alternatives 1, 3). Keep it heuristic.

No error in Lemmas T, L, A, I.

## 3. Relation to the graph

- **[b400eeac]** (proved, ACCEPTED analytic). New evidence entry, proposed text:

  > [proved | accepted in outline] Place form for (N) (M176 `b400eeac_place.md` Theorem B_N; M176 REVIEW).
  > - *Statement.* Fix complex constants with δ ≠ 0. Let S ⊂ U be irreducible and D-invariant, with R₀..R₃ ∈ I(S),
  >   D ≠ 0 on S, dim S = 2, and t, x algebraically independent. Let ν be a place of a finite extension of ℂ(S)
  >   extending the t-adic valuation of ℂ(t, x). Then ν(ℓ) ≥ 0 or ν(Dx) ≤ ν(ℓ): entry II of [0e11e0c0] (i) does
  >   not occur.
  > - *Proof.*
  >   - Lemma T: the exact shift is min(ν ℓ, ν Dx), and the place is transversal iff ν ℓ < ν Dx (ACCEPTED).
  >   - Lemma L: the formal leaf Ψ(f) = Σ res(v^j f) τ^j/j!, v = D/Dz, is a differential embedding into κ((τ)) whose
  >     constant terms are the residues (ACCEPTED).
  >   - Cell (ii) of the pole classification on the germ: M137 family B, transfer to germs over κ̄ (accepted in
  >     outline).
  >   - Lemma A: the chart Kovalevskaya spectrum −1, 1, 1, 1, 2, 3, 4 gives the canonical chart (ACCEPTED, exact).
  >   - Lemma I: 2x₀² = h_F (ACCEPTED, exact).
  >   - With x₀ = X transcendental, a contradiction.
  > - No model, foliation, holomorphic disc or completion.
  > - Missing for ACCEPTED: the written germ setting of M137's family B (uniformizer, Frenet section, dilation,
  >   row dictionary).
  > - Files: `swarm/M176/b400eeac_place.md`, `swarm/M176/scripts/`, `swarm/M176/review/`. Verdicts:
  >   swarm/M176/REVIEW.md#1.

  Theorem B (all places of all finite extensions, any dimension; the place form of the whole fact): CLAIM.
- **[b3997828] (place lemma):** new clauses, proposed as evidence:
  - "Clause L (formal leaf): at a transversal place, v = D/Dz preserves O and Ψ is an order-preserving differential
    embedding (F', D) → (κ((τ)), Ψ(Dz) d/dτ) with constant terms the residues; no completion" (ACCEPTED);
  - "Lemma T" as a corollary over the generic point of a (t, x)-projection (ACCEPTED).
- **[c398917b] / [58f63063] (ii):** new evidence: "the type-(ii) normal form in the seven chart variables
  (Kovalevskaya spectrum −1, 1, 1, 1, 2, 3, 4, constant-free; only the field), for germs over any algebraically
  closed K ⊇ ℂ" (ACCEPTED, exact; M176 `b400eeac_place.md` §5, `review/own_kovalevskaya.txt`).
- **[0e11e0c0]:** note: entry II of (i) is Lemma T + Theorem B_N.
- **[e7997b82]:** add an evidence edge into [0e11e0c0]'s closure (the D-regular block at moving centre: [0d12eb98]
  l. 7-37, [a5f03b8f], [e7997b82], [1acb4528] varying-centre part), so that `closure.py` includes it.
- **[0d12eb98]:** note: (N) uses X78 l. 7-37 only; 5(a), 5(b)'s sub-square-root interval and C8 are off the route
  (M176 REVIEW verdict 8).
- **The zero-constant orbit** (M174 REVIEW §8): its eight rows vanish (`review/own_positive_control.txt`; M174's
  referee checked four). It is a type-(ii) germ in exact canonical form, consistent with [58f63063](ii) and
  `curve_ii_full`'s branch x₀ = 0. If the orchestrator records it, add "all eight rows" (exact, internally checked).
- Nothing contradicts a fact.

## 4. Open questions

1. **Cell (ii) at transcendental x₀ by a few faces.**
   - At a germ with transcendental leading x₀, every face that reduces to a nonzero polynomial in X over ℂ already
     excludes.
   - Does M137's family B (d > 0) then collapse to a short hand list? If so, Theorem B_N needs no curve input
     (a version of M152 REVIEW open question 1).
2. **Germ forms of alternatives 1 and 3:** what does Theorem B (general) need beyond Lemma A for their normal forms?
3. **Mathlib support** for extending a discrete valuation to a finite extension (Chevalley; the place GTX of K4's
   top node, and the prime over s = ∞ in 2.7). The answer decides a library item.

## 5. What it answers; premise

- **Wanted** (brief): [b400eeac] in place form with a complete proof, the 5(b3) reading, and the K4 sheet. All three
  were delivered. The proof is complete except one transfer, which I find sound in outline.
- **K4.** It can be briefed with places (definitions #9), clauses E, S, G, R, the new L, Lemma T, and K2's germ
  statements. Models, foliations, holomorphic leaves and Fuchs theory drop out of (N)'s route.
- **Truth of (N).** Unchanged: [b400eeac] was already ACCEPTED analytically.
- **Premise.** Right and needed: K4 could not write statements around analytic objects. The narrowing of the brief
  (5(b3) as a reading only) was correct.
- **What could still hide a gap:**
  - the germ transfer (item 5);
  - the Frenet ↔ chart dictionary, shared with K2.

## 6. Tools and techniques

- **The formal leaf through the generic point of a divisor (Lemma L).** Its coefficient field is the residue field, so
  no general point is chosen, and V ≠ 0 holds by injectivity. It removes X75's "precision for the formal version". It
  is the natural Lean object behind `PlaceCurve` and any "leaf" argument on surfaces or threefolds, e.g. a place form
  of [29f45d4d](d) or of M164 `part2.md`'s transverse pole.
- **Kovalevskaya in the chart variables, from the field alone (Lemma A).** It replaces the Bishop lift. The same
  rescaling by the (R2) weights should give normal forms of the other balances (types (i), (iii)) for germs.

## 7. Important (do now)

1. **For K2 (M174's statements):**
   - add the germ object `IsGerm` and the germ statements G1 (germ `CurvePoleCells`, at least cell (ii), with
     M174 REVIEW edit 1) and G2 (type-(ii) first coefficients, 2X² = h_F, no guard needed);
   - add `PlaceLeaf` (Lemma L) as a general valuation statement; `PlaceCurve` follows from it with Fact 1;
   - `PlaceTaylor` (clause F) is not needed for (N);
   - the zero-constant orbit is a witness for `IsGerm` and G2.
2. **For `plan.md` K4 and `nodes.md`:**
   - add [e7997b82];
   - [0d12eb98] l. 7-37 only; [1acb4528] at moving centre only; [5dc10038] in the weak form;
   - [d5aef20e] not needed;
   - M163 Theorem A needed for [e7997b82], [1acb4528] and M164's G;
   - [b400eeac] as Lemma T + `PlaceLeaf` + G1, G2.
3. **Graph:** the [e7997b82] edge into [0e11e0c0]'s closure (otherwise `closure.py` keeps missing a node on the route).

## 8. Next steps

1. **K2 follow-up, statements** (Codex, 1-2 h, careful tier for `IsGerm` and `PlaceLeaf`): §7 item 1. The statement
   and its proof from different lanes, as decided.
2. **K4 statements** (Codex, 4-6 h) from `K4_sheet.md` §2 with the corrections of §2 above.
3. **Transfer write-up or open question 1** (Opus, 1-2 h, < 1 GB): the germ setting of M137's family B (§1 item 5,
   points 1-4), or a short face proof of cell (ii) at transcendental x₀. Either upgrades Theorem B_N to ACCEPTED.
4. Graph merge: the entries of §3.
