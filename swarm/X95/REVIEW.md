# X95 light statement review (track K3: threefolds and N = 0)

Referee: light statement referee (Claude Opus 5.5), 9 Dec. Branch X95 at `738925a`. Rules:
`rules/lean/STATEMENT_REFEREE_LIGHT.md`. Scratch and scripts: `swarm/X95/review/`.

Read: `QS/Defs/TStarGradings.lean`, `QS/Data/TStarUpperCoefficients.lean`, its generator and test, the seven statements,
the witness and its proof, the ten register rows, `swarm/X95/result.md`. Against: the graph entries of the seven nodes;
`rounds/R19/formalization_plan/plan.md` (K3) and `definitions.md` #10; NPN §4 (R2), (R5); X88 `proof.md` §§1-5; M165
`n0.tex` §§1-8 (Lemmas 3, 4, 10, 11, 12); M160 REVIEW verdicts 3-5; M162 `q.md` §6 and `q/axis_k.txt`; M159
`review/ref_partA.txt`; the frozen `TStarChart`, `TStarSystem`, `TStarPrimes`, `TCore`; Mathlib's `QuadraticAlgebra`
(ω² = a + bω, norm = re² + b·re·im − a·im²).

## Verdicts

| Statement or file | Verdict |
|---|---|
| `QS/Defs/TStarGradings.lean` | **FAITHFUL** to definitions #10 and to the sources' objects (details below). |
| `QS/Data/TStarUpperCoefficients.lean` | Hash matches the register. The generator reruns to the same bytes (below). |
| `QS.ThreefoldDimension` (bd5c8b3e) | **FAITHFUL.** |
| `QS.VelocityBoundary` (beca9ab9) | **FAITHFUL.** |
| `QS.ThreefoldDominance` (5d4db2d5) | **FAITHFUL.** |
| `QS.NineRowsGenericFibre` (fa81b4a3) | **FAITHFUL.** |
| `QS.CollisionBoundaryOrders` (80f59c90) | **FAITHFUL.** |
| `QS.RadialDepths` (0d40f6e8) | **FAITHFUL.** |
| `QS.CollisionFirstLayer` (1955b97f) | **FAITHFUL.** |
| `QS.CollisionProfiles_witness` | **FAITHFUL**, proved. |

**Edits required: none.** One optional edit to the register (E1, below).

## The definitions

- **Indexing and rows.** `chargedRow k i` is the (i mod 3)-th iterate of f ↦ Df + m(a − 2c)f on frozen row ⌊i/3⌋,
  with m = 0, 1, −1. That is M165 §1 and X88 §1-2: 6H₀₃ = Ξ₄ − h_FFF = `R0_Xi`, W₁₂/i, W₂₁/i, physical charges 0, ±1.
  The universal rows use the same rule over ℚ[24 letters], with charges 0, 1, −1, 4, 2, 0, −2, −4 (X88 table) and
  the inverse rule D(t⁻¹) = −t⁻²Dt. `laurentNormal` is the canonical Laurent representative. Seeds 4-7 (H₁₃..H₄₀) are
  M163's Laurent identities in R₀..R₃, DR₁, DR₂. The generator compares them with M146's rows, all constants symbolic;
  I reran it (below).
- **Degrees.** Nominal velocity degrees (4,5,5,6,6,6,6,6)+j and units t^ν cd with ν = (2,1,0,3,2,1,0,−1) are X88's
  table (state degree σ = d + ν + 2). `radialDepth` = σ − (state degree of the term) is M165 Lemma 3's m.
  `profileDepth` is M159's table, slot by slot. `dilationWeight` (unused by the statements) is NPN (R2), letter by letter.
- **Homogenization and radial family.** `homogenizedAt` writes C(coeff)·q^α·(velocity monomial)·z^depth·h^(N−e). After
  division by q₀^ν q₁ q₂ this is M165's f̂ᵢ = z^d (t^ν cd)⁻¹ f^hom(a/z, u/z, v/z, η/z², h) at (t,c,d) = (T,C,D)/z, term
  by term. The `toNat` and ℕ-subtraction are harmless because the depth and velocity bounds hold (`RadialDepths`;
  `VelocityBoundary` part 1).
- **The collision point.** `liftedRow` evaluates at a = 1, u = x, v = (U + h v₀) + (−1 + h v₁)x, η = (−U/2 + h e₀) +
  (1 + h e₁)x in x² = h s₀ + (U + h s₁)x, U = g z³/(12 q₀q₁q₂). That is Lemma 10's presentation to first order in h.
  `firstLayer` is (Aᵢ(z,0), Bᵢ(z,0)). `centeredLayer` is Ãᵢ = A + UB/2. `lineLayer` is X89's normalization (times CD).
  The pivot correction is quantified (∃!, ∀), never constructed.
- **Primes.** `positions` = ℂ[t±,c±,d±] in the chart. `DominatesPositions` says I ∩ positions = 0. `positionField` is
  ℂ(B) inside the function field.

## The statements

1. **ThreefoldDimension.** Hypotheses: δh_F ≠ 0, I prime, D-stable, t not constant mod I (bd5c8b3e's "t varies").
   With rows 0-8 ⊆ I: (I) dim S ≤ 2 dim B, (III) no fourfold over a position surface. M160 REVIEW 5: both hold with
   rows 0-8. With J ⊆ I (the eight rows, through M163 Theorem A): dim S ≤ 3. If dominant, [ℂ(S) : ℂ(B)] ≤ 23, or 21 at
   ω_F = 4, as a `Module.rank`. A cardinal bound also excludes an infinite degree. The ramification-index corollary is
   omitted. It follows from the degree by the valuation inequality.
2. **VelocityBoundary.** (i) Rows 0-8 are bounded by their nominal velocity degrees. (ii) Each Dξ raises velocity
   degree by at most one, and its degree-raising part is (R5)/X88 (3), with G = (ω_F − 4)/(16tcd). (iii) At every
   torus point, the top equals t^ν cd · bᵢ(a,u,v,η,G), with bᵢ the top at the unit position and ω_F = 4 + 16G (Lemma
   3(c)). (iv) b₀|_{a=0} = 16(us − η)(η + vs). All nine bᵢ vanish on both conics. On a = 1 they generate (3(u+v) −
   4G, 2η − (u−v), uv) in ℚ[u,v,η,G] (M160 REVIEW 3). Hilbert polynomials and reducedness are omitted, as the plan
   asks.
3. **ThreefoldDominance.** I prime, D-stable, rows 0-8 ⊆ I, t not constant, trdeg 3 ⇒ I ∩ positions = 0. This is M160
   REVIEW 4, word for word.
4. **NineRowsGenericFibre.** h ∈ √(nine homogenized rows) in ℂ(t,c,d)[a,u,v,w,h], with η = 2w². That is Theorem 1.
   Then a nonzero Laurent position polynomial in the nine-row ideal of the chart (the affine consequence). Then
   rows 0-8 ⊆ J (nodes.md). The statement holds at every δ with δh_F ≠ 0. The source sets δ = 1, and the dilation
   transports it: the rows are dilation-homogeneous, and the dilation acts on ℂ(t,c,d)[a,u,v,w] fixing h.
5. **CollisionBoundaryOrders.** At δ = 1, h_F ≠ 0, on the lines (1,3,5) and (1,2,3): a unique pivot correction, and
   Φ = r₀r_U. Then [z^{<5}] = 0 and [z⁵] = −9k/4 for both factors. Then [z^{<10}]Φ = 0 and [z¹⁰]Φ = 81k²/16, with
   order 10 if k ≠ 0. At k = 0: the two z⁶ factors, Φ's z¹² coefficient their product, and order 12 when that product
   is nonzero. The factors are ACCEPTED (M165 REVIEW 3; the graph gives the products 1/120000 and 1/76800). At g = k
   = 0: Aᵢ = 0, ∂_h s₀ = 0, Φ ≡ 0, Bᵢ ∈ ℚ·β, and [z³]B₁ = 4c₁(C−D) = 18 on (3,5). This is Lemma 12(a)-(d) and its
   graph entry.
6. **RadialDepths.** At δ = 1, for all 24 rows: every term has depth ≥ 0, some term has depth 0, no term has depth 1,
   and velocity degree ≤ nominal. Each constant sits at depth ≥ its table value, with equality attained by some term.
   In g, k, b the depths add as a lower bound. Per-letter bounds and sharpness are in the original constants, as in
   M159 (`ref_partA.txt`: "first depths" in omF, lFG, mFGG). The additive rule is in g, k, b only, as in M162 A1
   and the graph entry. "Depth 0 is profile-free" follows, since every profile depth is ≥ 2.
7. **CollisionFirstLayer.** Part 1 (g = 0, z = 1, every nonzero position): Q1(a). Aᵢ = cᵢk/(t²cd); Bᵢ as stated;
   c₁ = −9/4; κ₁ = κ₂ = 0. cᵢ = 0 exactly for the pivots and rows 15-17 (q.md: "nonzero for 18 of the 21 residual
   rows"). The s₀, v₀, e₀ corrections are `q/axis_k.txt` term by term. Part 2 (g ≠ 0, radial series): Q1(b) through
   depth 9. Nothing at depth ≤ 4. At depth 5, cᵢk/(t²cd). At depth 6, cᵢ times g, g². At depth 7, cᵢ times g h_Fω_G,
   with a coefficient not identically zero. At depth 8, row-dependent gk plus cᵢ g²ω_G. At depth 9, g², g³. The
   Laurent coefficients come before the profile quantifier, as in the source (rational, profile-free).
8. **CollisionProfiles_witness.** Every (g, k) occurs with δ = h_F = 1. So the hypotheses of 5 and 7 can hold, and
   so can the h_F guard of 2 and 4. The prime-ideal statements 1 and 3 are lemmas toward a contradiction. Their full
   hypothesis sets are expected to be empty (3 with 4 excludes them), so they have no satisfiability witness. The
   brief does not ask for one.

**Guards.** The sources hold at all profiles (δ ≠ 0, or δ = 1, with h_F = 0 included). The Lean adds h_F ≠ 0
throughout, and δ = 1 in 5 and 7. Every statement is weaker than its source, as the brief decided ("guards as in the
frozen statements").

## Internal checks (mine; not independent)

All three run in exact arithmetic, on the frozen M146 rows (`laurent.py`), with `SW_CORES=0-1 SW_MEM_GB=2`.

- `review/vb_check.py` → `vb_check.txt`, ALL PASS. All 14 constants are symbolic or random, δ and h_F included.
  - (i) Rows 0-8 reach exactly their nominal velocity degrees.
  - (ii) The field bound holds, and the degree-raising part is the displayed field at random points.
  - (iii) The tops contain no constant other than ω_F, and top(q,k) = q₀^ν q₁q₂ · bᵢ(a,u,v,η,G) at random points.
    So the h_F and δ guards are not needed for 2.
  - (iv) b₀|_{a=0} is correct, and all nine faces vanish on both conics.
- `review/collision_check.py` → `collision_check.txt`, ALL PASS. It rebuilds `liftedRow`, `IsPivotCorrection`,
  `firstLayer`, `centeredLayer` and `lineLayer` literally. Only the top two velocity layers reach h⁰, h¹, and the
  truncation is exact.
  - Part 1 of 7, at two random positions and profiles: the cᵢ, κᵢ are constants, and the s₀, v₀, e₀ formulas hold.
    The cᵢ are those of `q/axis_k.txt` for all 24 rows, so M146's normalization of rows 9-23 is X89's. Zero set:
    {0, 3, 6, 15, 16, 17}. c₁ = −9/4.
  - Statement 5 on both lines, as series to z¹³: (b) at random k ≠ 0; (c) at k = 0, random g (r₀, r_U = −1813/600,
    −469/40 at g = −7 on (3,5)); (d) at g = k = 0, including Bᵢ ∝ B₁ and [z³]B₁ = 18.
  - Part 2 of 7, at a random position: z⁰..z⁵, and cᵢ-proportionality at z⁶, z⁷ (and at z⁸ when k = 0).
- `review/rerun_gen.py` → `rerun_gen.txt`. It reruns `lean/gen/tstar_gradings.py`, writing into the scratchpad.
  All 9382, 8720, 9409, 9443 Laurent coefficients of R₄..R₇ agree. The data and test files are byte-identical to the
  committed ones (data sha256 41720d34…, as in the register).

## The check

`SW_CORES=0-1 SW_MEM_GB=2 swarm/sw lean X95 lean/check.sh` → **PASS** (exit 0, within 2 GB; `review/check_run.txt`):
- 80 rows, 70 frozen, all hashes match; 0 forbidden constructs.
- `lake build` exit 0. 17 sorry declarations, all named whole-proof stubs in `QS/Proofs/`.
- 2469 declarations, standard axioms only.
- Status: seven K3 statements `sorry: <own name>`; `QS.CollisionProfiles_witness.proof` proved.

## Ambiguities for the user

- **The degree bound of bd5c8b3e.** Reading 1: keep the 23/21 bound (faithful to (V); in truth vacuous since N = 0).
  Reading 2: drop it as off the route (graph note). **Recommend 1.** It costs the proof nothing (see "Other lanes").
- **Guards.** Reading 1: h_F ≠ 0 everywhere (as written; brief). Reading 2: δ ≠ 0 only, where the source has it.
  **Recommend 1** (decided). For `VelocityBoundary` the guard is unused (check (iii)).
- **CollisionFirstLayer depth.** Reading 1: through depth 9 (as written; graph text). Reading 2: through depth 11
  (q.md's table). **Recommend 1.** Depths 10-11 enter no downstream fact.

## Optional edit

**E1** (`lean/STATEMENTS.md`, row `QS/Data/TStarUpperCoefficients.lean`, source cell). The current text reads as if
41720d34… were the hash of `syzygy_coeffs.txt`. It is the output's hash, and the other data rows write it that way.
- Old: `` `SW_CORES=0-3 SW_MEM_GB=2 swarm/sw run X95 lean/gen/tstar_gradings.py` from M163’s verified syzygy_coeffs.txt, sha256 41720d34fc71e8a0cc660c409a0b004b91f4ff628204167775b06b15f4e5053f ``
- New: `` `SW_CORES=0-3 SW_MEM_GB=2 swarm/sw run X95 lean/gen/tstar_gradings.py` (from `swarm/M163/lane/work/syzygy_coeffs.txt` and `swarm/M146/attach/rows/rows_chart.txt`; output sha256 41720d34fc71e8a0cc660c409a0b004b91f4ff628204167775b06b15f4e5053f) ``

## Other lanes and the graph

- **The graph:** no change. These are statements; no fact moves.
- **K3 proof lane: the second conjunct of `ThreefoldDimension` follows from the first and `NineRowsGenericFibre`.**
  1. A prime containing the nine rows cannot dominate: part 2 of `NineRowsGenericFibre` puts a nonzero Laurent
     position polynomial into it. So the 23/21 bound holds vacuously.
  2. Then dim B ≤ 2, since dim B = 3 is dominance.
  3. So trdeg ≤ 3 by (I) and (III).
  
  X88 §4's Hilbert-polynomial argument (state limit 4n + 72) is never needed in Lean, which fits the plan's "no
  Hilbert polynomials".
- **K3 proof lane: a bridge lemma.** The specialization of `universalRow (nineIndex i)` at k equals `chargedRow k i`.
  The tables and derivation rule are the same, so it holds by construction. `NineRowsGenericFibre` part 1 → part 2
  and the use of `VelocityBoundary` in statements 1 and 3 go through it. Rows 9-23 exist in Lean only through M163's
  identities, so C2's future `TStarRows8` needs one more agreement lemma.
- **K5 (proof of `TCore`):** `ThreefoldDominance` with part 2 of `NineRowsGenericFibre` excludes every D-stable
  threefold with rows 0-8 and varying t directly, as result.md says.
