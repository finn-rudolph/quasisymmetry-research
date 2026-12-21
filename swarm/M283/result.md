# M283 result: proof of B1 `QS.FillingBand`

**No GAP. `QS.FillingBand.proof` is proved**, with no `sorry` and no named open lemma. The proof is in
[`lean-pressure/QS/Proofs/FillingBand.lean`](../../lean-pressure/QS/Proofs/FillingBand.lean) (about 390
lines). Its imports are the frozen statement, the cheap helper `QS.Proofs.JointBoozerChange` and Mathlib
modules. It does not import `QS.Proofs.AngularRigidity` or any other proof of a frozen statement, so it
inherits no obligations.

## Per statement

| Statement | State | Axioms (`#print axioms`) |
|---|---|---|
| `QS.FillingBand.proof` (B1) | **proved** | `propext`, `Classical.choice`, `Quot.sound` |
| `QS.FillingBand_witness.proof` (unchanged, rebuilt) | proved | the same three |
| new `QS.JointBoozer.contDiff_of_isJointChart` | proved | the same three |
| new `QS.JointBoozer.inner_curl_gradient_of_isJointChart` | proved | the same three |

**Checks** (`lean-pressure/README.md`, Proof checks, step 1). I ran these at `dbaa07f` with cores 12-13 and a
4 GB scope:

```sh
swarm/sw lean-pressure M283 lake build QS.Proofs.FillingBand QS.Proofs.FillingBand_witness
swarm/sw lean-pressure M283 lake lean scratch/M283.lean      # #print axioms of the four declarations
```

* Both targets built from the cache, with no warnings. A fresh elaboration of the proof file takes about 8 s
  wall time. No other module imports it.
* I ran the forbidden-construct filter of `check.py` (`check.forbidden`) on the file: no hits. It uses no
  `open scoped Classical` (an indicator replaces `if`), no `set_option` and no instance.
* The SHA-256 of `QS/Statements/FillingBand.lean` and of the definition files it uses
  (`QuasisymmetricFilling`, `RegularBand`, `Filling`, `LeafAngles`, `Equilibrium`) match their frozen rows in
  `STATEMENTS.md`. No frozen file was edited.
* I did not run a package-wide `check.sh` or the comparator. Locally that would rebuild the 52 stale heavy
  targets; it is the orchestrator's combined check (step 3).

## Route (M274 REVIEW, items 4, 6 and 7), and where it departs

Write $V=U\setminus\Gamma$ and $J=s(V)$.

1. **Open regular region.** $\Gamma$ is the range of a continuous periodic curve, so it is compact. Hence
   $V$ is open, and the filling gives `JointBoozer.FrameHyp V B s`.
2. **Bootstrap** (`chart_contDiff`), as in item 4. `chart_fderiv` gives
   $DX(u)=\mathrm{fst}\otimes W_1(X u)+\mathrm{snd}\otimes W_2(X u)$ with the smooth frame fields
   $W_i=$ `frameField B s b_i c_i`. Induction with `contDiff_succ_iff_fderiv` gives $C^n$ for every $n$.
3. **Current** (`inner_curl_gradient_of_chart`), as in item 6. The rows $B(X)\cdot\partial_\phi X=b_\phi$ and
   $B(X)\cdot\partial_\theta X=b_\theta$ are constant. Differentiating them (`row_deriv`) and using the
   symmetry of $D^2X$ (`ContDiffAt.isSymmSndFDerivAt`) gives
   $\langle DB\,X_\theta,X_\phi\rangle-\langle DB\,X_\phi,X_\theta\rangle=0$, which is
   $\operatorname{curl}B\cdot(X_\theta\times X_\phi)$ (`inner_sub_inner_eq_curl`). **Small departure:**
   the step from this to $\operatorname{curl}B\cdot\nabla s=0$ uses the exact frame identity
   $X_\theta\times X_\phi=\frac{b_\theta c_\phi-b_\phi c_\theta}{|B|^2}\nabla s$
   (`cross_frameField_frameField`) and `chart_det_ne_zero`. It does not argue that independent partials span
   the tangent plane. Every point of $V$ lies on a leaf with a chart (quasisymmetry), so this holds on all of
   $V$.
4. **Pressure** (`pressure_chart`). $\nabla p=\operatorname{curl}B\times B$, and
   $\operatorname{curl}B$, $B$ and $\partial_vX$ are all orthogonal to $\nabla s\neq0$, so their triple
   product vanishes (`inner_cross_eq_zero`). **Departure:** instead of "normal gradient on a connected
   leaf", $p\circ X$ has zero derivative on $\mathbb R^2$ and is constant (`is_const_of_fderiv_eq_zero`).
   Surjectivity of the chart onto the leaf then gives the leafwise constancy without using the leaf's
   connectedness.
5. **Interval** (`image_eq_Ioo`), as in item 7.
   * $J$ is open, by `HasStrictFDerivAt.map_nhds_eq_of_surj` at each point of $V$; the derivative is a
     nonzero functional.
   * $J$ is order-connected. $U=F(\text{solidCover})$ is preconnected, since `solidCover` is convex
     (`convex_solidCover`) and $F$ is continuous. The function $\Gamma^c$`.indicator s` is continuous at every
     point of $U$. At the axis this uses `small` and `Γ ⊆ interior (inside U Γ s t)` with $t<\varepsilon$
     (`continuousAt_extend`). The image of $U$ is therefore an interval, and its positive part lies in $J$.
   * With `pos`, `bounded` and `small`, this gives $J=(0,\sup J)$ with $\sup J>0$.
6. **Assembly.** `IsEquilibrium U B p` is the fields of `IsMagnetohydrostatic` plus `nonzero`.
   `IsRegularBand V B p s J` takes the restricted equilibrium and `IsRegularLabel`, the latter with the
   pressure from step 4 and `image_eq := rfl`. `HasJointCharts` comes from the quasisymmetric charts.

## Proposed changes to frozen statements

None. The statement is exactly what the proof gives and what the consumers (B2–B6, P0) were planned to use.

## What I noticed

* **Hypotheses not used by B1.**
  * `IsFluxLabel.shrinking`.
  * The compactness half of `enclosed`.
  * Of the axis, only that $\Gamma$ is the range of a continuous periodic curve (not `Γ ⊆ U`, not
    `deriv γ = B ∘ γ`).
  * Of the solid, only continuity of $F$ and $F(\text{solidCover})=U$.
  * Of `IsQuasisymmetricOn`, only the joint chart: no pair, no profile, no strength formula.
  * The leaves' `compact` and `connected` are only passed through into `IsRegularLabel`.

  So B1 holds for any such filling in which every leaf carries a joint chart.
* **Stronger conclusions.** Chart smoothness and current tangency need only `FrameHyp` and the chart on that
  leaf, with no pressure and no filling. The pressure is constant along any joint chart, without leaf
  connectedness.
* **Lemmas worth reusing.**
  * Exported (public, in `QS.Proofs.FillingBand`): `QS.JointBoozer.contDiff_of_isJointChart` (every joint
    chart on a `FrameHyp` region is $C^\infty$) and `QS.JointBoozer.inner_curl_gradient_of_isJointChart`
    (current tangency on a leaf with a chart). These apply directly on a regular band, e.g. for B4, B5 and
    B6, via `frameHyp_of_band`.
  * Private but general, easy to export if wanted: `inner_sub_inner_eq_curl`
    ($\langle DF\,a,b\rangle-\langle DF\,b,a\rangle=\operatorname{curl}F\cdot(a\times b)$ for any
    $F:E_3\to E_3$), `cross_frameField_frameField`, `inner_cross_eq_zero`, `convex_solidCover`.
* **Build hygiene.** The file now `public import`s `QS.Proofs.JointBoozerChange`, needed by the two exported
  statements. It is a cheap, already cached helper, within the plan's hygiene rule.
* **Process (for the user).** After any `cd` out of the worktree root, the permission mode refused Edit, Write
  and even `swarm/sw` calls until the shell returned to the root. Lanes should use absolute paths instead of
  `cd`.
