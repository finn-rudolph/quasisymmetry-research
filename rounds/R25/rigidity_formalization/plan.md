# Plan for the formalization of `QS.Rigidity` (planner P1, 20 Dec)

Sources read: [Rigidity.md](../../../lean-pressure/statements/Rigidity.md), the Lean files
`QS/Statements/Rigidity.lean`, `QS/Defs/QuasisymmetricFilling.lean`, `QS/Defs/Filling.lean`,
[M274 REVIEW](../../../swarm/M274/REVIEW.md), [X186 proof](../../../swarm/X186/proof.md),
[result](../../../swarm/X186/result.md) and [REVIEW](../../../swarm/X186/REVIEW.md), facts `df0ad718`,
`cb833b77` and `fc0f10e6`, the assemblies `QS/Proofs/AngularAssembly.lean`, `PressureRigidity.lean` and
`ProfileForceFreeAssembly.lean`, [M273 cost map](../../../swarm/M273/cost_map.md) §1 and §4, and X313's
result, route, endings and REVIEW.

**Verified** below means I read it in a reviewed file or in Lean source. **Inferred** means my own reading,
not checked by a referee or a build.

## 1. Question 2: how `QS.Rigidity` splits

**No, it does not split into `QS.PressureRigidity` plus other parts. It is more involved.** The proof
applies 41 (`QS.AngularRigidity`) to an inner sub-filling and then adds six bridges. One bridge, the
continuation across surfaces of constant strength (`cb833b77`), is a large new formalization of analysis.
The other five are small or medium.

Why 44 is not the top-level piece:

- **Verified.** 44 needs a nonconstant primitive phase on every surface (`IsAngularFilling.angular`). A
  quasisymmetric filling may have surfaces of constant strength anywhere outside an inner interval.
  So 44 applies only to the inner sub-filling. X186 applies 9bf982ee there, not to the whole filling
  ([proof §1](../../../swarm/X186/proof.md#1-statement-and-reduction-to-a-regular-torus); M274 REVIEW, "5 and 8").
- **Verified.** On that sub-filling only 41's two conjuncts, the circle and the rotation, are used. 44's
  helicity and force-free conjuncts cover only the inner surfaces, and conclusions 4 and 6 need them on
  every surface. 44 is 41 ∧ 42 ∧ 43 (`PressureRigidity_of`), and 42 and 43 are cheap (M273 §4: home own
  time 8 s and 4 s). So using 44 in place of 41 costs nothing and gains nothing. Use 41.
- **Verified** (M274 REVIEW, item 9). The implication runs the other way: `QS.Rigidity` ⇒ 44 by relabeling.
  No Lean comparison is needed for R25.

The proof of `QS.Rigidity` (X186 proof §1, with the pressure step of M274 REVIEW). Write $V=U\setminus\Gamma$
and $J=s(V)$:

1. **B1.** The filling is a regular band with leafwise pressure. Every chart is smooth and $J=(0,c)$.
2. **B2.** Two rays at the axis give some $t_0$ below which every surface varies. This is conclusion 3.
3. **B3.** The axis together with the surfaces below $t_0$ forms an `IsAngularFilling`, including the
   solid-torus property.
4. **Frozen 41** applied to B3 gives the circle $(o,e,r)$ and a rotation of the inner solid, axis included.
5. **B4.** That rotation continues to every surface of $J$, through surfaces of constant strength.
6. **Union.** The band symmetry joined with the axis symmetry from step 4 is conclusion 2. Conclusion 1
   comes from step 4.
7. **B5.** The preferred marking holds on every surface: helicity $\pm(1,0)$ where the strength varies, and
   a preferred phase where it is constant. These are conclusions 4 and 5.
8. **B6.** The force-free multiplier is a smooth profile. This is conclusion 6.

### Bridge statements to write

A statement lane writes B1–B5 as companions (English in `statements/X.md`, then `QS/Statements/X.lean`)
so that their proof lanes can run in parallel. B6, the union and the assembly are proof-internal. They are
small and their statements are already fixed by `QS.Rigidity`. All names are proposals.

| # | Proposed companion | Statement (plain words) | Natural-language source | Consumers |
|---|---|---|---|---|
| B1 | `QS.FillingBand` | A quasisymmetric filling gives (a) frozen `IsEquilibrium U B p`, (b) every joint chart on a flux surface is $C^\infty$ and the current is tangent to it, (c) $p$ is constant on every flux surface, (d) $J=(0,c)$ for some $c>0$. Hence `IsRegularBand V B p s J` and `HasJointCharts V B s J`. | M274 REVIEW, "Comparison with the proved results", items **4 and 6** (chart bootstrap $X_i=((b_iB+c_i\,\nabla s\times B)/\lvert B\rvert^2)\circ X$, then $(\operatorname{curl}B)\cdot(X_\theta\times X_\phi)=0$) and item **7** ($J$ is an interval: open by submersion, $s$ extended by 0 is continuous on the connected $U$). Rigidity.md, "Primitive representations". Lean helpers named there: `QS.JointBoozer.chart_fderiv` (JointBoozerChange.lean:118), `contDiffAt_frameField` (JointBoozerFrame.lean:161). | B2, B3, B4, B5, B6 |
| B2 | `QS.InnerVariation` | In the generality of df0ad718: a smooth equilibrium with nowhere-zero field, a closed magnetic axis, a flux label as in `IsFluxLabel` and pressure constant on each flux surface, with no angular hypothesis. Then there is $t_0\in J$ such that the strength is not constant on $S_t$ for every $t\in J$ with $t\le t_0$. | Fact **df0ad718**. X186 [proof.md lines 15–17](../../../swarm/X186/proof.md#L15) ("The two rays"), [review/check.md §1](../../../swarm/X186/review/check.md#1-the-first-possible-failure), [M181 REVIEW](../../../swarm/M181/REVIEW.md#relation-to-the-graph). Possible Lean reuse: the axis lemmas of 04 [AxialStrength](../../../lean-pressure/statements/AxialStrength.md) ($dp=0$ on the axis for angular fillings). | conclusion 3; B3 (choice of $t_0$) |
| B3 | `QS.InnerFilling` | For a quasisymmetric filling and $t_1\in J$ such that every $S_t$ with $t<t_1$ has nonconstant strength, $U_1=\Gamma\cup\{x\in V:s(x)<t_1\}$ with $I_1=J\cap(-\infty,t_1)$ is an `IsAngularFilling`. The main content is `IsOpenSolidTorus U₁`. The other fields follow from B1 and `IsFluxLabel`. | X186 [proof §1](../../../swarm/X186/proof.md#1-statement-and-reduction-to-a-regular-torus), "Apply 9bf982ee on an inner solid…", which asserts this **without proof**. For compact bands and the normal flow: M274 REVIEW item 7. For the product structure of the regular interval: [X162 geometry §1](../../../swarm/X162/geometry.md#1-the-regular-interval). **Gap:** no written proof that $U_1$ is a smooth open solid torus. The statement lane writes one, for example the diffeomorphism $U_1\to U$ that is the identity near $\Gamma$ and stretches the label along the global joint family. | step 4 (frozen 41) |
| B4 | `QS.IsodynamicContinuation` | **The collar theorem.** Take `IsRegularBand V B p s I` on an open interval $I$ with every surface `IsQuasisymmetricOn` (constant profiles allowed, phases separate), a unit $e$, and an open subinterval $D\subseteq I$. Suppose every rotation about $o+\mathbb Re$ preserves $V_D=\{x\in V:s(x)\in D\}$, satisfies $B(T_vx)=Q_vB(x)$ there and preserves every $S_t$ with $t\in D$. Then the same holds on $V$ for every $t\in I$, that is `IsRotationSymmetry V ∅ B s I o e`. | Fact **cb833b77**. X186 REVIEW, "Answer to cb833b77" (proposed graph text) and the **Collar scope** verdict. [proof.md §§1–4](../../../swarm/X186/proof.md), [rotation.md](../../../swarm/X186/rotation.md), [sources.md](../../../swarm/X186/sources.md), [review/check.md](../../../swarm/X186/review/check.md), [review/rows.py](../../../swarm/X186/review/rows.py). Uses 22ddbfcd (= 35), f78b2eda, 458d64a3 and 0eb11dc3. Scope detail from REVIEW, "Errors and overstatements", item 1: keep the initial preservation of the surfaces explicit. | step 5 |
| B5 | `QS.QuasisymmetricMarking` | For a quasisymmetric filling with a circle $(o,e,r)$ and rotation symmetry on every flux surface: every surface of nonconstant strength has `HasPreferredHelicity`, and every surface of constant strength has `HasPreferredPhase`. | M274 REVIEW, "**5 and 8**" (meridian and longitude transported from small tubes, no surface meets the rotation line, unimodular change of basis). [PreferredHelicity.md](../../../lean-pressure/statements/PreferredHelicity.md). X162 geometry §1 and §5, REVIEW item 13. Lean reuse: the per-surface argument of 42 (`QS/Proofs/PreferredHelicity.lean`, `PreferredAtlas`), on the atlas of 01 over all of $J$. | conclusions 4–5 |
| B6 | none (internal) | Conclusion 6 under the rotation. Generalize `ProfileForceFree.of_rotation` (ProfileForceFreeAssembly.lean:35). It reads only the band fields of the filling and one joint chart per surface. | M274 REVIEW, "Clause 6". X186 REVIEW, the force-free paragraph under "Relation to the graph". | conclusion 6 |

**Verified:** the mathematics of every row is accepted (X186 REVIEW rows 1–11 and M274 REVIEW), except
the solid-torus claim in B3. **Inferred:** the sizes, the reuse of 04, 42 and `of_rotation`, and the following
gap. A grep finds `IsAngularFilling.solid` read only when building fillings, never in the proofs of the 21
companions that take `IsAngularFilling`. The alternative to B3's solid torus would be to weaken those 21
frozen statements. I do not recommend that.

**Simplification for B2 (inferred, to be checked by its referee).** Force balance gives
$\nabla_BB=\nabla(p+\lvert B\rvert^2/2)$. If both $p$ and $\lvert B\rvert^2$ have zero differential on $\Gamma$, then
$\gamma''=0$ along the axis, so the axis is a line and cannot be closed. This avoids curvature.

## 2. Is formalizing X313's shorter ending needed? No

**Verdict: no, it is not needed. It would only be useful, and it is optional for R25's "simpler and
lighter" aim.** The reasons, all from X313 route.md and REVIEW and M273 §1 and §4:

- **`QS.Rigidity` does not need it.** `QS.Rigidity` reaches 30 only through 41, which is already proved.
  X313 changes 30's proof, not its statement ("The arrows into 30 are unchanged … and the use of this
  branch by QS.Rigidity", route.md). The new modules B1–B6 import 41's proof from the verified cache, so
  their builds do not rebuild 23 or 25 either.
- **Build time.** The critical path runs through 13 (87,637 s; 73,868 s after X315's split), not through
  30 (30,529 s after the split). So the ending saves no wall time while 13 dominates. The gross saving
  is up to 101 modules of 23 and 25, 60,565 s elapsed by records (34,468 s by the brief's convention),
  and avoids the 673, 540 and 364 GiB peaks (FiveCompare, MatchedLast, FiveShape).
- **Cost.** X313 claims no net saving. It needs a new scalar evaluator, the bridge 19π from 19, the
  certificates 23F, 23H and 26C, and a retyping of 25's clock proof. Per X313, if the new proof of 23
  alone costs more than 8,225 own seconds, that component has no advantage. X313 recommends a one-day
  prototype benchmarking regular $L$ first, and keeping the old proof until every caller passes.
- **Complexity.** Conceptually it is simpler (P5 plus the three tests $H,L,B$ in place of general P6
  comparisons). In Lean it is a large port that adds the new proof alongside the old one before
  removing anything.
- **X315.** No file conflict. X315 changes only 13 and 20 and leaves 21, 23 and 25 alone (its brief).
  X313's port reuses 20 as it is. Only the order matters: build the port on X315's merged revision,
  since 20's imports may move.

If the user wants it anyway, run X313's prototype step (19π and a benchmark of regular $L$ on the
cluster) after X315 merges. It need not wait for, or block, any `QS.Rigidity` lane.


## 3. Question 1: is X313's shorter ending useful?

**For `QS.Rigidity`: no.** It enters only through 30 inside 41, and 41 is proved. Any new proof of 30
serves 44 and `QS.Rigidity` at once (X313 REVIEW: "also usable on the inner varying interval of
fc0f10e6"). No bridge statement depends on it.

**For the build: useful but optional.** It saves memory and total CPU, not wall time (§2). It fits
R25's aim of a simpler proof. Treat it as a separate project, independent of `QS.Rigidity`.

## 4. The sub-split of B4, a first cut

B4 is the bulk of the work. **Verified:** X186 REVIEW accepts every step, and the review's rows.py check
runs in 2.7 s, so no step needs large algebra. **Inferred:** the following split follows X186 proof §1. A
dedicated lane should fix it (§5, L1).

| Part | Content | Source | Reuse |
|---|---|---|---|
| B4.1 translation | The rotation on $V_D$ preserves the coframe $(B^\flat,\iota_B\nu_s)$, so it is a fixed primitive integral translation $Z$ in one transported marking. $Z$ extends smoothly over $J$. Where $Z=R$ on a band, the rotations preserve $B$ and the surfaces. | proof.md §1, paragraphs "Apply 9bf982ee…" to "Local assertion" | 01 atlas, 02 |
| B4.2 frontier | The supremum argument and the three cases at a frontier surface. Continuity at an included endpoint. Fourier uniqueness fixes the line on varying surfaces. | proof.md §1, "To see the reduction" and the following paragraph | none |
| B4.3 varying frontier | At a varying surface: a nonzero Fourier coefficient persists, so there is an angular neighbourhood. Identify 02's $K$ with $\pm R$ on the known side and apply 35. | proof.md §1; 22ddbfcd | 02, 35 (proved) |
| B4.4 finite-order join | An isodynamic surface where some nonzero frequency of $\lvert B\rvert^2$ has finite transverse order. | f78b2eda (M186 result, M181 review line.md, return.md) | 31–34 in part (inferred) |
| B4.5 flat frontier | Infinite-order frontier: joining jets (0eb11dc3, M186 review/shell.md), identities (1), interpolation estimates (2), level map $G$, rotation estimate, high-mode and fixed-frequency source estimates, summation. | proof.md §§2–4, rotation.md, sources.md, 458d64a3, review/check.md §§2–8 | none; new analysis |

Open points for the split lane (inferred):

- B4.4: does f78b2eda's finite-order case have a short proof, or does it need M186's infinite-order
  machinery? Can B4.5 absorb it?
- B4.5: the text is terse ("interpolate on one-sided product grids", "constants can change"). It probably
  needs an expanded, Lean-ready proof before any proof lane starts.
- Mathlib has Fourier series on `AddCircle` and Gronwall. As far as I know it has no interpolation
  inequalities between $C^j$ norms. That is a likely library gap.

## 5. Lanes, in order

All sizes are my estimates. **None of these lanes needs the cluster** (inferred: no generated tables).
Statement and proof roles use Astra xhigh; referees run on Opus.

| Lane | Proves or writes | Depends on | Size | Cluster |
|---|---|---|---|---|
| **L0** (starting now) | Statements B1–B5 with English, Lean and a careful review, including the written NL proof of B3's solid torus | — | 1 lane | no |
| **L1** B4 split | B4's companions B4.1–B4.5 as statements, with a Lean-ready outline. Expands B4.5's estimates where the text is too terse, and settles B4.4. | B4's statement from L0 (it can start from the draft) | 1 lane, maybe a math lane after it | no |
| **P0** assembly | `Rigidity_of`: 41 ∧ B1 ∧ … ∧ B5 (∧ B4) → `QS.Rigidity`, including B6 and the union. This tests that the interfaces fit. Pattern of `PressureRigidity_of`: import statements only. | frozen L0 | 300–600 lines | no |
| **P1** B1 | chart bootstrap, current tangency, leafwise pressure, $J=(0,c)$ | frozen B1 | 400–900 lines | no |
| **P2** B2 | two rays at the axis, then $\gamma''=0$ contradicts closedness | frozen B2 | 600–1,500 lines; reuse `AxialStrength*` | no |
| **P3** B3 | global joint family over $J$, product diffeomorphism, `IsOpenSolidTorus U₁`, the other fields | frozen B3 | 1,000–2,500 lines; reuse `LevelMap`, `JointBoozerFamily` | no |
| **P4** B5 | adapt 42's proof (947 lines) to every surface; preferred phase on constant surfaces | frozen B5 | 500–1,200 lines | no |
| **P5…** B4.x | proof lanes per B4 companion: B4.1 and B4.3 first (reuse 01, 02, 35), then B4.2 and B4.4, then B4.5 in several lanes | frozen B4.x from L1 | B4.5 is likely the largest single piece of R25 | no |
| **final** | `QS.Rigidity.proof := Rigidity_of QS.AngularRigidity.proof …` and the axiom audit | all above | a few lines | maybe: this one module imports 41's proof (see below) |

**Build hygiene.** Keep every bridge module free of 41's proof. Bridges import only definitions and the
cheap helpers (JointBoozer*, PreferredAtlas, ProfileForceFree*, AxialStrength*). Then work by X315 or a
port of X313 on 13, 20, 23 or 25 never rebuilds them. Only the final module imports
`QS.Proofs.AngularRigidity`. The local `.lake` has an `AngularRigidity.olean` from 15 Dec, but I could not
check whether it is fresh. Check it with `lake build --no-build` before building the final module locally,
or build that module on the cluster from the verified cache.

## 6. What starts today, and what waits

- **Today:** L0, already started. **L1**, in parallel. It does not need L0's freeze to begin reading
  X186 and M186. It is the critical path of the whole formalization. **P0** as soon as L0 freezes.
- **Today, once L0 freezes:** P1–P4 in parallel. Each is about a day of lane work at most, by my
  estimate.
- **Waits for L1 and its review:** every B4.x proof lane. `QS.Rigidity` stays `sorry`-dependent until
  B4.5 is proved.
- **Not needed:** a Lean proof that `QS.Rigidity` implies `QS.PressureRigidity` (M274 REVIEW item 9).
  Formalizing X313 is optional and separate (§2).
