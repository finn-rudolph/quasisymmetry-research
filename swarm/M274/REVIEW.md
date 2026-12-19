# M274 careful statement review at `1269938`

**Both statements and all six new definitions are FAITHFUL.** I recommend freezing their present mathematical content. The changes I recommend below concern the comparison in [result.md](result.md) and a few sentences of [Rigidity.md](../../lean-pressure/statements/Rigidity.md). No Lean edit is required. This verdict concerns the statements. `QS.Rigidity.proof` is open.

I used [the paper excerpt](paper_main.tex) with [the 19 December decisions](INBOX.md). The 11:05 and 11:08 corrections supersede the 10:58 restriction to the paper's conclusions. The 12:00 decision requires a nowhere-zero field throughout $U$. The single surface hypothesis, including constant smooth profiles, is mandatory. The extra conclusions are supported by [fc0f10e6](../../knowledge/graph/fc0f10e6.md) with the pressure argument below.

## Blind comparison and verdicts

The [independent translation](review/back_translation_referee.md) remains as written at 11:52:25 EST. I compared [my packet](review/blind_referee/FILES.txt) with [the updated packet](review/blind_2/FILES.txt), checked the actual diff of `d7710d9` and read the files at `1269938`. The **only** change in the eleven comment-free files is `nonzero : ∀ x ∈ U, B x ≠ 0` in `IsQuasisymmetricFilling`. Add that to item 2 of the blind reading for both propositions. Its old discussion of possible field zeros is superseded. The axis is included, with no bound away from zero required uniformly. The witness supplies `h.equilibrium.nonzero`. The removed corollary about zeros is unused. The chart lemma survives.

| Declaration | Verdict | Comparison |
|---|---|---|
| `QS.Rigidity` | **FAITHFUL** | For each qualifying filling, one circle and one rotation group work for all six clauses. The strength distinction occurs only in conclusions. |
| `QS.Rigidity_witness` | **FAITHFUL** | Every constant pressure works for the specified resonant field. The range, circle, rotations, variation and preferred phase are as stated. See the smoothness clarification below. |
| `QS.HasConstantStrength` | **FAITHFUL** | Pairwise equality of the Euclidean norms on the full level. Quantification over attained levels prevents vacuity. |
| `QS.IsMagnetohydrostatic` | **FAITHFUL** | Open domain, smooth field and pressure, zero divergence and $(\operatorname{curl} B)\times B=\nabla p$. Nonvanishing is a separate field of the filling. Together these give exactly the fields of frozen `IsEquilibrium`. The lane flags this harmless duplication. |
| `QS.IsFluxLabel` | **FAITHFUL** | On the punctured solid, positive bounded smooth regular first integral with compact connected full levels, compact enclosing sublevels with core, arbitrarily small values and uniform shrinking. The filling supplies the axis, open domain and torus charts. |
| `QS.IsQuasisymmetricOn` | **FAITHFUL** | A joint chart, $\gcd(\lvert M\rvert,\lvert N\rvert)=1$, smooth $2\pi$-periodic $b$, and $\lvert B(X)\rvert=b(M\theta-N\phi)$ everywhere. No least period, variation or nonresonance test. |
| `QS.IsQuasisymmetricFilling` | **FAITHFUL** | All six English properties. The existential choices of chart, pair and profile are inside the quantifier over attained levels, including constant levels. No pressure profile, common phase or transverse regularity of those choices is assumed. |
| `QS.HasPreferredPhase` | **FAITHFUL** | One preferred joint chart with a periodic function of $\theta$ alone. On a constant leaf that function is necessarily constant. It selects a possible phase without claiming uniqueness. |

### Source and English conventions

The paper's solid is represented exactly. The lifted map descends to an injective local diffeomorphism of the open solid torus onto $U$, hence an embedding, and an embedding lifts back by composition with the cover. The closed orbit uses magnetic time and one traversal. A nonstationary periodic orbit of this smooth field admits that parametrization. The lane identifies both conventions. Neither requires that the solid embedding parametrize the magnetic axis.

Write $V=U\setminus\Gamma$, $J=s(V)$, $S_t$ for the full level in $V$ and $D_t=\Gamma\cup\{x\in V:s(x)\le t\}$. The axis is compact by periodicity, so $V$ is open. The regular level theorem and the chart's exact lattice fibers, surjectivity and injective differential give the paper's embedded torus and $C^1$ angular diffeomorphism by descent and inversion. Conversely the paper's inverse angles lift to just this chart. The scalar triple product gives $(b_\theta,b_\phi,c_\theta,c_\phi)=(I,G,-R,O)$, with the factor $\lvert\nabla s\rvert^{-2}$ intact. These are harmless representations flagged by the lane. The English basis numbering starts at 1, the Lean numbering at 0, with the same orientation.

All functions can be extended arbitrarily outside their stated domains. Ambient derivatives occur at interior points of smoothness or on globally $C^1$ maps. The chart denominator is positive on the image. The surface predicates rely on the filling for these safeguards. For example, `IsQuasisymmetricOn` on an arbitrary set with an unrelated constant label would not itself rule out a zero denominator. The rotation formula uses a unit vector, and the marking samples $B$ on the core. The two winding tests require nonzero projected loops. See the blind reading for the Mathlib checks. I found no use of a junk value.

## Comparison with the proved results

I checked [X186's wording](../X186/result.md), [proof, section 1](../X186/proof.md#1-statement-and-reduction-to-a-regular-torus) and [accepted scope and force-free supplement](../X186/REVIEW.md#relation-to-the-graph), [9bf982ee](../../knowledge/graph/9bf982ee.md), [44](../../lean-pressure/statements/PressureRigidity.md) and its [Lean statement](../../lean-pressure/QS/Statements/PressureRigidity.lean). The following numbers refer to [the lane's flags](result.md#where-the-precise-statement-differs-from-what-was-proved).

**1–3. Closed as reported.** The added field matches both proved scopes. The zero-band concern was conditional. The chart lemma establishes a dichotomy, without producing a filling with a zero band. Even in the old force-free case the stress integral in the blind reading excludes a zero leaf.

**4 and 6. Correct differences in explicit assumptions.** The lane correctly flags the need to derive leafwise pressure. Here is an independent justification that also handles $C^1$ angles without differentiating a merely continuous pullback. Put $g=\nabla s$ and $F=\lvert B\rvert^2$. For either coordinate $i$, tangency and the orthogonal basis $B,g\times B$ of the tangent plane give
$$
 X_i=\left(\frac{b_i B+c_i(g\times B)}{F}\right)\circ X .
$$
The fields on the right are smooth on $V$. Starting at $C^1$, each step makes the partials as regular as $X$, raising the regularity of $X$ by one. Thus $X$ is smooth. Already at $C^2$,
$$
 0=\partial_\theta(B(X)\cdot X_\phi)-\partial_\phi(B(X)\cdot X_\theta)
   =(\operatorname{curl}B)(X)\cdot(X_\theta\times X_\phi).
$$
Hence the current is tangent, force balance makes $\nabla p$ normal and $p$ is constant on the connected leaf. This verifies the lane's argument by hand. A proof writer can use `QS.JointBoozer.chart_fderiv` in [JointBoozerChange](../../lean-pressure/QS/Proofs/JointBoozerChange.lean#L118) and `contDiffAt_frameField` in [JointBoozerFrame](../../lean-pressure/QS/Proofs/JointBoozerFrame.lean#L161). `FrameHyp` requires no leafwise pressure. The lane has not formalized this deduction. There is no outstanding mathematical hypothesis to add for X186.

Also $b(z)=\lvert B(X(Mz/d,-Nz/d))\rvert$ for $d=M^2+N^2>0$. Thus every represented profile is smooth here, even when only periodicity was stipulated. Flag 6 and the “wider class” in `Rigidity.md` line 170 describe the predicates literally. They give no extra nonsmooth examples under the other assumptions. This point was unflagged.

**5 and 8. Supported, with an attribution clarification.** Clauses 1–2 are the paper's conclusion for the prescribed levels. The formula is vector equivariance for every angle, and the domain is preserved since the core and all levels are preserved. X186 uses [the original theorem](../../knowledge/graph/9bf982ee.md) on the varying inner solid and continues its rotation through arbitrary constant-strength sets with separate choices of phases. Its two-ray argument gives clause 3, including $t_0$ by choosing it inside the varying interval. The shorthand “below” in `result.md` line 56 is harmless. The English statement and Lean both say $\le$.

The original X186 wording assumes angles on all leaves. Its accepted graph form needs them supplied only on varying leaves, as flag 8 says. With leafwise pressure, the two closed independent forms give angles on the remaining tori by normalized periods, as in [X162, section 1](../X162/geometry.md#1-the-regular-interval). M274 explicitly supplies them everywhere. The case split in that proof imposes no extra disjunction on the new hypothesis.

For clauses 4–5 the [frozen marking](../../lean-pressure/statements/PreferredHelicity.md) realizes the accepted conclusion. The product structure on regular bands and cofinality of the inner solids with tubes identify their punctured first homologies, as in [X162](../X162/geometry.md#1-the-regular-interval). This transports the meridian and zero-linking longitude from small tubes. After rotation symmetry, no regular torus meets the rotation line. At a fixed point its invariant tangent plane would be perpendicular to the line while the nonzero invariant tangent field would be parallel to it. Thus both projected windings transport from the small tori. At $o+rd$ the positive normal frame $(d,-f)$ gives core winding $-1$. The field-oriented longitude has azimuthal winding $+1$ and core winding zero. An integral unimodular basis change realizes this marking in a joint chart. It transforms the phase row and the core winding row by the same matrix, preserving primitivity. In particular leaving the chart unmarked in the hypothesis, as the lane flags, is harmless. Consequently the preferred pair $\pm(1,0)$ on varying tori gives the frozen arbitrary-chart pair $\pm(M,-N)$ with one overall sign. On constant tori the same marking works and every primitive pair represents the strength. No helicity is forced there.

Clause 6 is in X186's review and fc0f10e6. Any qualifying $\mu$ is smooth on $U$ since $\mu=B\cdot\operatorname{curl}B/F$. Taking divergence gives $B\cdot\nabla\mu=0$, and rotation equivariance of $B$ and its curl gives invariance under the rotation generator. They span on transverse tori, and on open parallel bands a purely azimuthal field has meridional curl, forcing $\mu=0$. Indeed $B/F$ has constant components in the joint angles, and rotations act by translations since they preserve the two constant independent forms. Thus parallelism holds either everywhere or nowhere on each leaf. Continuity and local sections of $s$ give the smooth profile on $J$. No extension at its endpoints is asserted.

**7. Harmless normalization.** As in the blind reading, the submersion gives an open image, and extending by zero on the core gives continuity by the enclosing neighborhoods at arbitrarily small values. Connectedness of $U$ then gives $J=(0,\sup J)$. The new shrinking condition gives the old one by choosing an attained $t<\varepsilon$. Conversely $D_t\subset W$ gives the new bound with $\varepsilon=t$ for a normalized label.

One unflagged correction to `result.md` lines 108–111 concerns the claim that weakening “surrounding” alone would widen the scope. Keep the other conditions, including nonvacuous uniform shrinking. Here $V$ is connected since removing a smooth closed curve from the connected open three-dimensional solid leaves it path connected (perturb paths off the curve). Thus $J$ is an interval even without the enclosing condition. Compact connected fibers of the submersion give compact bands over compact subintervals of $J$. Indeed the local flow of $\nabla s/|\nabla s|^2$ from a compact fiber covers each nearby fiber since its image there is open and closed. Finitely many smaller closed flow bands suffice. For any $t$, a sufficiently small tube around $\Gamma$ with compact closure in $U$ misses $S_t$. Its punctured part is connected and contains points with arbitrarily small values by shrinking, so lies below $t$. All sufficiently low levels lie in this tube. The rest up to $t$ is in a compact band, so $D_t$, closed relative to $U$, is compact and contains a neighborhood of $\Gamma$. Keep the explicit condition for clarity.

**9. Correct the inference in the report.** No comparison lemma is supplied. The claim that neither theorem implies the other in Lean is unsupported. In fact **`QS.Rigidity` implies `QS.PressureRigidity` mathematically**. Given a frozen angular filling, choose an increasing smooth diffeomorphism $h:I\to(0,1)$ and use $h\circ s$. The same surfaces occur in the same order, with infimum zero and the required shrinking by the old sublevel condition. In every chart the second row is divided by $h'(t)>0$, so the joint charts correspond both ways. Profiles are smooth by the calculation above. All levels vary by surjectivity of the primitive phase and nonconstancy of the old profile. Applying `QS.Rigidity` gives the entire conclusion of `QS.PressureRigidity`, transporting the multiplier profile back by composition with $h$. In reverse, 44 alone cannot be applied directly on a filling with constant-strength leaves. This is the reason for the X186 continuation step.

I recommend the following text for flag 9 and [the English comparison](../../lean-pressure/statements/Rigidity.md#relation-to-what-was-proved), lines 46–48 and 241–247. The English groups the two scopes together even though the report distinguishes them in flag 8.

> The accepted extension fc0f10e6 gives all six conclusions with leafwise pressure explicitly assumed. This pressure property follows here from the chart equations. The extension requires supplied angles only on varying leaves. Frozen 44 requires varying strength on every leaf, so its inner variation is automatic and its constant-leaf case empty. Both older formulations permit general open label intervals and require no explicit smoothness of the periodic profiles. After smooth relabeling and the chart regularity argument, the new theorem implies 44 mathematically. No Lean comparison is supplied.

## Witness and checks

The [witness proof](../../lean-pressure/QS/Proofs/Rigidity_witness.lean) instantiates the whole revised hypothesis for every $p_0$. Here $1/2<q<3/2$, so $B=e_\varphi/R$ is smooth and nowhere zero throughout $U$. The proof uses the actual interval $(0,1/4)$, establishes small values and shrinking, and supplies `resChart √t`, $(1,0)$ and `resStrength √t` with a proof of smoothness. The example tests closed lines, zero curl, constant pressure and nonconstant strength on every surface. It supplies no constant-strength surface, as the lane states and the revised brief permits.

**Harmless wording difference, partly flagged.** `HasPreferredPhase` in the last conjunct asks only for periodicity. The lane notes this for clause 5 but does not point out that `Rigidity.md` line 263 also says “smooth” about the witness's preferred chart. Smoothness follows as above, and [`resonant_leaf`](../../lean-pressure/QS/Proofs/FillingExampleFillings.lean) uses the same `resChart √t` and `resStrength √t` used in the filling, where `contDiff_resStrength` proves profile smoothness. The two existential witnesses are not syntactically tied. For a literal account replace “a smooth periodic function of the first angle” with “a periodic function of the first angle (automatically smooth here)”.

I ran these commands sequentially at `12699380eb62c64eaea7f98cd5e2e9813b99c291` with `LEAN_NUM_THREADS=1 SW_CORES=4-7 SW_MEM_GB=3` and a 3072 MB scope.

```sh
swarm/sw lean-pressure M274 lake build QS.Defs.QuasisymmetricFilling \
  QS.Statements.Rigidity QS.Statements.Rigidity_witness QS.Proofs.Rigidity \
  QS.Proofs.RigidityScope QS.Proofs.Rigidity_witness QS.Proofs.RigidityZeros
swarm/sw lean-pressure M274 lake lean scratch/M274.lean
```

* Both commands exited 0. All seven targets built with the sole warning for the expected `sorry` in `QS.Rigidity.proof`.
* `#print axioms` gave exactly `propext`, `Classical.choice` and `Quot.sound` for `QS.Rigidity_witness.proof`, `IsPrimitiveRepresentation.not_hasConstantStrength`, `IsPrimitiveRepresentation.hasPreferredPhase`, `FillingExample.contDiff_reparam_infty`, `FillingExample.contDiff_resStrength` and `IsJointChart.field_zero_or_ne_zero`. The main proof additionally uses `sorryAx`.
* SHA-256 matched the register for the three draft files, their eight imported project definition files and the frozen `PressureRigidity.lean` statement. No new generated data. No package-wide check or comparator was run.

## Ambiguities and recommendations for the user

* **Label quantifier, flagged.** Existence of some foliation versus preservation of any given qualifying foliation — keep the given $s$ in both hypothesis and conclusion.
* **Domain of tangency, flagged.** “In $U$” versus where $s$ is defined — keep $U\setminus\Gamma$ without axis derivatives.
* **Surrounding and shrinking, flagged.** Mere bounded-side inclusion or a possibly vacuous limit versus compact enclosing neighborhoods shrinking with infimum zero — keep the latter.
* **Angles, flagged.** Prescribed meridian and longitude versus arbitrary charts in the hypothesis — keep arbitrary charts and impose the oriented marking in conclusions 4–5.
* **Rotation, flagged.** An unspecified rotation about a point versus the full normal-axis group — keep all angles, field equivariance and every given level.
* **Constant strength, settled.** A preferred phase can be chosen but has no unique slope — keep the single smooth-profile hypothesis and the separate conclusions.

No graph revision or change to frozen 44 is needed. The future proof of `QS.Rigidity` must supply the pressure deduction if using X186. The accepted mathematical evidence and this witness audit do not close that Lean proof.
