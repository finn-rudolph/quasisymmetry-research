# X174 statement referee report · careful review

2026-12-14 03:30:15 EST (from `date`). Reviewed commit `9ac9370b6fe879dd61eacf532e509f93cf2fe025` (last commit touching
`lean-pressure/`: `27ff557`; the later commit changes only `swarm/X174/`). Referee: Fable 5.2, cores 0–3, 4 GB.

## Important

**All eight statements and all seven definition files are FAITHFUL. No edit is required.** The Lean text says what
companions 04–07, the graph entries [5a3f3149] and [a2d18233], X162/geometry §§2–3 and the four English files say,
with the same hypotheses, quantifiers, domains and signs. I found no junk value that can satisfy a hypothesis or a
conclusion, and no error in any of the three texts.

**The package check passes on my rerun** at this commit (build and axiom audit included; see
[The check](#the-check)). The eight new proofs are whole `sorry` stubs, as the brief allows, so **nonvacuity is not
yet proved in Lean**. My own exact check of the example fields (296 identities) and a scratch elaboration that
applies each statement to its witness are under [Witnesses](#witnesses).

Nothing here changes the graph or another lane's work. Two facts the user should have in view:

1. No Lean statement in 01–07 says "|M| = 1" literally. The winding number one of [5a3f3149] is expressed by the
   orbit product of 05 (ambiguity 1). The marking itself is left to 42, as the lane says.
2. Following the companions, these parts of the two graph entries are in none of 04–07: the period criterion for a
   definite Hessian, "definite normal pressure Hessian suffices", the leaf profiles `f`, `D₀` on the regular
   interval with their core limits, and "a nonzero defect requires a rational band" (difference 15).

Order of reading: the blind packet and Mathlib (phase 1, [back_translation.md](review/back_translation.md),
unchanged since, sha256 `6f7f548dabee89cf…`); then `rules/COMMON.md`, `lean/README.md`, `lean-pressure/README.md`,
the [brief](BRIEF.md), [notes](NOTES.md), [result](result.md), the four English files, the commented originals, the
register, the proof stubs and [the interface tests](../../lean-pressure/QS/Tests/CoreInterfaces.lean); and the
sources: graph [5a3f3149](../../knowledge/graph/5a3f3149.md), [a2d18233](../../knowledge/graph/a2d18233.md),
[75fd8d98](../../knowledge/graph/75fd8d98.md), [fbde3d73](../../knowledge/graph/fbde3d73.md) and
[59416ee3](../../knowledge/graph/59416ee3.md), the [contract](../../rounds/R24/formalization/README.md),
[companions 04–07](../../rounds/R24/formalization/companions.md#from-the-leaves-to-the-core),
[X162/geometry §§1–6](../X162/geometry.md#2-crossing-the-core) and its REVIEW, Q5 §§1–3, S6 Appendix C (728–797) and
lines 925–984, X164/audit and REVIEW, X165/fields, X157/disk "Physical controls", X172/REVIEW and the English of
41, 02 and 03. I did not reread the long inner proofs: this review is about what the statements say, not whether
[5a3f3149] and [a2d18233] are proved.

## Verdicts

### Statements

| Statement | Verdict | Basis |
|---|---|---|
| `QS.AxialStrength` | **FAITHFUL** | Companion 04 and X162 §2: for every filling and every regular action on `U∖Γ`, on `Γ` one has `F = F₀ > 0`, `p = p₀`, `dp = 0` in all directions, `∇F = 2F₀ DT·T`, and one curved point; and `A(t) ≠ 0` for all `t ∈ I` below some `t* ∈ I`. No sign of `A`, and no value of `K`, `s` or `a` on `Γ`. |
| `QS.AxialStrength_witness` | **FAITHFUL** | The English witness: both fillings of 41 with rotation, `(Ψ, A, a) = (0, 1, 0)` and `(−s, 1, −1)`, `F₀ = 1` for both, `dp ≠ 0` off `Γ` for the second, curvature vector `−x` on `Γ`. |
| `QS.CoreActionExtension` | **FAITHFUL** | Companion 05 and X162 §2: one sign `ε`; `Φ′_v = Φ_{εv}`, `K′ = εK`, `Ψ′ = εΨ` on `U∖Γ`; profiles `εA`, `εa`; the core data (extended action, invariances on all of `U`, 04's data at `F₀`, curvature positive everywhere, `Γ` one orbit, `B·K = A₀ > 0`, `K = (A₀/F₀)B`, `Ψ = Ψ₀`, `dΨ = 0` on `Γ`); and at every core point a product with `A > 0`, `dΨ = A dρ`, `ρ = dρ = 0` on `Γ`, and one turn of `K/A` in least time `2πA`. |
| `QS.CoreActionExtension_witness` | **FAITHFUL** | The English witness: the varying filling with label `s²` on `(0, 1/16)`, rotation by `−v`, `Ψ* = s + C`, `A* = −1`, `a* = 1/(2√t)` unbounded; oriented data with `F₀ = A₀ = 1`, `Ψ₀ = −C`. |
| `QS.PrimitiveRanks` | **FAITHFUL** | Companion 06 and X162 §3: for any core data, in every orbit product at every core point `B/F = q∂_v + Z` with `ι_Z ω = −dΨ`, `Z(0) = 0`, `q(0) = 1/A₀`; the uniform estimates; one `d ∈ {0, 1, 2}` and one sign `σ` on `Γ`; at `d = 0`, `D³Ψ = 0`, six quantities `O(r³)` and identity transverse return; at `d ≠ 0`, `σ(Ψ − Ψ₀)` is a positive regular label off `Γ`, increasing in `s`, and `A`, `p` are smooth functions of it on `[0, δ)`. |
| `QS.PrimitiveRanks_witness` | **FAITHFUL** | The English witnesses: resonant (rank 0), varying with `Ψ = −s` (rank 2), and both S6 controls (rank 1, Hessian the projection on the vertical and on the radial line), each with `F₀ = A₀ = 1`, `Ψ₀ = 0`. |
| `QS.SingularDefectBounds` | **FAITHFUL** | Companion 07, [a2d18233] and X162 §2 "Relative flatness": for any extended action, each zero-speed point off `Γ` is critical of rank at most one; at each critical point of rank at most one, for all `m, n` there are an open `W ⊆ U` containing the whole orbit and `C > 0` with `‖Dᵐh‖ + ‖Dᵐr_h‖ ≤ C‖dΨ‖ⁿ` on `W`, and a product with `q` nowhere zero in which `D(Z/q)(0)² = 0`. |
| `QS.SingularDefectBounds_witness` | **FAITHFUL** | The English witnesses: the resonant filling, where every point of `U` is critical with zero Hessian, and the radial rank-one filling with `dΨ ≠ 0` off `Γ`. |

### Definition files

| File | Verdict | Remarks |
|---|---|---|
| `QS/Defs/AxialData.lean` | **FAITHFUL** | `fieldTangent = B/‖B‖`, `fieldCurvature = DT·T`: the arclength curvature vector of the field line, defined at straight points too. `HasAxialStrength` has exactly the English list. `pressure_eq` follows from `pressure_critical`. |
| `QS/Defs/CoreAction.lean` | **FAITHFUL** | `orbitDisk` is the round unit disk, by the same inequality as the frozen `solidCover`. `IsOrbitProduct` is the English definition clause for clause; the fibres are exactly the `2π` shifts of the longitude. `HasCoreData` is the three English bullets. In `HasCoreProducts` the inverse and the quotient by `A y` stand behind `0 < A y` in the same clause. |
| `QS/Defs/OrbitDisk.lean` | **FAITHFUL** | `boozerField = B/F`. `quotientDensity = F K·(X₁ × X₂)` with `Xᵢ = DX(0, eᵢ)`, the English `j`. `hamiltonian` is `j(Z₁w₂ − Z₂w₁) = −dP(w)`, that is `ι_Z ω = −dP`, consistent with `∇Ψ = B × K`. Only `j ≠ 0` is asked; in my explicit products `j < 0` and the identity holds. |
| `QS/Defs/NormalJets.lean` | **FAITHFUL** | `primitiveHessian = D(∇Ψ)`. `primitiveRank` is the rank of the full operator; at a critical point `HK = 0` and `H` is symmetric, so it is the transverse rank. `HasPrimitiveSignature` has one `d` and one `σ` for all of `Γ`. `HasIdentityTransverseReturn` is the variational equation over one least period with return modulo `B`. |
| `QS/Defs/RankEstimates.lean` | **FAITHFUL** | `magneticDerivative B f = df(B)`. `HasCoreEstimates`: one `t₀` and one `C`; the differential bounds on all of `D_{t₀}`, zeros of `a` included; the secant bound only on leaves with `a(t) ≠ 0`. `HasZeroRankData`: `A > 0` and six terms bounded by `C·dist(x, Γ)³`. `HasSignedLabel`: profiles on `Set.Ico 0 δ`, so smooth from the right at `0`. |
| `QS/Defs/RankExamples.lean` | **FAITHFUL** | `Ψ_v`, `Ψ_r` and `B = (K × ∇Ψ + K)/R²` are S6 lines 972–980 term for term. All numerals are real (`#print` with `pp.numericTypes`). `Real.log` and the inverse stand behind `0 < q` on `W`. `HasRankOneFilling` asks for some solid and some `b > 0`, as the English does. |
| `QS/Defs/SingularOrbit.lean` | **FAITHFUL** | `HasRelativeDefectBounds`: `∀ m n, ∃ W, ∃ C`, with `W` open in `U` and containing the whole orbit; `‖dΨ‖ ^ 0 = 1`, as the English says. `HasNilpotentProjection`: `(q z)⁻¹` stands behind `q ≠ 0` on the disk. |

Junk values: the table in [back_translation.md §4](review/back_translation.md) stands after the comparison. Every
derivative is taken where the function is smooth on an open set, every inverse stands behind a positivity or
nonvanishing clause, and `s`, `A`, `a` are never evaluated where they are unconstrained.

## Blind phase against the sources

My blind reconstruction agrees with the English and the sources on every hypothesis and conclusion. The 13 points
I set aside in [back_translation.md §6](review/back_translation.md) resolve as follows.

| Blind point | Resolution |
|---|---|
| 1. Curvature nonzero somewhere in 04, everywhere in 05 | As the sources have it. X162 §2 gets one curved point before the extension ("zero curvature everywhere, impossible") and all points after it ("giving κ > 0 throughout"). Companion 04: "at curved points"; companion 05: "strictly positive curvature everywhere". |
| 2. 04 gives `A(t) ≠ 0` below a threshold, without sign | Companion 04: "A nonzero on sufficiently small leaves". The sign is fixed in 05 ("Orient K so M = 1, A > 0 near Γ"). `I` is a nonempty open interval, so the clause is not empty. |
| 3. Free action of period exactly `2π`, on `Γ` too | Graph: "K and Ψ extend smoothly, K freely". X162 §2: "K = AV is a smooth free action there". The predicate is X172's frozen `IsExtendedAngularAction`. |
| 4. `Ψ′ = εΨ` exactly; profiles `εA`, `εa`; no limits of `A`, `a` | X162 §2: "after matching one additive constant" (ambiguity 2). Companion 05: "Avoid assuming the supplied charts have any core limit". |
| 5. One product and one `ρ` per core point; least period `2πA` | X162 §2: "A local product follows by flowing a small transverse section around the free orbit"; "its least period is 2π\|A\|". The trajectory clause is implied by the rest (difference 6). |
| 6. 06 projects in every product; `q(0) = 1/A₀`; conventions | X162 §3: `ω` induced by `ι_K(FΩ)` and `ι_{U_d}ω = −dΨ` on the quotient disk, which is a statement about any section. X162 §4: `q(0) = 1/A₀ > 0`. |
| 7. One `t₀`, one `C`; secant bound only where `a ≠ 0` | Graph [5a3f3149], last sentences; Q5 §2c; X162 §3 ("On `w_s ≠ 0`, the secant slope…"). |
| 8. Trichotomy; exponent 3 and six terms at rank 0; profiles at rank ≠ 0 | X162 §3: "The only possibilities are rank zero, rank one and definite"; `dΨ, dp, dA, G, Bλ = O₃` and `Y − K/A = O₃`; "makes A, p smooth functions of H at this endpoint". |
| 9. 07 assumes only the extended action; all `x ∈ U`; `W`, `C` depend on `(m, n)` | Companion 07: "Uses 03". X162 §2: "This includes phase-speed zeros on regular tori"; "one common neighborhood … for each target (a, m)". |
| 10. C^∞ data, C¹ leaf charts and axis | Contract item 5. |
| 11. What the filling asks | The frozen `IsAngularFilling` of 41; contract items 1, 4 and 6. |
| 12. The regular action is a 19-field hypothesis | It is exactly the frozen conclusion of 02. The compiled interface test feeds 02's output into 04 and 05, so the hypothesis is the one the users have. |
| 13. All witnesses are axisymmetric with `h ≡ 0` | Forced: by 41 every angular filling is rotationally symmetric, so no witness with a nonzero defect exists (ambiguity 5). |

## Differences between source, English and Lean

Each difference is an error, harmless, or an ambiguity. **I found no error.** English and Lean agree clause for
clause; all differences below are between these two and the sources.

| # | Difference | Class | Flagged by the lane |
|---|---|---|---|
| 1 | Companion 04: `∇F = 2FκN_f` "at curved points". Lean and English: `∇F = 2F₀ DT·T` at every point of `Γ`. | Harmless. At a straight point it reads `∇F = 0`, which holds: `∇(F/2) = (B·∇)B − J × B`, `J × B = ∇p = 0` on `Γ`, and `F` is constant along `Γ`. | Yes |
| 2 | Companion 04 lists `dp = 0`. Lean and English add `p = p₀` on `Γ`. | Harmless; it follows. | No (it is in the English) |
| 3 | Graph: "\|M\| = 1 in the linking marking". Lean and English: no marking; an orbit product in which each orbit closes after one turn of the longitude, with `Γ` one orbit. | Ambiguity 1. | Yes |
| 4 | Graph: `A₀ ≠ 0`. Lean, English, companion 05: `A₀ > 0` after the sign `ε`. | Harmless; the same content. | Yes |
| 5 | X162 §2: `Ψ` "after matching one additive constant". Lean and English: `Ψ′ = εΨ` exactly on `U∖Γ`. | Ambiguity 2. | Yes |
| 6 | Lean 05 lists, for each point of the product, the trajectory `t ↦ Φ_{t/A(y)}y`, its velocity `K/A`, its return at `2πA(y)` and minimality; also `Γ ⊆ W`. | Harmless redundancy. All follow from the product, freeness, `orbit` and invariance of `B·K`; the English states them. | Partly (the clause yes; that it is implied, no) |
| 7 | X162 §3 speaks of "the quotient disk" and one section. Lean and English 06: every orbit product at every core point, for any core data. | Ambiguity 3. | Yes |
| 8 | X162 §3: secant slope between opposite intersections with a normal line. Lean and English: any two points of a small leaf with `a(t) ≠ 0`, undivided. | Harmless. The slope is the leaf constant `−A p_Ψ`, so the two forms are equivalent given the differential bound and 03's averaged identity. | Yes |
| 9 | X162 §3: `A`, `p` smooth functions of `H = (Ψ − Ψ₀)/A₀`. Lean and English: of `u = σ(Ψ − Ψ₀)`. | Harmless: `u = σA₀H`. | Yes |
| 10 | Companion 06 lists five `O(r³)` quantities. Lean and English add `B/F − K/A` and `A > 0` on the neighbourhood, and use the distance to `Γ`. | Harmless: X162 §3 has "`Y − K/A = O₃`"; `B/F − K/A = −(∇Ψ × B)/(AF)`. | Yes |
| 11 | X162 §3 says only "identity linear transverse return". Lean and English spell it out: for every least-period magnetic parametrization and every initial vector a solution of `ξ′ = DB(γ)ξ` returns modulo `B`. | Harmless: linear uniqueness makes it the linearized flow; "transverse" is the quotient by `B`. | Yes |
| 12 | Companion 07: "Uses 03". Lean and English: any extended action, either orientation; no core data. | Ambiguity 4. | Yes |
| 13 | X162 §2 remarks that zero-speed points are critical of rank at most one. Lean and English make it the first conclusion of 07. | Harmless: immediate from `∇Ψ = a(s)∇s`, and what users need to apply the second half. | Yes |
| 14 | Companion 07 lists the Hamiltonian product and the nilpotent linearization as steps. Lean and English make them a conclusion. | Harmless: true (zero trace and determinant), and the lane names 12 and 15 as users of the product. | Yes |
| 15 | [5a3f3149] also has the period criterion for definiteness, "definite normal pressure Hessian suffices" and slow-phase flatness of `ℒ_K B♭`. [a2d18233] also has the profiles `f`, `D₀` with core limits and "a nonzero defect requires a rational band". Not in 04–07. | Harmless for this lane: companions 04–07 do not list them. Slow-phase flatness, read as the case of rank at most one, follows from 03 and 07. The profiles at rank ≥ 1 are the derivatives of the endpoint profiles of 06. The rest has no statement in 01–07. | Yes ("outside 04–07") |
| 16 | English: functions on `V`, `U`, `I`. Lean: total functions constrained only there. | Harmless. | Yes |
| 17 | English 05: "each orbit winds once along the core oriented by B"; English 06: "the same tori are its full levels". No separate Lean clause. | Harmless: remarks that follow from the stated clauses. | Yes |
| 18 | The 04 and 05 witnesses assert the conclusion's data for the example. The 06 and 07 witnesses assert the hypotheses, ranks, Hessians and regularity off `Γ`, not the estimates. | Ambiguity 6. | Yes |

## Ambiguities for the user

1. **Winding one in 05.** An orbit product at each core point (lane; companion 05: "a local product by an orbit
   and a section"), or a clause that the integer `M` of charts marked by a longitude is `±1` (graph wording).
   Recommend: keep. The supplied charts have no core limit to mark, and the marking is 42's subject.
2. **Constant of `Ψ` in 05.** `Ψ′ = εΨ` exactly on `U∖Γ` (lane), or equality up to an additive constant (X162).
   Same content, since the given `Ψ` already carries its constant. Recommend: keep; `Ψ₀` then absorbs it.
3. **Products in 06.** The projection in every orbit product at every core point (lane), or in one. The first is
   true by the invariances in the core data alone and lets 07's product be used directly. Recommend: keep.
4. **Scope of 07.** Any extended action in either orientation (lane), or only the oriented core data of 05. The
   first covers zero-speed tori away from the core and is what companion 07 lists as input. Recommend: keep.
5. **Witness with a nonzero defect.** None is stated, and none exists in a filling (41 gives rotation, hence
   `h = r_h = 0`). So in the examples the bound of 07 holds with left side zero. Recommend: accept; the plan
   forbids demanding an impossible witness.
6. **Conclusions in the 06 and 07 witnesses.** Leave them to the theorems (lane), or add for instance
   `HasZeroRankData` for the resonant field. Recommend: keep; my scratch file derives them from statement and
   witness, and the plan asks witnesses to exercise the premises.

## Witnesses

Stated: four. Proved: none; all four are whole `sorry` stubs. The brief limits small proofs to elementary checks of
definitions and leaves mathematical proofs to Opus, so this is within the brief.

Do they test the hypotheses? Yes.

- `AxialStrength_witness` meets both antecedents of 04 twice: `a ≡ 0` at constant pressure, and `a ≡ −1` with
  `dp ≠ 0` off `Γ`. It also states the first conclusion with `F₀ = 1` for both fields.
- `CoreActionExtension_witness` meets both antecedents of 05 with an input that needs `ε = −1`, a label whose
  speed profile is unbounded at the inner end, and an arbitrary constant in `Ψ`. Its last two clauses are the
  conclusion of 05 for this input.
- `PrimitiveRanks_witness` meets the antecedents of 06 in every rank: 0, 2, and 1 with either direction of the
  kernel. Both signs occur: `σ = −1` for `Ψ = −s`, `σ = 1` for the rank-one fields.
- `SingularDefectBounds_witness` meets the antecedents of 07 and of both its halves: zero speed at every regular
  point (first half), every point critical of rank 0, and a rank-one core with regular points arbitrarily close.
- Not tested: a nonzero defect (ambiguity 5) and a non-axisymmetric filling; neither exists by 41.

My own checks of the examples ("internally checked" in the sense of COMMON.md):

- Exact, sympy, Cartesian, from the Lean definitions: [witness_check.py](review/witness_check.py),
  [output](review/witness_check.txt), 296 identities, all pass. For each of the four fields with its stated
  `(Ψ, A, a)`, label and pressure: divergence, force balance, the stated curl, `B·∇s = 0`, `B·K = A`,
  `∇Ψ = B × K = a∇s`, the decomposition, `Ks = KF = 0`, `[K, B] = 0`, `div K = 0`, `Q_v B(x) = B(Q_v x)`; on `Γ`:
  the orbit `(cos t, sin t, 0)`, `F = 1`, curvature vector `−x`, `∇F = 2DT·T`, `dp = 0`, `K = B`, `Ψ = Ψ₀`,
  `dΨ = 0`, and the Hessians `0`, `−(8P_R + 2P_z)`, `P_z`, `P_R`; `Kλ = 0`, `d(B·K) = 0` and `Bλ` against `BF`;
  and in the product `X(v, z) = Q_v(1 + cz₁, 0, cz₂)` the projection `(q, Z)`, the density `j`, the Hamiltonian
  equation and `q(0) = 1 = 1/A₀`, `Z(0) = 0`. For the resonant field also the six rank-zero terms (all zero) and
  the variational solution, which returns with `ξ(2π) − w = −4πw₁B(γ(0))`. For 05: the reversed and relabeled
  data and the strengths `16t + 1/(1 ± √t)`. This shares nothing with the lane's cylindrical check.
- The lane's [check_examples.py](check_examples.py) rerun: 131 identities, output identical to
  [examples.txt](examples.txt).
- Lean, without proofs: [scratch file](review/scratch.lean.txt), [output](review/scratch.txt), exit 0. With the
  statement and the witness as hypotheses, 04 gives the axial data for both fields and `F₀ = 1`; the data in the
  05 witness are an instance of 05's conclusion with `ε = −1`; 06 forces `d = 0`, `2`, `1` in the three kinds of
  example and yields the rank-zero data, the signed label with the strict sign, and the signed label; 07 applies
  at every point of `U` for the resonant field and on the rank-one core. So the witnesses fit the statements.
- By hand: the filling clauses for the rank-one fields (`Γ` is an isolated strict minimum of `Ψ` without other
  critical points nearby, strength nonconstant on small leaves, Boozer charts with `(M, N) = (1, 0)`), and that
  the secant bound follows from the differential bound and the averaged identity.
- Not checked by me: the chart, compactness and connectedness clauses in Lean, or any clause by a proof.

## The check

`SW_CORES=0-3 SW_MEM_GB=4 swarm/sw lean-pressure X174 check.sh` on the files of `9ac9370` (tracked tree clean),
exit 0, [output](review/check.txt):

- register: 59 rows, 24 frozen, 99 project files, all frozen hashes intact;
- forbidden constructs: 0 hits;
- build: exit 0, 21 declarations with `sorry`, all whole proofs in `QS/Proofs/` (13 inherited, 8 new);
- axioms: 1038 declarations, only `propext`, `Quot.sound`, `Classical.choice`, and `sorryAx` in `QS/Proofs/`;
- 9 notes "state review, but no file" for rows of X173 (Frenet, MagneticTime, Moments and three statements with
  witnesses). They were in the register before this lane and no file of this lane imports them;
- result: **PASS**. Apart from the scope name in the runner's first line and my appended exit line, the output is
  identical to the lane's [check.txt](check.txt).

Also run:

- `check.sh blind` on the eight targets again: 25 files, identical to the packet I read blind.
- `python3 lean-pressure/interfaces.py --files`: 11 paper statements, 0 import problems; identical to the lane's
  [interfaces.txt](interfaces.txt).
- No data file belongs to these statements, so there is no generator to rerun.
- The build was cached from the lane's run, so the check took about 30 seconds. The sandbox has no systemd user
  scope; the runner's cap of 4096 MB applied.

sha256 of the fifteen reviewed draft files, for the freeze:

~~~
0baf7981f732f3f5f2241c455d51c84c4d97b730dff930b52d57cf94e2043ad5  QS/Defs/AxialData.lean
8f9dc840bc5feb0ff11ad29168913f260970a7f4e2d9f8b8d33dda961eb59313  QS/Defs/CoreAction.lean
435de66cd4073bcba4fd9d4306d0cf9d69c3a22b23cb85925dce85d61ba149cb  QS/Defs/OrbitDisk.lean
f351aaf402dfb7fbd50790c86eb48b4fe019122215f9e92268cbe19a7ed71bc8  QS/Defs/NormalJets.lean
f6cda9f77da55162a4d99eb245d9906f70228308a48096333b78ca5c63b76279  QS/Defs/RankEstimates.lean
f8c7d37f7e69003a00e6cd131b5aaafbaf21a7111a27ce99188cfae5de691850  QS/Defs/RankExamples.lean
b5a93d45ccacb15344611a367004b5f6ce9cf831ebf87cc2024f9bd81f6fc61f  QS/Defs/SingularOrbit.lean
911a3ef92d27b32293d3fd038bdcf06fa9c2b670541ad35b550f43affc5fe6cd  QS/Statements/AxialStrength.lean
3ac0c3a53fc1604ef073c0b8fbaee266786d5c946b76a87fc657e405595ab0f1  QS/Statements/AxialStrength_witness.lean
19bee282faa6ad15c109ceacfc4b511a509385c47e0cb3b92cce1da05334695a  QS/Statements/CoreActionExtension.lean
81d1b7f457b7e864ab72ae32bab6955f79671de34f4b84089ffa4630bdfb49dc  QS/Statements/CoreActionExtension_witness.lean
35c3ed21c4b9c41d3189bab63f56044e5da10da2fee2dc3e17225810f7fb001c  QS/Statements/PrimitiveRanks.lean
ae2706c0283a3ed448723af620b5b6a249266d570662fcf10311e8c34ee015e9  QS/Statements/PrimitiveRanks_witness.lean
df128993895d86b4257f02feaf49bbf11ed0024d42252a656a510998b6e87cdc  QS/Statements/SingularDefectBounds.lean
fb0a87c615d07181b1d30fcf932291ac20c8dc13560d55d11cd90ddb0957416f  QS/Statements/SingularDefectBounds_witness.lean
~~~

## For the proof lanes

These change no statement.

1. In `HasAxialStrength`, `pressure_eq` follows from `pressure_critical`, and `gradient_eq` at straight points from
   force balance (difference 1). `curved` is the only use of closedness.
2. In `HasCoreProducts` the last clause (trajectory, return at `2πA(y)`, minimality) and `Γ ⊆ W` follow from
   `IsOrbitProduct`, freeness, `orbit` and invariance of `B·K`. They are elementary, not part of the extension.
3. The projection clause of 06 needs only the invariances in `HasCoreData`: `(q, Z) = DX⁻¹(B/F)` is independent of
   `v`, `j = F det DX`, and `K = (A₀/F₀)B` on `Γ` gives `Z(0) = 0`, `q(0) = 1/A₀`. The secant bound follows from
   the differential bound and 03's averaged identity. In `HasPrimitiveSignature`, `symmetric` and `tangent` are
   automatic at critical points; in `HasSignedLabel`, `0 < σ a` follows from the other clauses.
4. In 07, `IsExtendedAngularAction` lists the invariances of `F`, `B` and volume only on `U∖Γ`. The product at a
   core point needs them on `Γ`; they follow by continuity since `U∖Γ` is dense in `U`. `Z(0) = 0` needs only
   criticality: `B × K = 0` and `K ≠ 0`. The first half of 07 needs `a` smooth on `I`, which `speed` and
   `∇s ≠ 0` give.
5. For each `(m, n)` the neighbourhood in 07 may depend on both, as in X162 ("one common neighborhood … for each
   target"). A user who wants one neighbourhood for finitely many pairs intersects.
6. The witnesses are not elementary. As in X172's note 3, every `orbit` clause quantifies over all primitive
   representations of each leaf and needs the chart rigidity of 01 for the example fields. `HasRankOneFilling`
   also needs the solid `W`: nested compact levels of `Ψ_v`, `Ψ_r` near `Γ`, by the square-root change of
   variable of S6 lines 972–980.

## What I did not do

No Lean proof of any clause. No reading of the inner proofs behind [5a3f3149] and [a2d18233]. No edit of any Lean
file or of the blind reconstruction, and no file written outside `swarm/X174/REVIEW.md`, `swarm/X174/review/` and
the ignored `lean-pressure/scratch/`. No commit.
