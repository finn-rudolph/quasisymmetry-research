# X172 statement referee report · careful review

2026-12-14 02:07:01 EST (from `date`). Reviewed commit `47742aeb50c8e66afb59fa672deb72c76b21c2df` (last commit
touching `lean-pressure/`: `b618dab`; the later commits change only `swarm/X172/`). Referee: Fable 5.2, cores 8–11,
4 GB.

## Important

**All six statements and all three new definition files are FAITHFUL. No edit is required.** The Lean text says
what companions 01–03, the graph entries [5a3f3149] and [a2d18233], X162/geometry §§1–2 and the three English files
say, with the same hypotheses, quantifiers, domains and signs. I found no junk value that can satisfy a hypothesis
or a conclusion, and no error in any of the three texts.

**The package check passes on my rerun** at this commit (build and axiom audit included; see
[The check](#the-check)). The six new proofs are whole `sorry` stubs, as the brief allows, so **nonvacuity is not
yet checked by Lean**; my hand and exact checks of the witness formulas are below.

Nothing here changes the graph or another lane's work. Four notes for the proof lanes are in
[For the proof lanes](#for-the-proof-lanes).

Order of reading: the blind packet and Mathlib (phase 1, [back_translation.md](review/back_translation.md),
unchanged since, sha256 `2fa6459bd2a68db0…`); then `rules/COMMON.md`, `lean/README.md`, `lean-pressure/README.md`,
the [brief](BRIEF.md), [notes](NOTES.md), [result](result.md), the three English files, the commented originals,
the register, the proof stubs and [the interface tests](../../lean-pressure/QS/Tests/AngularInterfaces.lean); and
the sources: graph [5a3f3149](../../knowledge/graph/5a3f3149.md) and [a2d18233](../../knowledge/graph/a2d18233.md),
the [contract](../../rounds/R24/formalization/README.md), [companions 01–03](../../rounds/R24/formalization/companions.md#from-the-leaves-to-the-core)
and assignment C of the [plan](../../rounds/R24/formalization/implementation.md), X162/geometry §§1–2 and REVIEW,
S6 lines 47–83, Q5 §1, X145/surface §1, X165/fields §§1 and 6, X164/audit and REVIEW, X171/REVIEW and
`statements/AngularRigidity.md`. I did not reread the long inner proofs: this review is about what the statements
say, not whether [5a3f3149] and [a2d18233] are proved.

## Verdicts

### Statements

| Statement | Verdict | Basis |
|---|---|---|
| `QS.JointBoozerAtlas` | **FAITHFUL** | Companion 01 clause for clause: local smooth families, changes `Y(u) = X(Lu + d)` with `L ∈ GL₂(ℤ)`, one `L` and locally smooth `d(t)` for families, one primitive pair up to sign along every family when strength varies on every leaf. |
| `QS.JointBoozerAtlas_witness` | **FAITHFUL** | The English witness: resonant band, family over all of `I`, pairs `(1, m)` for every `m` with one waveform per leaf. |
| `QS.RegularAngularAction` | **FAITHFUL** | Companion 02 and X162 §1: free period-2π action, `K = ε(N∂θ + M∂φ)` in every primitive representation, one sign per family, invariance of `s`, `F`, `B`, volume, `[K, B] = 0`, `div K = 0`, `A = B·K`, `∇Ψ = B × K = a∇s`, `FK = AB + a∇s × B`, `(A, a) ≠ (0, 0)`, reversal. |
| `QS.RegularAngularAction_witness` | **FAITHFUL** | The English witness: poloidal band, `∇p ≠ 0`, rotation with `Ψ = −s`, `A = 0`, `a = −1`. |
| `QS.AngularDefect` | **FAITHFUL** | Companion 03 and X162 §§1–2, formula for formula: `h = λ̄ − λ`, the averaged identity, `ℒ_K α = −h dΨ = −a(s)h ds`, `Bh = 0`, `r_h` with the minus sign, `Kr_h = −h`, `Br_h = 0`, zero means, `α − ᾱ = r_h dΨ`, the three zero-speed conclusions, and the extension to `U` with `h = r_h = 0` on `Γ`. |
| `QS.AngularDefect_witness` | **FAITHFUL** | The English witnesses: both fillings of 41 with rotation, `(Ψ, A, a) = (0, 1, 0)` and `(−s, 1, −1)`, `∇p ≠ 0` off the core, `λ` not constant on any leaf. |

### Definition files

| File | Verdict | Remarks |
|---|---|---|
| `QS/Defs/RegularBand.lean` | **FAITHFUL** | Band = frozen `IsEquilibrium` and `IsRegularLabel` on the same open set. `changeAngles L d u = Lu + d`, rows as written in the English ("acts on column vectors"). `IsUnit L.det` is det = ±1. |
| `QS/Defs/AngularAction.lean` | **FAITHFUL** | `VectorField.lieBracket ℝ K B = DB K − DK B`, the English convention. `HasAngularOrbit` uses `k = ε(N, M)`, which fixes the phase `Mθ − Nφ`. `c(K) = a(s)` is not a field; it follows from `primitive` and `speed` since `∇s ≠ 0`. |
| `QS/Defs/ActionAverage.lean` | **FAITHFUL** | The covector mean contains `DΦ_v(x)w`, as assignment C demands. `-(∫ …)/(2π)` has the same value under either parse of the minus. Identities use the spatial `B·K`, so they make sense on `Γ`. |

## Blind phase against the sources

My blind reconstruction agrees with the English and the sources on every hypothesis and conclusion. The 14 points
I set aside in [back_translation.md §5](review/back_translation.md) resolve as follows.

| Blind point | Resolution |
|---|---|
| 1. `HasJointCharts` looks implied by the band | True, and the sources prove it (X162 §1, S6 line 63). Companion 01 says "with the joint leaf charts"; ambiguity 1. |
| 2. No uniqueness in `RegularAngularAction` | Not claimed by companion 02. The predicate itself fixes `K` up to one global sign (difference 7). |
| 3. `\|B\|` nonconstant on every leaf | Source hypothesis (graph: "nonconstant strength on each torus"); frozen in `LeafAngles`. |
| 4. `(M, N)` is chart-relative | Intended: contract items 6 and 8; the 01 witness exhibits it. |
| 5. Phase `Mθ − Nφ`, direction `ε(N, M)` | Graph and S6 line 63: `K = N∂θ + M∂φ`. |
| 6. Signs and normalisations | All as in X162 §§1–2: `J × B = ∇p`, `dΨ = (B × K)♭ = w_s ds`, `K = AY + w_s Z`, `h = λ̄ − λ`, `r_h = −(1/2π)∫ v h∘Φ_v dv`, `c = ι_B ν_s`. |
| 7. C^∞ data, C¹ single charts | Contract item 5; families smooth as in X162 §1. |
| 8. Label: any open interval, `s` unused on `Γ` | Contract item 4. |
| 9. `B ≠ 0` on the solid; third witness is a band only | Contract item 1; the English says so. |
| 10. The extended action is a hypothesis | Companion 03: "when a smooth free action and primitive are already given on the solid". Its existence is 05. |
| 11. Part 2 concludes only the spatial identities | English: "makes no use of a value of s or a on the axis". |
| 12. Both `AngularDefect` witness cases have `h ≡ 0` | Flagged by the lane. In a filling `h ≡ 0` is forced by 41, so no other witness exists there; ambiguity 4. |
| 13. Pressure may be constant | X164/audit; contract item 1. |
| 14. Three unused project definitions in the packet | They come with the imported frozen files. |

## Differences between source, English and Lean

Each difference is an error, harmless, or an ambiguity. **I found no error.**

| # | Difference | Class | Flagged by the lane |
|---|---|---|---|
| 1 | S6 47–55 and X162 §1 take globally nonconstant pressure and one fixed pair. Lean and English: any pressure constant on leaves, a separate chart, pair and waveform on each leaf. | Harmless: X164/audit, X162 REVIEW link 1, the graph statement. | Yes |
| 2 | The sources work on the punctured solid of a filling. Lean and English: any regular band, no core. | Harmless: demanded by the companions' dependency audit; X162 §1 uses only the band. | Yes |
| 3 | X162 §1 and S6 line 63 construct the joint charts from the closed coframe. 01 assumes one chart on each leaf. | Ambiguity 1. | Yes |
| 4 | X162 §1: the line is "globally constant by connectedness". Lean: one pair along every smooth family on every subinterval; only local families are asserted to exist. | Ambiguity 2. | Yes |
| 5 | English 01, item 2: "Keeping the marking fixes L to the identity." No Lean counterpart. | Harmless: the Lean has no separate notion of marking, and `L` is by construction the map on the ordered angle cycles, so this sentence reads `L`, it claims nothing more. | Partly (result.md gives it as explanation) |
| 6 | Sources: forms `b`, `c` with constant coefficients; `K = N∂θ + M∂φ`. Lean: four constants per chart; `K∘X = DX·ε(N, M)` and `Φ_v∘X = X(· + vε(N, M))` for every primitive representation. | Harmless; same content. | Yes |
| 7 | Companion 02: "A change of sign negates K, A, a and Ψ up to its additive constant." Lean: the reversed data satisfy the predicate for every `C`. No uniqueness clause. | Harmless. `orbit` fixes `K` on each leaf up to sign and continuity makes the sign global, so uniqueness up to reversal and the constant follows from the predicate. The reversal clause is a formal consequence of the first conjunct. | Clause yes; that it is implied, no |
| 8 | Lean 02 lists both finite and infinitesimal invariances, the antiderivative `ψ` with `Ψ = ψ∘s`, and both `∇Ψ = a∇s` and the decomposition. | Harmless redundancy; all true, and companion 02 asks to include them. `orientation` also follows from `action` and `orbit`. | Yes |
| 9 | English 02: `c(K) = a(s)`. Not a Lean field. | Harmless: implied by `primitive` and `speed`. | Yes |
| 10 | Sources write `A` for the leaf profile in the averaged identity. Lean uses the spatial `B·K`. | Harmless: equal on `V` by `pairing`, and needed on `Γ`. | Yes |
| 11 | "`ᾱ` is smooth" vs smooth in `x` for each fixed `w`. | Harmless: equivalent in ℝ³. | Yes |
| 12 | X162 §2 proves the extension through the core. 03 assumes a free action and a primitive on `U`. | Harmless: companion 03 says "already given"; the existence is 05. | Yes |
| 13 | [a2d18233] also has the relative flatness, the profiles `f`, `D₀` and "a nonzero defect requires a rational band"; X162 §2 has `dᾱ = ι_{J+hB}Ω`. Not in 03. | Harmless: outside companion 03 (they belong to 06, 07 and later). | Yes |
| 14 | English: functions on `V`, `U`, `I`. Lean: total functions constrained only there. | Harmless. | Yes |
| 15 | The 01 witness does not state the conclusion for the example; the 02 and 03 witnesses assert the action predicates for explicit data. | Harmless: the plan asks witnesses to exercise the premises. | Yes |

## Ambiguities for the user

1. **Charts in 01.** Assume a joint chart on every leaf (lane; companion 01, contract item 5), or prove their
   existence from the band alone (X162 §1). The second is true and stronger; the hypothesis is redundant.
   Recommend: keep. Every planned user has the charts from `angular`, and the existence can be a later lemma.
2. **How far the phase line is constant.** One pair along each smooth family on each subinterval (lane), or one
   pair for a marking on all of `I` (X162's wording). They agree once a family over all of `I` exists, which 01
   does not assert (companion 01: "local smooth families"). Recommend: keep; 02 does the global gluing.
3. **Uniqueness in 02.** Existence plus the reversal clause (lane), or an added clause that any two such actions
   differ by reversal and a constant in `Ψ`. The predicate already implies it. Recommend: keep.
4. **Witness with a nonzero defect.** None is stated. In a filling none exists (41 gives rotation, hence
   `h = 0`); on a band without a core none is known. Recommend: accept; the plan forbids demanding an impossible
   witness.
5. **Wording of English 01, item 2.** "Keeping the marking fixes L to the identity" stands inside the theorem
   but is a reading of `L`. Recommend: optional, move it to a remark, e.g. "Two charts have the same marking
   exactly when L is the identity, because L is the induced map on the ordered angle cycles." No Lean change.

## Witnesses

Stated: three. Proved: none; all three are whole `sorry` stubs. The brief limits small proofs to elementary checks
of definitions and leaves mathematical proofs to Opus, so this is within the brief.

Do they test the hypotheses? Yes.

- `JointBoozerAtlas_witness` meets all three antecedents of 01 (`IsRegularBand`, `HasJointCharts`,
  `HasAngularLeaves`) on a band of closed-line tori at constant pressure, and shows the strong phenomenon: on one
  leaf every pair `(1, m)` occurs, so the fixed line can only be relative to a family.
- `RegularAngularAction_witness` meets both antecedents of 02 with `∇p ≠ 0` everywhere, and shows the conclusion
  predicate is satisfiable with `A ≡ 0`, the case `no_common_zero` has to allow.
- `AngularDefect_witness` meets the antecedents of part 2 twice. Those of part 1 follow by restriction (the
  compiled `puncturedBand` in the interface tests). The two regimes are `a ≡ 0`, where the `zero_speed` clause
  applies at every point, and `a ≠ 0` with `∇p ≠ 0` and `λ` not a leaf function.
- Not tested: a nonzero defect (ambiguity 4), and a nonzero `N` in a natural chart. All three examples are
  axisymmetric.

My own checks of the examples ("internally checked" in the sense of COMMON.md):

- Exact, sympy: [witness_check.py](review/witness_check.py), [output](review/witness_check.txt), 59 identities,
  all pass. For each of the three fields with its stated `(Ψ, A, a)` and pressure: divergence, force balance,
  `B·∇s = 0`, `B·K = A`, `∇Ψ = B × K = a∇s`, the decomposition, `Ks = KF = 0`, `[K, B] = 0`, `div K = 0`,
  `Q_v B(x) = B(Q_v x)`, `ℒ_K B♭ = 0`, `Kλ = 0`, and the averaged identity. Also `curl B = −10K` and
  `λ = −10/F` for the varying field, the axis orbit `(cos t, sin t, 0)`, the strengths `16t + 1/(1 ± √t)`,
  `16t` and `4t + 4t²`, and result.md's example for the covector mean (integrand 1 with the differential,
  `cos v` without).
- By hand (back-translation §5): `U` is a solid torus, `∇s ≠ 0` off `Γ`, leaves are compact tori, the joint
  charts exist with the coefficients the lane states, and a shear of the chart gives `(1, m)` with the same
  waveform.
- Not checked by me: the chart, compactness and connectedness clauses in Lean, or any clause by a proof.

## The check

`SW_CORES=8-11 SW_MEM_GB=4 swarm/sw lean-pressure X172 check.sh` on the files of `47742ae` (working tree clean
under `lean-pressure/`), exit 0, [output](review/check.txt):

- register: 24 rows, 15 frozen, 47 project files, all frozen hashes intact;
- forbidden constructs: 0 hits;
- build: exit 0, 13 declarations with `sorry`, all whole proofs in `QS/Proofs/` (7 inherited, 6 new);
- axioms: 317 declarations, only `propext`, `Quot.sound`, `Classical.choice`, and `sorryAx` in `QS/Proofs/`;
- result: **PASS**. It agrees with the lane's [check.txt](check.txt).

Also run:

- `check.sh blind` on the six targets again: 16 files, identical to the packet I read blind.
- `python3 lean-pressure/interfaces.py --files`: 7 paper statements, 0 import problems. The closures of 01–03
  hold only `QS.Defs.*` and Mathlib: no proof, data or generator.
- No data file belongs to these statements, so there is no generator to rerun.
- The sandbox hides `~/.elan`; the runner used the toolchain in `lean-pressure/.lake/toolchain`. Unlike the X171
  review, the build and the axiom audit did run here.

sha256 of the nine reviewed draft files, for the freeze:

~~~
0b1e6a9d3b2cb763ce4d8e9778a08cd37cc9177eaad58ef8a7882d49f7115a3a  QS/Defs/RegularBand.lean
6eb2b52aa3149e78825e176b02cb1134f75b9215d4e8fbee529d27ce5d35896e  QS/Defs/AngularAction.lean
1445ccb6456e40c9cbe793afeaf89492d41dde11f12f0a9cd5d841dc960f7991  QS/Defs/ActionAverage.lean
aa91827d765872db3697033336d0a8c252db49de6fc6b319f3d559c4f722d3ac  QS/Statements/JointBoozerAtlas.lean
81481234c874100c70e91919f40088b845459842ec29f1d770f3b2a70b78c39b  QS/Statements/JointBoozerAtlas_witness.lean
1b3cb36a3b60e5f7fca37c8cae2dfd7343f5f0d3c10f7b29ac20556da0801fc0  QS/Statements/RegularAngularAction.lean
9d6e0e9c03312f88212aa9fb9cc600a6a6c3eaaeb88aaabfca19fbc4d604f4a5  QS/Statements/RegularAngularAction_witness.lean
ed8356e830c31f2f49ef1e81c26c507975cf036fd25e482df2bec52da5735316  QS/Statements/AngularDefect.lean
b0b2e38425eed5a2da301cff40f0fec938e1a026078bfb4285f5acefd0b2d51e  QS/Statements/AngularDefect_witness.lean
~~~

## For the proof lanes

These change no statement.

1. The second conjunct of `RegularAngularAction` follows from the first field by field (`ε ↦ −ε`, `ψ ↦ C − ψ`);
   it is an elementary proof, not part of the construction.
2. `IsRegularAngularAction.orientation` follows from `action` and `orbit`: both sides of `K∘X_t = ε_t DX_t(N, M)`
   are continuous in `t` and nonzero, and `D` is connected.
3. The 02 and 03 witnesses are not elementary. Their `orbit` clause quantifies over every primitive representation
   of each leaf, so their proofs need the chart rigidity of 01 (`leaf_change` and the uniqueness of the phase
   line) for the example fields.
4. `zero_speed` needs `HasAngularLeaves` (two different strengths on the leaf) and `no_common_zero`; the
   statement supplies both. Without the nonconstant waveform the clause would be false.

## What I did not do

No Lean proof of any clause. No reading of the inner proofs behind [5a3f3149] and [a2d18233]. No edit of any
file outside `swarm/X172/REVIEW.md` and `swarm/X172/review/`. No commit.
