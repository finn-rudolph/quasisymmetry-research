# X184 statement referee report · 14 December 2026

**All three statements, the new definition file and the three witnesses are FAITHFUL at `177ece8`. No edit is
needed before freezing.** The package check passes. The 36 witness is proved. The 37 and 38 witnesses are not yet
proved in full, because four chart lemmas of M228 are open. Nothing here changes the graph.

Careful review under `rules/lean/STATEMENT_REFEREE_CAREFUL.md`. The blind phase is
[back_translation.md](review/back_translation.md), written from the comment-free packet before I read any source,
English or report; it is unchanged since (sha256 `f27ec974…3dc0`). I made no commit and edited no Lean file.

## Verdicts

| File | Declarations | Verdict |
|---|---|---|
| `QS/Statements/FormalRotation.lean` | `QS.FormalRotation` | **FAITHFUL** |
| `QS/Statements/BinormalTraceRotation.lean` | `QS.BinormalTraceRotation` | **FAITHFUL** |
| `QS/Statements/BinormalKernelRotation.lean` | `QS.BinormalKernelRotation` | **FAITHFUL** |
| `QS/Defs/CoreRotation.lean` | `QS.DenseNonzeroSpeedNearCore`, `MatchesRotationNearCore` | **FAITHFUL** |
| `QS/Statements/FormalRotation_witness.lean` | `QS.FormalRotation_witness` | **FAITHFUL**, proved, tests the hypotheses |
| `QS/Statements/BinormalTraceRotation_witness.lean` | `QS.BinormalTraceRotation_witness` | **FAITHFUL**, tests the hypotheses; the rank-two half is proved, the rank-one half waits on two open chart lemmas |
| `QS/Statements/BinormalKernelRotation_witness.lean` | `QS.BinormalKernelRotation_witness` | **FAITHFUL**, tests the hypotheses; not yet proved (two open chart lemmas) |

In each case the Lean, the English in `lean-pressure/statements/` and the companion's brief say the same thing,
and the blind reconstruction matched the English clause by clause. Every junk value is excluded by a hypothesis
(section 5 of the back-translation). The sixteen imported definition files other than `CoreRotation.lean` are
frozen (reviewed in X171, X172, X174, X182, X183); I unfolded them in the blind phase and found nothing to add.

I did not re-referee the three proofs. They are ACCEPTED in the X154 review (verdict rows 1–3, §§1–3), with X162
and X164 for constant pressure. I did check that the Lean hypotheses supply every input those proofs use (below).

One optional clarification of the English, not needed for faithfulness: `statements/FormalRotation.md` opens with
the X154 sentence that asserts formal agreement for every circular axis, and its theorem then assumes density.
Adding after the quotation "This companion states the dense branch only; the other branch is 32 with 33 inside
40." would stop a reader from taking the quotation as the theorem.

## Differences between Lean, English and source

No difference is an error. "Flagged" means the lane's `result.md` says it.

### 36 · `FormalRotation`

Sources: companion 36, graph 809fb40f, X154/circle (80)–(83), X154/REVIEW §1 and merge item 1 (line 515),
X162/geometry §5, X164/audit §4.

| Difference | Kind | Flagged |
|---|---|---|
| The graph and X154/REVIEW item 1 assert agreement of K to every order for **every** circular axis, and flatness of the defect on the dense branch. Companion 36, the English theorem and Lean assume density for both conclusions. | harmless restriction, and ambiguity 1 below; it is the cut the plan asks for (companion 36: "Assume a circular core and nonzero phase speed on a dense set of nearby leaves"; companion 40 sends the other branch through 32 and 33) | yes, as a meaning-changing branch choice |
| Density. Sources: "dΨ ≠ 0 on a dense set" after excluding "an open interval of zero relative phase speed ... arbitrarily nearby" (circle 31–36); "nonzero-speed leaves are dense in a small tube" (X162 §5). Lean: some t₀ ∈ I such that every nonempty open subinterval of I ∩ (−∞, t₀) contains a t with a(t) ≠ 0. | none. Its negation is exactly "below every cutoff there is an open interval of zero speed", which the first interface test proves. Leaves and space agree because ∇Ψ = a(s)∇s and s is a submersion onto I. | yes |
| Orientation. Sources: the rotation "oriented by K". Lean: one n ∈ {e, −e} for the whole circle, with e either normal of the given circle. | none. Order zero gives K = n × (x − o) on Γ and K ≠ 0 there, so n is unique; this is the ∃! of 08's corollary. | yes |
| "To every order". Source: O_j, vanishing of the transverse Taylor degrees below j, smoothly around the circle. Lean: every ambient Fréchet derivative of K − R, order zero included, at every point of Γ. | none; equivalent for K smooth on the open U ⊇ Γ | yes |
| The defect. Source calls it n; Lean and English call it h = `currentDefect B Φ`, the mean over v ∈ [0, 2π] of λ∘Φ_v minus λ, λ = (curl B · B)/‖B‖². | none | yes |
| The source normalizes radius and core strength to one and reverses B if needed. Lean keeps r, F₀ and A₀ > 0. | harmless (scaling; `result.md` records the speed A₀/√F₀ = r) | yes |
| X154's round assumes globally nonconstant pressure. Lean allows any leafwise constant pressure. | harmless: the graph says "No ... pressure hypothesis ... is required", and X162/force_free item 4 and X164/audit §4 with its ACCEPTED review check it | yes |
| Sources fix one primitive pair in one marking and construct K. Lean has a chart and pair per leaf and takes any (Φ, K, Ψ, A, a, F₀, A₀, Ψ₀) with `HasCoreData`. | harmless, by the plan ("Work on **given** primitive action data"). `HasCoreData` is the conclusion of 05 on the same data, and its `orbit` clause makes K ± the primitive generator on every leaf. | yes |
| The identity (80), Bh = 0, zero K-mean and smoothness of h are not hypotheses. | none. Statement 03, second part, gives `HasAngularIdentities U B p Φ K Ψ` from exactly `IsAngularFilling` and the extended action inside `HasCoreData`. This settles J2 of the back-translation. | yes |

Inputs of circle.md, and where the Lean hypotheses give them: free action of period 2π on U including Γ
(`extended.action`), [K, B] = 0 and div K = 0 on U (`commute`, `solenoidal`), KΨ = 0 and ∇Ψ = B × K
(`extended.primitive`), constant strength and K ∥ B on Γ (`axial`, `generator`), constant-speed orbit covering Γ
(`orbit`, `generator`, `axial.strength_eq`), (80) from 03.

### 37 · `BinormalTraceRotation`

Sources: companion 37, X154/continuation statement and §§1–4, X154/REVIEW §2 and verdict row 2, X164/audit §4.

| Difference | Kind | Flagged |
|---|---|---|
| Display (1) of the source reads "Hess Ψ(L, L) ≠ 0 on Γ". Lean and English ask for one point. | none: the source continues "It is enough to check (1) at one core point", and the accepted verdict row says "at one core point" | yes |
| Source: L = T × N with N the inward normal. Lean uses the circle normal e and the entry e · H_x e, with H_x = D(∇Ψ)(x). | none. With K = e × (x − o) on Γ and A₀ > 0, T × N = e; the entry does not see the sign of e. | yes |
| Agreement to all orders is a hypothesis, for the same e that names the circle. It is not derived from 36, and neither density nor the defect appears. | none: X154's brief and verdicts take flat K − R as input, and continuation.md assumes "No current profile, shear bound, phase arithmetic, analyticity or pressure gradient". 36 supplies the hypothesis after renaming e := n (second interface test). | yes |
| Source adds that the tori and the field are invariant and that equality continues over A ≠ 0. Lean concludes K = R on one open W with Γ ⊆ W ⊆ U. | harmless: the statement sentence is "K = R in a whole neighborhood of Γ"; the rest is 33, 35, 40, 41 | yes |
| No rank or sign guard. | none ("This includes the definite case and the transverse-kernel rank-one case") | yes |
| "Trace" in the name is the proof's trace estimate; the hypothesis is a single Hessian entry. | harmless, name only | no |
| Pressure, markings and given core data. | as in 36 | yes |

Inputs of continuation.md: [K, B] = 0, div K = 0, KF = 0 (`commute`, `solenoidal`, `strength_invariant`);
Kp = KA = DA = 0 (p and B·K are leaf functions, K and B are tangent to the leaves, continuity at Γ); A ≠ 0 near
Γ (`pairing_pos`, `pairing`); c = ∇(p + F/2) = b²κN ≠ 0 on Γ (`axial.pressure_critical`, `axial.gradient_eq`,
`curvature_pos`); least period 2π for the last step (`extended.action`).

### 38 · `BinormalKernelRotation`

Sources: companion 38, X154/rank_one (13)–(17), X154/BRIEF (local question), X154/REVIEW §3 and verdict row 3.

| Difference | Kind | Flagged |
|---|---|---|
| Source: "the transverse Hessian of Ψ has rank one and its kernel is the binormal L". Lean: at every x ∈ Γ, the operator H_x on ℝ³ has rank 1 and H_x e = 0. | none. H_x is symmetric and kills the tangent on the critical circle, so its rank is the transverse rank and the transverse kernel is ℝe. "Every point" is the source's (13), "at every core point", and is what 40 supplies. | yes |
| Sign of the nonzero eigenvalue and the order of the minimum in the null direction are unrestricted. | none ("no assumption on the order of the minimum in the null direction") | yes |
| Agreement to all orders is a hypothesis; conclusion on one open W. | as in 37 | yes |
| Pressure. X164/audit §4 names the continuation, flat and zero-Hessian files, not rank_one.md. | harmless. I read rank_one.md for every use of pressure: dp = 0 on the core, H = p + F/2 with dH = dF/2 ≠ 0 there, LH = KH = 0. No step uses a nonconstant pressure. | yes (the lane cites X164/audit §4) |
| 14 and 15 also speak of a binormal kernel. | none: those prove circularity on the normalized disk; 38 assumes the circle and concerns the physical primitive | yes |

Extra inputs of rank_one.md beyond those of 37: Ψ − Ψ₀ is a function of the label off the core (`radial`), the
small leaves are nested tori around Γ (`enclosed`, `shrinking`, `label`), and the free action has a quotient disk.

### `QS/Defs/CoreRotation.lean`

`DenseNonzeroSpeedNearCore I a` is the density clause above. It is never vacuous inside a filling: I is open, so
I ∩ (−∞, t₀) is a nonempty open interval. `MatchesRotationNearCore U Γ K o e` is "K = e × (x − o) on an open W
with Γ ⊆ W ⊆ U". No width is prescribed. The third interface test shows that with a filling it yields equality on Γ
and on every level below some t₀ ∈ I, which is the form 35 and 40 use.

### Witnesses against the English

All three match their witness sections item by item: data, constants (F₀ = A₀ = 1, Ψ₀ = −C or 0), the labels s²
and s, the speed −1/(2√t), the normal −e_z in 36 and e_z in 37 and 38, the entries −2 and 1, rank one with
H·e_z = 0. The 36 witness is the frozen 05 witness with the circle and the density clause added.

### The three together

The back-translation noted that 37 and 38 leave two cases open: Hessian zero on Γ, and rank two with
e · H_x e = 0 at every point. Neither is a gap in these statements. Statement 06, on the same hypotheses, gives one
rank d ∈ {0, 1, 2} and a semidefinite Hessian, definite on the normal plane when d = 2. So rank two always meets
37, rank one meets 37 or 38, and rank zero is companion 39. `result.md` says this in its handoff.

## Ambiguities for the user

1. **Density in 36.** (a) Both conclusions on the dense branch, as encoded and as companion 36 says. (b) Formal
   agreement of K without density, as the graph's first sentence says. Recommendation: (a). The graph's
   unconditional sentence goes through actual equality (32, 33) on the other branch, which the plan keeps in 40.
2. **One point or every point in 37.** The source displays the condition on Γ and then says one point suffices.
   Recommendation: one point, as encoded; it is the accepted, stronger theorem.
3. **Every point or one point in 38.** The source states it at every core point. Under the other hypotheses the
   two are equivalent (rank is constant by 06, and the Hessian is carried around by the rotation as in 37).
   Recommendation: every point, as encoded.
4. **Which normal in 37 and 38.** The match is assumed for the e that names the circle, with no search over ±e.
   Recommendation: keep; both the circle and the Hessian tests are unchanged under e ↦ −e.
5. **Scalar defect in 36.** h itself is flat, not a·h, the covector or the weighted primitive r_h.
   Recommendation: keep; it is the source's scalar.
6. **Conclusions name K only.** Invariance of B and of the tori is left to 35, 40 and 41.
   Recommendation: keep.

## The check

Everything ran at `177ece8` on cores 2–3 under the 4096 MB cap of the sandbox scope.

- **Package check.** `LEAN_NUM_THREADS=1 SW_CORES=2-3 SW_MEM_GB=4 swarm/sw lean-pressure X184 check.sh`:
  **PASS**, exit 0, in 13 minutes. 168 register rows, 124 frozen with hashes intact, 540 project files. 0 forbidden
  constructs. Build exit 0. 8619 declarations audited: none uses an axiom beyond `propext`, `Classical.choice`
  and `Quot.sound`, apart from `sorryAx` under the 58 declarations with `sorry`. The counts equal the lane's.
  Output: [check.txt](review/check.txt).
- **The seven statements and two definitions** use only the three standard axioms and no `sorry`.
- **Proof status, from the check's table.**

  | Proof | Status |
  |---|---|
  | `FormalRotation_witness.proof` | proved |
  | `BinormalTraceRotation_witness.proof` | open only through `CoreExample.meridian_vertical` and `rotChart_vertical`; the lemmas `definite` (circle, flat match, filling, core data, rank 2, entry −2) and `vertical_entry` (entry 1) are proved |
  | `BinormalKernelRotation_witness.proof` | open only through `CoreExample.meridian_radial` and `rotChart_radial`; the lemma `radial_kernel` (rank 1, H·e_z = 0) is proved |
  | `FormalRotation.proof`, `BinormalTraceRotation.proof`, `BinormalKernelRotation.proof` | whole-proof `sorry`, as the brief assigns |
  | inputs 03, 04, 05 with its witness, 06, 08 | proved |
  | 32, 33, 34, 35 | frozen statements with `sorry` proofs |

- **Interface tests.** `QS/Tests/CoreRotationInterfaces.lean` builds: a failed density clause gives a zero-speed
  band below every cutoff; the n of 36 feeds 37 and 38; `MatchesRotationNearCore` with a filling gives equality
  on Γ and on all levels below some t₀; each statement applies to its witness.
- **Imports.** `python3 lean-pressure/interfaces.py --files`: 42 statements examined, 0 with import problems. 36
  reaches 14 definition files, 37 and 38 reach 13 each, and none reaches `Data`, `Proofs` or `Tests`. The three
  lists are in [imports.txt](review/imports.txt).
- **Blind packet.** Regenerated with `check.py blind` for the six targets: 23 files, identical to
  `review/blind/`.
- **Register and lane diff.** Seven rows `draft X184`, each a closed `def … : Prop` with a docstring naming its
  source. `git diff e4e5696 177ece8` touches 21 files, all the lane's own; no frozen file and nothing under
  `lean/`. The English was committed (26e3329) before the Lean (8faf92f).
- **Witness mathematics.** Besides the hand check in the back-translation I ran
  [witness_check.py](review/witness_check.py) (sympy): 56 identities, 0 failures
  ([output](review/witness_check.txt)). For the three example fields it confirms div B = 0, curl B × B = ∇p,
  B·K = 1, ∇Ψ = B × K, div K = 0, [K, B] = 0, the axis values, the curvature, and the Hessians
  −8e_Re_Rᵀ − 2e_ze_zᵀ, e_ze_zᵀ and e_Re_Rᵀ on the circle. It does not check solid tori, leaf tori or charts.
- **Data.** These statements use no data file, so there was no generator to rerun.

Digests of the files reviewed (sha256), for the freeze:

| File | sha256 |
|---|---|
| `QS/Defs/CoreRotation.lean` | `8f8091e1fbfdc56cbfe0c79a6cb531c1b92de78a082e67c03b7e6e8a737eabc8` |
| `QS/Statements/FormalRotation.lean` | `88e2d30e7e0cb31b69ce1cc8900851ba1bf41d54cddcf72b3a5a4f1dbef6d9c3` |
| `QS/Statements/FormalRotation_witness.lean` | `f126b2033f7b5de1820776e945be51f64088da4001f8d1b499066f8404929b06` |
| `QS/Statements/BinormalTraceRotation.lean` | `1432e297acaee408205ca1fa1c1f164b3dd851c8e0ab5224765812fbde449e0c` |
| `QS/Statements/BinormalTraceRotation_witness.lean` | `3fd44196a8a15642b3acef7c4c97822725a8a66ccee5f35c52e2ac4dd4782641` |
| `QS/Statements/BinormalKernelRotation.lean` | `856217140b3dc5f536b90e1ad8104045bbd9e579ff59932e8795fb8723f68ad5` |
| `QS/Statements/BinormalKernelRotation_witness.lean` | `8b796b3dc55723df7ee780833fb536355d94da4ce944b833324e29588cd34ba6` |

## For the graph and other lanes

Nothing changes the graph.

- **M228.** The 38 witness and the rank-one half of the 37 witness depend on `meridian_vertical`,
  `rotChart_vertical`, `meridian_radial` and `rotChart_radial` in `QS/Proofs/CoreExampleControlsGeo.lean`. Until
  the radial pair is proved, there is no machine check that the hypotheses of 38 can be met. By hand the radial
  example is an equilibrium with the stated Hessian; I did not check its solid torus or its leaf charts. This is
  no new dependency: the frozen 06 witness waits on the same four lemmas.
- **Proof lane of 36.** Smoothness of the defect near Γ comes from 03, second part (`defect_smooth` on U). Without
  it the second conclusion would be weaker than it reads, since `iteratedFDeriv` returns 0 where
  differentiability fails.
- **Planning, optional.** X164/audit §4 says X154's (80) holds "even at zero speed", and 03, whose proof the
  check reports as proved, gives it without density. The proof in circle.md uses density only to obtain (80). So the density hypothesis of 36 looks
  removable, which would simplify 40. I did not referee that; it is a question for the planner, not a defect of
  the statement.
