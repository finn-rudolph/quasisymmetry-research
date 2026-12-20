# X320 · analytic Cauchy problem for the B4 witness collars

Lean revision `bb778d3` on X320 (includes `2141d34`). The [13:44 scope change](INBOX.md)
puts this work in `lean-pressure/QS/Lib/`. No register, frozen file or English statement changed.

## Handoff

- [QS.CauchyKovalevskaya](../../lean-pressure/QS/Lib/CauchyKovalevskaya.lean) is open.
  Source for the local theorem and reduction is Dubrovin with Bertola,
  [Istituzioni di Fisica Matematica, Modulo A, §7](https://www.people.sissa.it/~mbertola/fm1.pdf#page=151),
  Example 7.2 (7.1.5–6) and Theorem 7.3. Apply the first-order theorem to
  $(u,u_s,u_t)$ with data $(g,g',h)$. The docstring records the periodic gluing argument.
  The right side may depend nonlinearly on both $u_{ts}$ and $u_{ss}$.
  **Uniqueness is analytic** and includes competitors defined only near one initial point.
  The latter matters for M186's solution on an arc.
- [QS.CK.normalCoordinates](../../lean-pressure/QS/Lib/CauchyKovalevskayaCurve.lean) is open.
  This is the shared reduction for [X317 §4](../X317/REVIEW.md#4-mechanical-checks)
  and [M186 lines 22–30](../M186/review/shell.md#L22-L30).
  With $X(t,s)=γ(s)+tν(s)$, the orthogonality and unit normal conditions give the
  diagonal metric $(1,w)$, $w=X_s\cdot X_s$. The normal coefficient is one.
  `normalRHS` subtracts the three remaining Laplacian terms.
  The proof must obtain a uniform tube by compactness, local analytic inversion and
  embedding modulo the period. The last two clauses pull back a local competitor
  and transfer equality of germs through the local inverse.
- [QS.CK.wave_witness](../../lean-pressure/QS/Lib/CauchyKovalevskayaWitness.lean) is proved
  independently of both open lemmas. It checks all data, the solution, and periodicity
  for $u_{tt}=u_{ss}$ and $u=\sin(s+t)$.

## Fit and limits

[fit.lean](fit.lean) typechecks both applications conditional on those two open lemmas.
`solve` passes through the normal form and back to the plane. It also proves local
comparison in Cartesian coordinates.

- `circularVacuum` verifies the circle of radius one about $(2,0)$, including its
  period, embedding, outward unit normal, and the data $ψ=0$, $∂_νψ=ρ$.
  It gives $Δψ=ψ_ρ/ρ$. M313's draft at `b29c4f6` uses an inverse flux map.
  Recovering such coordinates from the scalar solution is a separate geometric step.
- `unitStrength` uses M186's closed regular analytic meridian with its chosen unit
  normal, analytic germs $P,a$ at zero, $ρ>0$ and $ρ^2>a(0)$ there.
  Orient the normal along the prescribed gradient. This absorbs the sign in
  $∂_νψ=\sqrt{ρ^2-a(0)}$. The equation is $Δ^*ψ=-ρ^2P(ψ)-a'(ψ)/2$.
  Constructing the meridian and profiles, identifying the arc solution, extending
  unit strength by analyticity and building M314's shell remain downstream.

All scalar partial derivatives use `fderiv ℝ` in the two coordinate directions.
Analyticity on open sets or at the comparison point legitimizes them locally.
The mixed entry differentiates $u_t$ in $s$, giving $h'$ initially. The Cauchy
hypotheses need joint analyticity at the actual initial jets only. Periodicity of
the right side is stated on its total representative and holds by construction
for the transformed equations. Squared lengths are explicit Euclidean sums.
Regularity guards the initial tangential denominator, and the descent uses
a smaller strip with positive $w$. Only germs near the initial line enter local
comparison. Values outside those regions can be arbitrary. The fit restricts the
output to $ρ>0$ and, for M186, to the common analytic locus of both profiles.

## Verification

Cached targets and both scratch checks passed with one Lean thread and the 4 GB cap.

```sh
mkdir -p lean-pressure/scratch
SW_MEM_GB=4 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X320 lake build QS.Lib.CauchyKovalevskayaCurve QS.Lib.CauchyKovalevskayaWitness
cp swarm/X320/fit.lean lean-pressure/scratch/X320-fit.lean
cp swarm/X320/axioms.lean lean-pressure/scratch/X320-axioms.lean
SW_MEM_GB=4 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X320 lake lean scratch/X320-fit.lean
SW_MEM_GB=4 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X320 lake lean scratch/X320-axioms.lean
```

[The axiom check](axioms.lean) found only `propext`, `Classical.choice`, `Quot.sound`
on all checked definitions and the witness. Exactly the two named theorem stubs also
use `sorryAx`. The register parsed with 387 rows, all 176 frozen hashes matched,
and the checker found zero forbidden constructs in the three library files.
The package-wide build remains with the orchestrator per the pressure guide and
the brief's cached-target limit.

The sandbox mounted the worktree index read-only for `swarm/sw sync X320`.
I committed the files directly with the approved Git commands.
