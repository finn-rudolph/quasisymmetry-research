# X185 statement referee report · 14 December 2026

**Both statements and the three witnesses are FAITHFUL at `88bbb5f`. No edit is needed before freezing.** The
package check passes. The witness of 40 and the zero-speed witness of 39 are proved. The quartic witness of 39 is
reduced in Lean to the witness of 09, whose proof is still open. Nothing here changes the graph.

Careful review under `rules/lean/STATEMENT_REFEREE_CAREFUL.md`. The blind phase is
[back_translation.md](review/back_translation.md), written from the comment-free packet before I read any source,
English or report. I did not modify it in the comparison phase (sha256 `46e63a77…9599`). I made no commit and
edited no Lean file.

## Verdicts

| File | Declaration | Verdict |
|---|---|---|
| `QS/Statements/CircleRotation.lean` | `QS.CircleRotation` (40) | **FAITHFUL** |
| `QS/Statements/ZeroHessianRotation.lean` | `QS.ZeroHessianRotation` (39) | **FAITHFUL** |
| `QS/Statements/CircleRotation_witness.lean` | `QS.CircleRotation_witness` | **FAITHFUL**, proved, tests the hypotheses |
| `QS/Statements/ZeroHessianRotation_witness.lean` | `QS.ZeroHessianRotation_witness` | **FAITHFUL**, proved, tests the hypotheses |
| `QS/Statements/ZeroHessianRotation_witness_quartic.lean` | `QS.ZeroHessianRotation_witness_quartic` | **FAITHFUL**, tests the hypotheses; not yet proved (waits on the open witness of 09) |
| Definitions | none added by this lane | nothing to judge; see below |

In each case the Lean, the English in `lean-pressure/statements/` and the sources say the same thing, and the blind
reconstruction matched the English clause by clause. No junk value weakens a hypothesis or a conclusion (§6 of the
back-translation).

**Definitions.** The lane adds no definition file. The five targets import 16 definition files, 14 through the two
statements and `FillingExamples` and `RankExamples` through the witnesses. All 16 are frozen FAITHFUL (reviews
X171, X172, X174, X182, X183, X184), and the check confirms their hashes. I unfolded all of them in the blind
phase (§2 of the back-translation) and then compared the unfolding with `AngularRigidity.md`,
`RegularAngularAction.md`, `AxialStrength.md`, `CoreActionExtension.md`, `PrimitiveRanks.md` and
`FormalRotation.md`. I found nothing to add, and the docstrings agree with the code.

I did not re-referee the proofs behind 39 and 40. They are ACCEPTED in X154/REVIEW (verdict 7 and merge items
1–2), X162/REVIEW item 12, X164/REVIEW and X168/REVIEW. I also did not check, step by step, the proof-input audit
in `result.md` ("Why 39 needs no further hypotheses"); that is material for the proof lane. What I checked is that
the Lean hypotheses are the sources' hypotheses.

## Differences between Lean, English and source

No difference is an error. "Flagged" means the lane's `result.md` says it.

### 40 · `CircleRotation`

Sources: companion 40, graph 809fb40f, X162/geometry §5 and REVIEW item 12, X154/REVIEW merge items 1–2,
X164/audit §4.

| Difference | Kind | Flagged |
|---|---|---|
| The tube. Sources: "an actual open tube" (X162 item 12), "a saturated open tube" (companion 40). English: W = Γ ∪ ⋃ S_t over t ∈ D = I ∩ (−∞, t₀), W open, K = n × (x − o) on W. Lean: three conjuncts, `IsOpen (Γ ∪ {x ∈ U∖Γ : s x < t₀})`, equality on Γ, equality on every full level with label in D. | none. The two sets are equal because s maps U∖Γ onto I (`label.image_eq`). By `shrinking` the claim is equivalent to "K = n × (x − o) on some open set between Γ and U". | yes |
| `IsBandInterval I D` and openness of the tube follow from the hypotheses alone (I is an open interval and t₀ ∈ I; `enclosed` and continuity of s). | harmless redundancy. They are the form 35 takes as input, and the English states them too. | yes |
| Orientation. Sources: the rotation "oriented by its value on Γ". Lean: some n ∈ {e, −e}, with e either normal of the given circle. | none. On Γ, K = n × (x − o) and \|n × (x − o)\| = r > 0, so n is unique. Asking for n = e would be false; the witness shows it. | yes |
| Companion 40 describes a case split (a zero-speed interval through 32 and 33; otherwise 36 and 37–39). Lean has no hypothesis on the speed a, on density, on the Hessian rank or on agreement of derivatives. | none. That is the statement: "in every rank", and "Keep this theorem independent of all three circle proofs". | yes |
| The graph continues "hence one rotation preserves B and all specified tori throughout". Lean concludes about K only, on a tube of unspecified width. | harmless: that sentence is 35 and 41. The interface test `fromCircle` derives `IsRotationSymmetry (U \ Γ) ∅ B s I o n` from 40 and 35. | yes |
| X154's round and the main part of X162 assume globally nonconstant pressure. Lean allows any leafwise constant pressure. | harmless: 809fb40f says no pressure hypothesis is required; X162/force_free and X164/audit §4, with its ACCEPTED review, check it. | yes |
| Sources fix one primitive pair in one marking and construct K. Lean has a chart and pair per leaf and takes any (Φ, K, Ψ, A, a, F₀, A₀, Ψ₀) with `HasCoreData`. | harmless, by the plan ("Work on **given** primitive action data"). `HasCoreData` is the conclusion of 05 on the same data. | yes |
| The plan's core package includes the quotient disk. Lean has no `HasCoreProducts` premise. | harmless: 07 supplies the local product from the extended action inside `HasCoreData`. Frozen 36–38 make the same choice. | yes |
| The sources normalize radius and core strength to one. Lean keeps r, F₀, A₀. | harmless (scaling). The hypotheses force A₀ = r√F₀, which `result.md` records. | yes |

### 39 · `ZeroHessianRotation`

Sources: companion 39, graph 809fb40f and b8cd0d0d, X154/zero_hessian (conclusion) and REVIEW verdict 7,
X154/review/flat_audit §6, X168 (orbit, amplitude, rotation §§1–3, REVIEW, review/variants), X164/audit §4.

| Difference | Kind | Flagged |
|---|---|---|
| Formal agreement. Companion 39's sentence is "At a circular core with zero Hessian prove actual rotation". X154 concludes "local rotation at every zero-Hessian core with formal rotation". Lean and English assume agreement of K with e × (x − o) to every order on Γ. | ambiguity 1 below. The lane took X154's cut: zero_hessian.md works "under the single degeneracy assumption ∇²Ψ = 0 on the core, still assuming the setting of the brief, including formal rotation", and its audit opens "The whole argument starts with K − R flat". Companion 39 lists 36 among its inputs, and frozen 37 and 38 have exactly this shape. | yes, as a meaning-changing choice |
| X168's shorter proof starts from a circle, obtains finite-order agreement itself and works at finite differentiability. Lean has smooth data and all orders. | harmless: companion 39 says "Prove the smooth version only". The hypothesis contains every finite order X168 uses. | yes |
| "Zero Hessian". Sources: zero (transverse) Hessian of Ψ on the core. English: transverse rank zero at every x ∈ Γ, equivalently D(∇Ψ)(x) = 0. Lean: `primitiveRank Ψ x = 0` at every x ∈ Γ, the range of the operator D(∇Ψ)(x) on ℝ³ is zero. | none. Ψ is smooth on the open U ⊇ Γ, so the derivative is genuine; the operator is symmetric and kills the tangent, so its rank is the transverse rank. | yes |
| Which normal. The agreement is assumed for the e that names the circle, and the conclusion uses the same e. There is no search over ±e as in 40. | none. Order zero of the hypothesis already fixes the sign. 36 supplies the hypothesis after renaming e := n (second interface test). | yes |
| Conclusion. Lean gives one open W with Γ ⊆ W ⊆ U and K = e × (x − o) on W, not the saturated tube of 40, and nothing about B or the tori. | harmless: this is the source's "local rotation". With `shrinking` it gives the tube form; the rest is 35, 40, 41. | yes |
| Higher jets. Companion: "including nonzero quartic, later and flat cases". Lean has no condition on higher derivatives of Ψ, on the speed, the shear or the current profile. | none. The two witnesses cover a locally constant Ψ and a nonzero quartic of either sign. | yes |
| Pressure, markings, given core data, no `HasCoreProducts`, normalization. | as in 40 | yes |
| As formalized, 40 implies 39: order zero of the hypothesis forces n = e in 40, and the tube of 40 is the W of 39. | harmless. The plan has it the other way in the proofs (40 uses 39 on the dense rank-zero branch). The same holds for frozen 37 and 38. See the note for the proof lanes below. | no |

The first interface test confirms that the hypotheses of 39 feed its stated inputs: from the filling, the core data
and rank zero alone, frozen 03 gives `HasAngularIdentities` and frozen 07 gives `HasRelativeDefectBounds` and
`HasNilpotentProjection` at every core point.

### Witnesses against the English

All three match their witness sections item by item.

- **`CircleRotation_witness`.** For every p₀: the circle as (o, e, r) = (0, −e_z, 1); the two fillings of 41 on the
  same solid, label s = (R² − 1)² + R²z² and interval (0, 1/4); action = rotation about e_z, K = e_z × x, A = 1,
  (F₀, A₀, Ψ₀) = (1, 1, 0); the azimuthal field with p = p₀, Ψ = 0, a = 0; the varying field with p = p₀ − 10s,
  Ψ = −s, a = −1. It instantiates every hypothesis of 40 on common data, once with zero speed on the whole interval
  and once with nonzero speed (Hessian rank 2 there). The supplied normal is opposite to the rotation, so only
  n = −e works and the disjunction is exercised. Proved.
- **`ZeroHessianRotation_witness`.** For every b > 0, p₀, c: field b·e_φ/R, p = p₀, Ψ = c, A = b, a = 0,
  (F₀, A₀, Ψ₀) = (b², b, c), circle (0, e_z, 1), agreement to every order, rank zero. It instantiates all five
  hypotheses of 39 on common data. The scale b tests A₀ = r√F₀ away from F₀ = 1, and c tests the additive constant.
  Proved.
- **`ZeroHessianRotation_witness_quartic`.** For every p₀ and ε = ±1 there are W in R > 0, b > 0 and a smooth v
  with Ψ = εv², B = (K × ∇Ψ + K)/R², p = p₀ − 32v³/3, A = 1, a(t) = 2εt on (0, b), (F₀, A₀, Ψ₀) = (1, 1, 0), the
  same circle, agreement to every order, rank zero, and at each core point a w with D⁴Ψ[w, w, w, w] = 24ε. Its
  filling and core-data clauses are copied from the frozen witness of 09. It tests 39 in the case the companion
  exists for: nonzero speed on every torus, zero Hessian and a nonzero quartic. Not proved: the Lean reduction
  typechecks and is open only through `QS.ZeroHessianMoments_witness`.

In all three K is the rotation field on the whole solid. That cannot be avoided: by 39 and 40 themselves, every
instance of the hypotheses has K equal to the rotation near Γ.

### Points carried from the blind phase

The eleven points of §9 of the back-translation are settled as follows. Points 1–4 and 7–8 are rows of the tables
above. Point 5 (period 2π, A₀ = r√F₀) and point 6 (C^∞ throughout, C¹ charts and axis curve) belong to the frozen
definitions of 41 and 05 and agree with the sources' smooth setting. Point 9 (strength of the standing hypotheses)
is the frozen filling of 41. Point 10 is ambiguity 6 below. Point 11 (definitions in the packet that the targets
do not use) is vocabulary of other companions, for example `DenseNonzeroSpeedNearCore` of 36 and
`HasPrimitiveSignature` of 06; they arrive only because they share files with definitions the targets do use.

## Ambiguities for the user

1. **Formal agreement in 39.** (a) A hypothesis, as encoded, as X154 concludes and as frozen 37 and 38 do.
   (b) Derived from the circle alone, as companion 39's one sentence can be read. Recommendation: (a). Reading (b)
   is 40 restricted to rank zero and would duplicate it.
2. **Every point or one point for the zero Hessian.** Encoded at every point of Γ, as the source says ("∇²Ψ = 0 on
   the core"). The two are equivalent under the other hypotheses (constant rank by 06). Recommendation: keep.
3. **Orientation.** 40 chooses n ∈ {e, −e}; 39 fixes e through its order-zero hypothesis. Recommendation: keep
   both.
4. **Shape of the neighbourhood.** 40: sublevel tube of the label with cutoff t₀ ∈ I. 39: any open W between Γ and
   U. Equivalent by `shrinking`. Recommendation: keep; 40's form is what 35 consumes.
5. **Conclusions name K only.** Invariance of B and of the tori is left to 35 and 41. Recommendation: keep.
6. **"24ε" in the quartic witness.** Because w is free and the form is quartic, the clause says exactly that
   D⁴Ψ(x) takes the sign of ε in some direction; 24 is its value on unit normals when v = (R − 1)² + z² + O(3).
   (a) Keep. (b) Require w to be a unit normal. Recommendation: (a). The English makes the same claim, and the
   frozen witness of 09 carries the precise jet.

## The check

Everything ran at `88bbb5f` on cores 2–3 under the 4096 MB cap of the sandbox scope.

- **Package check.** `SW_CORES=2-3 SW_MEM_GB=4 SW_TIMEOUT=3300 swarm/sw lean-pressure X185 check.sh`: **PASS**,
  exit 0, in 13 minutes. 173 register rows, 131 frozen with hashes intact, 583 project files. 0 forbidden
  constructs. Build exit 0, tests included. 9305 declarations audited: none uses an axiom beyond `propext`,
  `Classical.choice` and `Quot.sound`, apart from `sorryAx` under `QS/Proofs/` and `QS/Lib/` (56 declarations with
  `sorry`). The row counts equal the lane's. Output: [check.txt](review/check.txt).
- **The five statements** lie outside `QS/Proofs/` and `QS/Lib/`, so the passing audit means they use only the
  three standard axioms and no `sorry`.
- **Proof status, from the check's table.**

  | Proof | Status |
  |---|---|
  | `CircleRotation_witness.proof` | proved |
  | `ZeroHessianRotation_witness.proof` | proved |
  | `ZeroHessianRotation_witness_quartic.proof` | open only through `QS.ZeroHessianMoments_witness` |
  | `CircleRotation.proof`, `ZeroHessianRotation.proof` | whole-proof `sorry`, as the brief assigns |
  | inputs 03, 05 with its witness, 06, 07, 08; witnesses of 11, 35, 36, 37, 38 and both of 41 | proved |
  | 32, 33, 34, 35, 36, 37, 38 | frozen statements with `sorry` proofs |
  | `ZeroHessianMoments_witness.proof` (09) | `sorry` |

- **Interface tests.** `QS/Tests/CircleRotationInterfaces.lean` builds: 03 and 07 apply to the input of 39; the n
  of 36 with rank zero from 06 feeds 39, also when the given normal must be reversed; 40 with 35 gives equality on
  every regular level and `IsRotationSymmetry`; 39 applies to both of its witnesses and 40 with 35 to both
  examples. These are conditional applications, not proofs of 39 or 40.
- **Imports.** `python3 lean-pressure/interfaces.py --files`: 44 statements examined, 0 with import problems. 39
  reaches 14 definition files and 40 reaches 11; neither reaches `Data`, `Proofs`, `Tests` or another statement.
  The two lists are in [imports.txt](review/imports.txt).
- **Blind packet.** Regenerated with `check.py blind` for the five targets into a scratch directory: 21 Lean
  files and `FILES.txt`, identical to `review/blind/`.
- **Register and lane diff.** Five rows `draft X185`, each a closed `def … : Prop` with a docstring naming its
  source. `git diff f962d85 88bbb5f` touches 16 files, all the lane's own; no frozen file and nothing under
  `lean/`. The English was committed (41416a7) before the Lean (2e0cc18); e9fe79f then reworded the English only.
- **Witness mathematics.** Besides the hand check in the back-translation I ran
  [witness_check.py](review/witness_check.py) (sympy) through `swarm/sw run`: 75 identities, 0 failures, exit 0
  ([output](review/witness_check.txt)). For the two fields of 40 and the scaled field of 39 it confirms div B = 0,
  curl B × B = ∇p, B·K = A, ∇Ψ = B × K = a∇s, F K = A B + a∇s × B, div K = 0, [K, B] = 0, the core values,
  the curvature, A₀ = r√F₀, and Hessian zero, respectively of rank 2, on the circle. For the quartic witness it
  confirms that with Ψ = εv² and B = (K × ∇Ψ + K)/R² the pointwise clauses hold for every axisymmetric v, that
  force balance with p = p₀ − 32v³/3 is the equation 4q(v²)_qq + (v²)_zz = 16qv in q = R², that the only
  nondegenerate leading form of a solution at the circle is (R − 1)² + z², and that this gives
  D⁴Ψ[w⁴] = 24ε(w_R² + w_z²)². It does not check the solid tori, the leaf tori, the charts or the existence of v.
- **Data.** These statements use no data file, so there was no generator to rerun.

Digests of the files reviewed (sha256), for the freeze:

| File | sha256 |
|---|---|
| `QS/Statements/CircleRotation.lean` | `bb85d127e9131273e9f112c35a7a941fac79ce1b6c996200e32c0f5b5d128cfc` |
| `QS/Statements/CircleRotation_witness.lean` | `42f62a31f3c85beefce4fb23e5514a37b758ff28d19d5ab16babfc50d3c15d94` |
| `QS/Statements/ZeroHessianRotation.lean` | `cffd5ec1a9032bc5f9dd4e6ba485a8eb1a62c531188fc6c4ee33ac7953ab87d0` |
| `QS/Statements/ZeroHessianRotation_witness.lean` | `888edc10385f0315f6f73d89f1a5e4954ffc3cbf86810b810e6a7aee9e5f068e` |
| `QS/Statements/ZeroHessianRotation_witness_quartic.lean` | `6d8e1e390d7b54379478f67a31ef9cc98c26bbe0f731f0dffddb925a07c5b82e` |

## For the graph and other lanes

Nothing changes the graph.

- **Witness of 09.** The quartic witness of 39 depends on `QS.ZeroHessianMoments_witness.proof`. Until that is
  proved there is no machine check that the hypotheses of 39 can be met at nonzero speed. By hand and by the
  script the example satisfies the pointwise equations; existence of v is the accepted control of X154/REVIEW
  item 5 at k = 2, which I did not re-derive. This is no new dependency: the frozen witness of 09 is the same
  open proof.
- **Proof lanes of 39 and 40.** As statements, 40 implies 39. The proof of 39 must therefore not use 40, since the
  proof of 40 uses 39 on the dense rank-zero branch. The plan's rule that 35 is proved without 40 and 41 stands
  beside this.
- **Proof lane of 40.** The first two conjuncts of the conclusion are bookkeeping from the filling. The content is
  the two equalities with one n. On the dense branch the circle must be re-presented with the n of 36
  (`IsAxisCircle.neg`) before 37, 38 or 39 apply, as the second interface test does.
- **Witnesses of 37 and 38.** At this commit the check reports `BinormalTraceRotation_witness.proof` and
  `BinormalKernelRotation_witness.proof` as proved. The caveat in X184/REVIEW about four open chart lemmas no
  longer applies.
