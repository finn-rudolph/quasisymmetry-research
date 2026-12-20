# X316 careful statement review at `ef144ed` · 2026-12-20 07:44 EST

## Important

**All ten declarations are FAITHFUL. No Lean edit is needed.**
- The five bridges are `QS.FillingBand`, `QS.InnerVariation`, `QS.InnerFilling`, `QS.IsodynamicContinuation` and
  `QS.QuasisymmetricMarking`. Their five witnesses are also faithful.
- No definition is new. Every definition the ten files use is frozen and unchanged (I checked the sha256 against the
  register), so its earlier careful review stands.
- I found no error and no use of a junk value. Every difference between the sources, the English statements, the lane
  report and the Lean is harmless or a settled ambiguity, and the lane flagged all but three minor ones.

**My mechanical check is unfinished.** I recommend freezing the ten files only after the orchestrator's cached audit
confirms their build and axioms.
- `swarm/sw lean-pressure X316 check.sh` passed steps 1 (register and hashes) and 2 (forbidden constructs).
- Step 3 (build) stopped at the 900 s timeout. Before that, two unrelated heavy data modules were killed for memory at
  4 GB. The build never reached an X316 module.
- `check.py` skips step 4 (axioms) after any build failure. So no local run under this lane's 4 GB share can pass or
  audit axioms, however long it runs.
- This session's permissions allowed only `check.sh`; a targeted `lake build` was refused. So I did not rerun the
  lane's targeted build, `axioms.lean` or `fit.lean`.
- The lane's own build artifacts are consistent with its report (see "Check").

## What I read

- **Blind phase** (unchanged, [review/back_translation.md](review/back_translation.md), 07:11:45 EST): the rule, the
  blind packet and Mathlib only. The packet is identical to the files at `ef144ed` after comment removal: 20 of 20
  files, by [review/strip_cmp.py](review/strip_cmp.py).
- **Comparison**:
  - `rules/COMMON.md`, `lean/README.md`, `lean-pressure/README.md`;
  - the [brief](BRIEF.md), [result](result.md), [NOTES](NOTES.md), [INBOX](INBOX.md), [fit.lean](fit.lean) and
    [axioms.lean](axioms.lean);
  - P1's plan at `6086734` (`rounds/R25/rigidity_formalization/plan.md`, read with `git show`);
  - the English `lean-pressure/statements/{FillingBand,InnerVariation,InnerFilling,IsodynamicContinuation,QuasisymmetricMarking}.md`;
  - the sources:
    - 45 (`Rigidity.md`, the source of truth), 41 (`AngularRigidity.md`), 01 (`JointBoozerAtlas.md`, setting),
      42 (`PreferredHelicity.md`) and 43 (`ForceFreeProfile.md`, witnesses);
    - facts `df0ad718`, `cb833b77` and `fc0f10e6`;
    - [X186 proof §1](../X186/proof.md), [X186 REVIEW](../X186/REVIEW.md) and [check §1](../X186/review/check.md);
    - [M274 REVIEW](../M274/REVIEW.md), items 4–9;
    - [X162 geometry §1](../X162/geometry.md);
  - the docstring versions of the ten files, the five stubs, the five witness proofs and
    `QS/Proofs/FillingBandExamples.lean`.

## Verdicts

| Declaration | Verdict | Plain reading (checked against the sources) |
|---|---|---|
| `QS.FillingBand` | **FAITHFUL** | A QS filling gives: the equilibrium on U; every joint chart of every leaf is C^∞; (curl B)·∇s = 0 on V; J = (0,c); V is a regular band over J (so p is constant on leaves); every leaf has a joint chart. This is P1 B1 (a)–(d) with its two consequences, and English items 1–4. |
| `QS.FillingBand_witness` | **FAITHFUL** | For every p₀, the varying-pressure field of 41 with p = p₀ − 10s is a QS filling with ∇p ≠ 0 on V. |
| `QS.InnerVariation` | **FAITHFUL** | Hypotheses: an equilibrium with B ≠ 0, a magnetic axis, the flux label of 45, and p constant on every leaf. Conclusion: some attained t₀ such that every leaf with t ≤ t₀ has non-constant \|B\|. This is P1 B2 and 45 conclusion 3, with the wider scope listed below. |
| `QS.InnerVariation_witness` | **FAITHFUL** | The same example satisfies all four hypotheses and has ∇p ≠ 0 off the axis. |
| `QS.InnerFilling` | **FAITHFUL** | Take an attained t₁ such that strength varies on every leaf below t₁. Then Γ ∪ {s < t₁}, with interval J ∩ (−∞, t₁), is an angular filling (41's hypothesis). This is P1 B3 and X186 §1. |
| `QS.InnerFilling_witness` | **FAITHFUL** | The same filling, J = (0,1/4), and every leaf varies, so every t₁ ∈ J qualifies. |
| `QS.IsodynamicContinuation` | **FAITHFUL** | Take a regular band with QS leaves (separate choices, constant profiles allowed), a unit e and any nonempty open D ⊆ I. Rotation invariance of V_D, of B on V_D and of every leaf t ∈ D extends to V, B on V and every leaf t ∈ I. This is P1 B4 and the accepted answer to cb833b77 (X186 REVIEW). |
| `QS.IsodynamicContinuation_witness` | **FAITHFUL** | The resonant band (0,1/4) with D = (1/16,3/16) about the z-axis, and on every leaf a (1,0) primitive chart whose φ-derivative is the rotation field. |
| `QS.QuasisymmetricMarking` | **FAITHFUL** | Take a QS filling with any (o,e,r) satisfying 45 conclusions 1–2. Then 45 conclusion 4 holds on varying leaves and 45 conclusion 5 on constant leaves, with the very predicates of the frozen `QS.Rigidity`. |
| `QS.QuasisymmetricMarking_witness` | **FAITHFUL** | (1) The resonant filling with circle (0, e_z, 1) and full rotation; every leaf varies and has preferred helicity and a preferred phase. (2) There is a rotational QS filling with p = 0 and curl B = μB, μ ≠ 0 on U, μ non-constant on V (43's second example, field divided by 4). |
| Definitions (used: `Space`, `Curves`, `Equilibrium`, `LeafAngles`, `Filling`, `Rotation`, `Marking`, `FillingExamples`, `QuasisymmetricFilling`, `RegularBand`) | **FAITHFUL**, no change | All frozen and unchanged by sha256 (reviews X171, X172, M274). My blind unfolding (§1 of the back-translation) agrees with the English definitions of 45 (filling, Boozer angles, QS on a surface, primitive representations, rotation, windings and preferred marking), 41 (angular filling) and 01 (regular band). |

## Comparison

Each difference below is classified as an error (none), harmless, or a settled ambiguity, and marked flagged or
unflagged by the lane.

**B1 `FillingBand`.** Lean = English = P1 B1.
1. P1 says "the current is tangent to [the surface]". Lean has the scalar equation (curl B)·∇s = 0 on V.
   *Harmless.* This is equivalent, because the chart partials span the tangent plane. Flagged (result B1).
2. English "every system of Boozer angles has smooth lifted inverse" = `∀ X, IsJointChart … X → ContDiff ℝ ∞ X`.
   45 defines Boozer angles as exactly `IsJointChart`. *Harmless.* The "every chart" reading is a settled ambiguity,
   flagged.
3. English item 1 (on U) and Lean's `IsRegularBand V …` (on V) both appear. P1 lists leafwise pressure separately.
   Lean has it once, inside `IsRegularBand.label.pressure`, which the English says "in particular". *Harmless.* Flagged.
4. The mathematics behind items 2–4 is M274 REVIEW items 4, 6 and 7. I re-derived the chart bootstrap, the
   current-tangency identity and J = (0,c) in the blind phase. Nothing is missing.

**B2 `InnerVariation`.** Lean = English = P1 B2.
1. df0ad718 assumes a solid torus filled by nested tori. Lean and the English assume only an open U, the axis, and
   `IsFluxLabel` with leafwise pressure. *Harmless generalisation.* Flagged ("Scope difference").
   - I checked that the two-ray argument (X186 proof l. 15–17, check §1) needs nothing more. The frontier of the compact
     set D_t lies in S_t, because D_t contains a neighbourhood of Γ and s is continuous on the open set V.
   - So short segments from an axis point to points of V meet S_t for small isodynamic t.
   - With H = p + \|B\|²/2, a transverse direction outside ker dH_x exists whenever dH_x ≠ 0, so dH = 0 on Γ.
     Then γ'' = (B·∇)B = ∇H = 0, which is impossible for a closed orbit.
   - The lane's variant (result B2) is correct and avoids curvature.
2. "Every sufficiently small torus" (df0ad718) = "∃ attained t₀, ∀ t ≤ t₀" (45 conclusion 3, Lean). *Harmless.*
   Flagged.

**B3 `InnerFilling`.** Lean = English = P1 B3.
1. The English says "with the fields and label restricted". Lean passes the same total B, p, s.
   `IsAngularFilling` reads them only on U₁ and U₁∖Γ. *Harmless.* Unflagged (trivial).
2. The cut is strict, at an attained t₁. The interval is the literal J ∩ (−∞,t₁), which equals (0,t₁) by B1. In
   41's fields:
   - `inside U₁ Γ s t` = D_t for t < t₁;
   - `s '' (U₁∖Γ)` = J ∩ Iio t₁ holds literally.

   *Settled ambiguity.* Flagged.
3. The new solid-torus proof in the English (normal flow, h(t) = t + (c−t₁)χ(t)) reads correctly to me:
   - the compact bands D_b ∖ int D_{a/2};
   - the flow exists while the label stays in (0,c);
   - the map is the identity near Γ;
   - h is a diffeomorphism (0,t₁) → (0,c).

   This is a statement referee's reading, not a proof review. It is new and internally checked, and P1 marks it as the
   one unproved step. Flagged.

**B4 `IsodynamicContinuation`.** Lean = English = P1 B4.
1. Source cb833b77 (X186 REVIEW) asks for each leaf "constant strength, or a primitive phase in joint Boozer angles".
   Lean asks `IsQuasisymmetricOn` on every leaf, i.e. a chart even on constant leaves, and a smooth profile.
   *Harmless.* This is equivalent on a regular band: the coframe gives joint charts on every leaf (X162 §1, X186 §1),
   and profiles are automatically smooth (45, Primitive representations). Flagged ("45's single surface hypothesis").
2. **My blind point** (leaf invariance for all t ∈ I is asserted, not only symmetry of B) is **resolved by the
   source**. X186 REVIEW's answer says the group "preserves both [field and each given torus] on the whole collar",
   and the mechanism Z = R makes the rotation tangent to every leaf. The initial leaf preservation on D is kept
   explicit, as REVIEW scope item 1 requires. The settled ambiguity "only field preservation" is flagged.
3. The source's collar is "connected". Lean doesn't state it, but V is connected automatically: s is a submersion with
   compact connected fibres over an interval, hence a product (M274 item 7; InnerFilling proof). *Harmless.* Unflagged.
4. Lean's conclusion also has T_v(V) = V. This follows from leaf preservation, and the English states it. *Harmless.*
5. D is any nonempty open subinterval, possibly wholly isodynamic. This is a settled ambiguity, and it matches
   X186 REVIEW ("including when that subinterval is wholly isodynamic"). Flagged.
6. Witness: the English says V = {0 < s < 1/4}, Lean has U∖Γ. These are equal, since s = 0 exactly on Γ. *Harmless.*
   Unflagged.

**B5 `QuasisymmetricMarking`.** Lean = English = P1 B5 = 45 conclusions 4–5.
1. The hypotheses are literally 45 conclusions 1–2, and (o,e,r) is universally quantified. The conclusions are
   literally 45's conjuncts. *Settled ambiguity* (any (o,e,r) versus the one from 41). Flagged.
2. Blind points, all resolved by 45 and 42, which fix the same conventions:
   - W_f (−1,0) is the "positive meridian" (42: the frame (d,−f) at o+rd);
   - Z_{f,d} (0,1) turns in the direction of the field on the core;
   - (b1) uses W_e with one overall sign;
   - (b2) is redundant but stated in 45.
3. The constant branch only needs a preferred chart, the b(θ) clause being automatic. This matches 45 conclusion 5
   ("here a constant one"). Flagged.

**The lane report** describes the Lean accurately. Its counts (360 rows, 139 frozen, 4,339 files, 0 hits) match my
run. Its claims about artifacts are consistent with the traces (below).

## Witnesses

All five are stated as the English says, and the brief allowed proving them. Each tests every hypothesis of its main
statement, jointly:
- **B1 and B2:** a non-constant pressure that is constant on leaves, with ∇p ≠ 0 on V. So leafwise pressure is
  genuinely exercised.
- **B3:** every attained cutoff works.
- **B4:** a proper subinterval D, with closed field lines.
- **B5:** both the vacuum filling and a non-vacuum force-free filling satisfy the hypotheses, and the varying-branch
  conclusions hold for the first.

As flagged by the lane and in 45: no witness has a constant-strength leaf, so the constant branch of B5 and the
isodynamic case of B4 are exercised only through hypotheses. No example of such a filling is known, so I ask for no
change. There is no generated data and no generator to rerun.

## Ambiguities for the user

All are settled by the lane as I recommend:
- **B1, smoothness quantifier.** Some chart versus every chart: keep every chart.
- **B2, scope.** df0ad718's solid torus with nested tori versus the flux label alone: keep the flux label alone (the
  argument above suffices).
- **B3, cut.** Closed D_{t₁} versus a strict sublevel at an attained t₁: keep strict.
- **B4, leaf hypothesis.** The graph's "constant or primitive" versus 45's `IsQuasisymmetricOn`: keep 45's
  (equivalent on a band).
- **B4, conclusion.** The field only versus the field and every leaf: keep both (the source asserts both, and 45
  conclusion 2 needs them).
- **B4, start interval.** A varying start versus any nonempty open D: keep any D (separate-phase proof, X186 REVIEW).
- **B5, circle.** The (o,e,r) of 41 versus any (o,e,r) with 45 conclusions 1–2: keep any.

## Check

The commit `ef144ed` has a clean tracked tree; only `swarm/X316/review/` and sandbox placeholder dotfiles are untracked.
Lean content is unchanged since `54e4984`. I ran:

```sh
SW_MEM_GB=4 swarm/sw lean-pressure X316 check.sh
```

The sandboxed wrapper ran inside a 4096 MB scope on cores 12–15, with `LEAN_NUM_THREADS=2`.

| Step | Result |
|---|---|
| 1. Register and hashes | pass: 360 rows, 139 frozen, 4,339 project files |
| 2. Forbidden constructs | pass: 0 hits |
| 3. Build | `lake build --no-build` of the Mathlib modules: all up to date (7,594 jobs). `lake build`: **stopped at 900 s** at job 7,788 of 8,629. Two modules were killed for memory (exit 137): `QS.Data.ClockDiskInputShape` and `QS.Data.QuarticRigidityJetC32`. No X316 module was reached. **Exit 3, unfinished.** |
| 4. Axioms | not reached; `check.py` skips it after any build failure |

Additional checks:
- The sha256 of all ten draft files matches its `draft X316` row.
- All ten imported `QS/Defs/` files match their frozen rows.
- The blind packet matches the files at `ef144ed`.
- **Lane's artifacts (internal evidence, not an independent build).** In `.lake/build`, the X316 modules were built at
  07:00–07:05, after their sources' last modification, and the sources are unchanged since. Their Lake traces record:
  - no messages for the ten statements, the five witness proofs and `FillingBandExamples`;
  - exactly one `declaration uses sorry` warning in each of the five main stubs (`QS/Proofs/X.lean:5:15`).

**Not done by me:**
- the lane's targeted build and `axioms.lean`, which would show that the witness proofs use only the standard axioms,
  including their dependencies 01 `JointBoozerAtlas.proof` and 42 `PreferredHelicity.proof`;
- `fit.lean`.

I read `fit.lean`; it applies 41, B1–B5 and an explicit B6 hypothesis with matching types, so the interfaces fit.

**Before freezing:** the orchestrator's combined cached audit (`lean-pressure/README.md`, Proof checks 3), or the
lane's reproduction commands in [result.md](result.md#checks-at-54e4984), should confirm:
- the build of the ten statements and five witness proofs;
- standard axioms only for the five witness proofs and `IsAngularFilling.quasisymmetric_of_Ioo`;
- `sorryAx` only from their own stubs for the five main proofs.

## Graph and other lanes

- **B3 / P3:** the solid-torus proof in `statements/InnerFilling.md` is the only new mathematics. It needs a proof
  referee before the graph records B3.
- **B2 / P2:** the statement is wider than df0ad718 (no solid torus, leaves not assumed tori). The γ'' = 0 argument
  covers it. After P2, df0ad718's statement can be widened accordingly.
- **B4 / L1:**
  - D may be wholly isodynamic, so the split must use X186's separate-phase proof, not the short common-line deduction
    (X186 REVIEW, scope item 1).
  - 01's `HasFamilyPhase`/`HasFixedPhaseLine` fail on any band interval containing an isodynamic leaf, so 01
    conclusion 3 is usable only on angular sub-bands.
- **Mechanical rule:** step 3 of `rules/lean/STATEMENT_REFEREE_CAREFUL.md` ("run `lean/check.sh` on the lane's last
  commit") cannot complete for `lean-pressure` within a lane's workstation share. Heavy data modules are rebuilt and
  killed for memory, and axioms are then skipped. `lean-pressure/README.md` assigns the combined audit to the
  orchestrator. The rule could point there, or allow the targeted build and axiom file instead.
