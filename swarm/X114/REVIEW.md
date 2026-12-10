# X114 · light statement review (kinds 9 and 13; designs 10 and 12)

Commit 5c73191 (branch X114). I read the four statements, the three new `QS/Defs/` files, the data headers, both
generators, both test files and `lean/statements/CertBranchRankIrred.md`. I read them beside M165 `n0.tex`
(the branch-points lemma l. 203-229 and the C5 table row l. 481), `swarm/M160/n0/branch9.py` and `common.py`,
`swarm/X89/branch_rank.py` and `generators.py`, and M148 `result.md` (3.6)-(3.7), the θ = 3/2, 4/3 cases and
`fam_bc.sing` C4. I also read the consumers: frozen `NineRowsGenericFibre`, and `ThreefoldDominance` with
X112's `no_threefold_over_position_surface` (branch X112, `sorry`). Probes are in `review/`.

## Verdicts

| Statement | Verdict |
|---|---|
| `QS.CertBranchRankSound` (with `CertBranchRank.lean`, `CertBranchJetAlgebra.lean`) | **FAITHFUL** |
| `QS.CertBranchRank_witness` (data `CertBranchRankU/V`) | **FAITHFUL AFTER EDITS** (E1: documentation only, the proposition is unchanged) |
| `QS.CertLowDegreeIrredSound` (with `CertLowDegreeIrred.lean`) | **FAITHFUL** |
| `QS.CertLowDegreeIrred_witness` (data `CertIrredC4`) | **FAITHFUL** |

### Kind 9

- **Conclusion in the problem's objects.** The conclusion uses `JetRing K e = K[x₀,x₁,x₂]/(x₀,x₁,x₂)^(e+1)`,
  the ideal spanned by the stored jets (M169's `eval`/`mono`, the denominator inverted) and `Module.finrank`.
  None of the checker's functions appear in it. Clauses 1-2 give the rank r over L = Frac ℚ[16 parameters]
  and the quotient dimension C(e+3,3) − r. Clause 3 says the quotient has dimension ≥ C(e+3,3) − r at every
  specialization x : ℕ → K, for every field K of characteristic 0. M165's "Dimensions ≥" uses exactly this
  (l. 211-217: "bounds the rank from above under every specialization"). It needs it over 𝔨 along the radial
  family, with the profiles fixed complex numbers. Clause 3 supplies this. Clauses 1-2 are extra and true.
- **The hypothesis** is only `check c = true`, which the consumer gets from the witness. The modules are
  finite-dimensional, so `finrank` has no junk value 0. `den⁻¹` is not junk: `Jet.valid` requires `0 < den`,
  and K has characteristic 0. Unused parameter slots of `genericPoint` are 0, and `inScope n` makes them
  irrelevant.
- **The checker proves the statement** (my reading; the proof is still `sorry`). Pivot-free columns have one
  relation each, in column order (`head`). Each diagonal is a canonical nonzero polynomial (`inScope`,
  nonempty). Weights sit only on pivots and are `Nodup`. Each relation is checked against every nonempty
  kernel-built row b·f (`productRow`). With e < 256 and deg ≤ e, no packed digit carries. So rank ≤ r over L.
  The r×r minor is recomputed from the numerators. `detLoop`'s invariant det(A₀)F ≡ C makes C ≢ 0 imply
  det ≢ 0, so rank ≥ r. Over L the (r+1)-minors vanish as polynomials in ℚ[params] and specialize, which
  gives clause 3, including at points where a diagonal vanishes.
- **Vacuous data.** None is possible in the X106 sense. The checker builds every entry from the jets.
  Jet terms are canonical (strictly increasing local codes, `inScope` coefficients, no empty coefficient), so
  a polynomial cannot be stored twice with opposite signs. Duplicate weight columns are excluded.
  `review/columns_probe.txt` gives the counts. In every certificate, 9 of the 17 relations (8 of 10 when h
  is adjoined) belong to columns that no row reaches: 1, a, a², s, as, s², s³, s⁴, h (the jets lie in
  (a,h)·m and have no pure-s terms). Their relations are e_j, which is correct and holds trivially. The other
  8 (cert1: 2) carry the content, and `changedSource` shows that they depend on the data.
- **The "eight rows" reading (result.md §9).** This is the source's own text, not an interpretation. M165
  l. 213 says "Multiply the other 8 rows by every monomial that reaches degree ≤ 4 and row-reduce". M160's
  `branch9.py` says "the other eight rows are multiplied out". "35 columns, 8 rows" in the C5 table and in the
  R19 inventory is shorthand for 8 generators. Rank 18 rules out 8 matrix rows. The generator uses
  `branch.original(centre)[:9]` from X89, which is M160's `original` over `SUB = range(9)` line for line:
  row 0 is the η pivot (a rational constant, asserted) and rows 1-8 are the residuals. The reading does not
  change the theorem. The matrix has 80 nonempty rows (8 jets × the 10 multipliers of degree ≤ 2).
- **δ = 1 (needs E1).** The stored jets come from X89's `generators.py`, `own.Field(..., fmpq(1))`, so they
  are taken at δ = 1. M165 §1 (l. 45) fixes δ = 1 by X88's dilation. The 16 parameters are t, c, d, h_F,
  h_FF, h_FFF, h_FFFF, ω_F, ω_G, ℓ_FF, ℓ_FG, ℓ_GG, m_FFF, m_FFG, m_FGG, m_GGG, in that order. The consumer
  quantifies over every `k.dl ≠ 0`. The witness is faithful to C5, which is also at δ = 1. But neither the
  English text, the docstring nor result.md's boundary paragraph says so, and the tie must include the
  dilation. The frozen `Grading.dilationWeight` (dl has weight 3) and `Lib/CertBranchDilation.lean` already
  exist for it.
- **Boundary.** Stated in the English text and in result.md. The full tie list: the δ dilation, the chart
  u = 1 or v = 1 of the covered rows, the rescaling of a, s, η by (tcd)⁴ and of h by (tcd)⁸ with the division
  by the position units (invertible only where tcd ≠ 0), the η elimination modulo (a,s,h)⁵, and the
  parameter order. Specialization commutes with all of these, because the η coefficient is a rational
  constant. One polynomial-identity tie therefore serves every specialization.

### Kind 13

- `Irreducible` in ℚ[X] of `C(1/den) · eval (fun _ => X) num` is what M148 uses (l. 254, 272: "irreducible
  over ℚ"). The checker proves it. Validity, degree 2 or 3 read from the last canonical term, p ∤ lc, p prime
  (needed so that the rational root's denominator is invertible mod p) and no root mod p together exclude a
  rational root u/v: v | lc, so p ∤ v. There are no junk values (`den > 0` is checked). The vacuity
  questions do not apply.
- `review/probe_irred.lean` (exit 0, `probe_irred.txt`) shows by `simp; ring` that the conclusion's
  polynomials are 96X³ − 632X² − 1293X − 288 and 96X² + 104X − 81, so the consumer can rewrite it. The
  controls fail on three different checks: the root 0, the leading coefficient 1056 ≡ 0 mod 11, and degree 4.
  The generator reads the two `factorize` arguments after `"C4:"` in `fam_bc.sing`.

## Exact edits

**E1 (required for the witness; documentation only).**
- `lean/statements/CertBranchRankIrred.md` l. 7: replace "In C5 they are t, c, d and the thirteen profiles."
  with "In C5 they are, in this order, t, c, d, h_F, h_FF, h_FFF, h_FFFF, ω_F, ω_G, ℓ_FF, ℓ_FG, ℓ_GG, m_FFF,
  m_FFG, m_FGG, m_GGG (X88's `own.PROF`), at δ = 1: M165 §1 fixes δ = 1 by X88's dilation, and the stored jets
  are those of the rows at δ = 1."
- Same file, l. 20: replace "The passage from the nine homogenized chart rows to the eight input jets, and the
  closed-fibre lower bound of M165's C4, are separate steps in the branch-points proof." with "The passage
  from the nine homogenized chart rows to the eight input jets (the dilation to δ = 1, the chart, the rescaling
  of a, s, η by (tcd)⁴ and of h by (tcd)⁸ with the division by the position units, and the η elimination
  modulo (a,s,h)⁵), and the closed-fibre rank bound of M165's C4, are separate steps in the branch-points
  proof; this statement covers neither."
- `QS/Statements/CertBranchRank_witness.lean`, docstring first line: "M165 C5, M160 branch9.py." becomes
  "M165 C5 (graph fa81b4a3), M160 branch9.py, at δ = 1, with t, c, d and the thirteen profiles in X88's order
  as the 16 parameters."
- result.md §9, "Boundary of the result": add the dilation to δ = 1 and the parameter order to the tie.

**Optional.** E2: add "graph fa81b4a3" to `CertBranchRankSound`'s docstring and "graph 5d4db2d5" to
`CertLowDegreeIrredSound`'s. E3: have `gen/cert_branch_rank.py` write the 16 parameter names and "δ = 1" into
the data header, then regenerate and update the two sha256 values in the register. E4: pin the source's
numbers in the witness, e.g. `U.cert0.rank = 18 ∧ U.cert1.rank = 25 ∧ U.cert2.rank = 19 ∧ U.cert3.rank = 18`
(the same for V), all provable by `rfl`. Frozen witnesses such as `CertResultant_witness_const` also leave
their numbers in the data, so E4 is optional.

## Ambiguities for the user

1. "8 rows" in C5: eight generators, multiplied out (the lane's reading), or eight matrix rows. Recommend the
   lane's reading. It is M165's own proof text, and rank 18 rules out the other one.
2. δ: keep C5 at δ = 1 and put the dilation into the tie, or recompute C5 with δ symbolic (17 parameters).
   Recommend δ = 1 plus the dilation: it is the source's normalization and the infrastructure exists.
3. Where the boundary sits: soundness about stored jets plus a separate tie, or a checker that performs the
   η elimination on the frozen rows itself. Recommend the current split. The tie can be a small kernel
   certificate: store the η jet φ, then check f₀(a,s,φ,h) ≡ 0 and fᵢ(a,s,φ,h) ≡ unit · jetᵢ modulo (a,s,h)⁵
   with M169 sums. This needs one Lean lemma: K[a,s,η,h]/(f₀, m⁵) ≅ K[a,s,h]/m'⁵ when f₀'s η coefficient is
   a nonzero constant.

## The check

Run as `SW_MEM_GB=4 swarm/sw lean X114 lean/check.sh` at 5c73191: **PASS**, exit 0.
- Register and hashes: 200 rows, 190 frozen, 460 files.
- Forbidden constructs: 0 hits.
- Build: exit 0. 44 declarations use `sorry`; the new ones are the two whole-proof `sorry`s,
  `CertBranchRankSound` and `CertLowDegreeIrredSound`.
- Axioms: 5725 declarations checked, all allowed.
- Status: `CertBranchRank_witness` and `CertLowDegreeIrred_witness` are proved by kernel reduction.

The lane's own run and its reproduction are in `check.txt`.

## Designs (opinion, no verdict)

**Kind 10, mixed mode.**
- Sound in outline. D(tᵠ𝒪) ⊆ tᵠ𝒪 holds when D𝒪 ⊆ 𝒪 and ν(Dt) ≥ ν(t). These two facts must be explicit
  hypotheses of its soundness statement. At X113's places the consumer must supply them; X113 already uses
  logarithmic regularity.
- The windows for Dx, DY, DP and Dt/t should be computed in the kernel from the frozen field (`field k j`),
  not stored. Otherwise the tie is external again, as in kind 9 and X106's E1.
- Error ideals with cofactor identities, unit witnesses, and keeping 𝒪/t𝒪 rather than the residue field are
  right.
- Plausibly sufficient for X113's six lemmas: each is a row congruence modulo tᵏ𝒪 or a mixed ideal. The case
  logic of `bounded_leading_profile` (the h_F = 0 family) stays in Lean.
- Clause G is sound: it reduces to the proved `PlaceLeading` plus polynomial arithmetic. But
  `PlaceLeading` takes Φ over a subring of D-constants, so positions must be coordinates. No named `sorry`
  needs clause G yet; defer it until one does.

**Kind 12.**
- First-exponent charts: sound. A ≠ 0 with M(ρ)A = 0 makes all full-column minors vanish. A cofactor
  combination then gives a nonzero g(ρ) = 0, and every positive rational root must lie in the semigroup.
  ρ is rational because the series is a Puiseux series. Isolating the linear term needs ρ outside the
  semigroup and the lower exponents inside it, which is the consumer's chart hypothesis, as the design says.
  Plausibly sufficient for `CurveNoPoleI`/`III`, together with X99's curve mode for the `*_finite` parts.
- Fan: sound in outline. The sign-split tree covers ℚᵏ, Farkas certificates prune empty cells, and each
  relative interior gets a top-group check. Three additions:
  - the groups' affine orders and face polynomials must be computed in the kernel from the frozen rows;
  - coefficients that depend on the exponent (M158's w(w+2)(w+3)) need rational-root closings checked
    against the cell's inequalities ("no rational exponent in the cell");
  - every coordinate in the rows, beyond (m, d, w), must be a fan variable or be fixed by a proved lemma.

  With these it suffices for `CurvePoleCells`.

## For other lanes and the graph

- **No graph change.** Both soundness proofs are `sorry` and the tie is open. C5 remains as M160 REVIEW 1 has
  it. The inventory's kind 9 note ("upper bounds need stored syzygies of unknown size") is now answered: at
  most 60 parameter terms per chart, and 9 of the 17 relations are trivial.
- **NineRowsGenericFibre's proof:** the tie list above, including δ = 1 and the parameter order.
- **X112:** `Irreducible` is the right interface. For the cubic there is a route without Galois theory. If
  κᵢ = q ∈ ℚ, then xᵢ is a root of 16(32x+41) − qP′(x), which has degree ≤ 2 and is nonzero (look at the x²
  coefficient −288q, and at 512x + 656 when q = 0). This contradicts the degree-3 minimal polynomial.

## Re-check (diff 3f505b6..ca37b1c)

The diff changes only docstrings, the English text and result.md (5 files, +7/−6). No definition or proposition
changed: every changed Lean line is a docstring line. E1 is applied word for word: l. 7 and l. 20 of
`CertBranchRankIrred.md`, the witness docstring and result.md's boundary paragraph. E2 is applied: fa81b4a3 and
5d4db2d5 in the two soundness docstrings. E3 and E4 were optional and were not applied. I did not re-run the
check, since only comments changed; the orchestrator reports that it passes.

Final verdicts: `QS.CertBranchRankSound` FAITHFUL; `QS.CertBranchRank_witness` FAITHFUL; `QS.CertLowDegreeIrredSound`
FAITHFUL; `QS.CertLowDegreeIrred_witness` FAITHFUL.
