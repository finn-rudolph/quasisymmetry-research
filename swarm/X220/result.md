# X220 · Statement 21, corrections at bounded tilt

Both assigned lemmas in `QS.PressurePlace.Orbit` are proved in Lean. The checks below are internal. No mathematical gap found, no proposed change to the frozen statements and no new open lemma. Neither proof depends on an inherited open lemma.

| Target | Result | Entry point |
|---|---|---|
| `fast_coeff` | Proved, including the two valuation bounds and the profile equations with their signed terms | [ParticularPlaceFast.lean](../../lean-pressure/QS/Proofs/ParticularPlaceFast.lean) |
| `spin_fine` | Proved, including the resonant condition at −1 and exclusion of −7/16 | [ParticularPlaceSpin.lean](../../lean-pressure/QS/Proofs/ParticularPlaceSpin.lean) |

This closes my part of 21. The existing `speed_pole`, `fast_lift` and `spin_pole` also pass the axiom check. In this checkout `ParticularPlaceZero` still reports `zero_slow` and `zero_one_sided` as unfinished when Lake replays the imported module. All five proofs are independent of those two lemmas. I made no change to other targets, witnesses or frozen files.

## Argument and differences from X151

Write $z=1/k$, $L=p-x$, and let $T$ be the spin coordinate (called $Y$ in the Lean lemmas). The comparison field throughout is the original $F$ given by `d.germField s`, with the given valuation. The proofs work for ramified places. The curve supplies differentiation and residues. Use X151's $d=2-4b_{20}+2b_{02}-\mathrm{pp}$, $\Delta=b_{02}-b_{20}$ and $H=j_2/n$. [LiftJet.inputs](../../lean-pressure/QS/Proofs/PlaceSpinLiftInput.lean) gets the actual rows $Q,C,M$ and the equality for $N$ with X218's full remainder. The latter comes from `Lift.n_jet` at `595445d`.

### Fast poles

For [I](../X151/affine.md), use $(zx,zL,zT)$, leaving the leading speed $y$ in the formulas. [LiftJet.choose](../../lean-pressure/QS/Proofs/PlaceSpinLiftStep.lean) selects a largest term in valuation among the three actual errors and the next power of $z$. If an error dominates that power, its order divided by the order of $z$ lies strictly between the two successive integers. At least one normalized error has nonzero residue. The homogeneous Riccati, $Q,C$ equations force all three residues to vanish by [I.noFraction](../../lean-pressure/QS/Proofs/PlaceSpinLiftFastFit.lean). This proves just the three required advances in the field itself.

In [I.one, two, three](../../lean-pressure/QS/Proofs/PlaceSpinLiftFastEqs.lean), $N$ at order one kills the first correction of $zL$. At order two the equations give a vanishing quadratic term in $zT$, $2A^2=-n^2$ for the limit of $x$, and $\Delta=(d-7)/12+(A/n)b_{11}$. The bound on the true remainder suffices for both uses of $N$. At order three $M,C$ fix the cubic combination and the constant term of $T$. Since $A/n$ is purely imaginary and nonzero, reality of the profiles gives $b_{11}=0$ and $b_{03}=b_{21}$. [I.common and I.errors](../../lean-pressure/QS/Proofs/PlaceSpinLiftFastFinish.lean) give

$$
 L=yk+O(z), \qquad T=\mathrm{Fast.spinConst}(\mathrm{profiles})+O(z^2).
$$

In particular the witness for `fast_lift` is chosen before quantifying over the places. The local choices of $y,A$ need not be common.

### Spin poles

For [J](../X151/spin.md), use $(x,L,zT)$ with limits $(jn,jnr,t)$, $j^2=-1$. Riccati and the two minors of $Q$ against $C,M$ exclude a first error of relative order at most $1/2$ in [Data.high](../../lean-pressure/QS/Proofs/PlaceSpinLiftSpinHigh.lean). This suffices even if a term of order $3/5$ occurs. With $E=z\,d/dz$, [AtZero.exists_coeff and unique](../../lean-pressure/QS/Proofs/PlaceSpinLiftProject.lean) give a unique coefficient of $z$ modulo $(E-1)F+o(z)$. Two errors of order greater than $1/2$ multiply to $o(z)$. Hence this additive projection gives the usual product rule on the inputs, and commutes with the required Euler action by [Proj](../../lean-pressure/QS/Proofs/PlaceSpinLiftFirst.lean). This avoids a separate nonlinear lift to eliminate fractional powers.

In the source normalization the projected coefficients of $(x,L,zT)$ are $(jtX,jt(P-X),t^2 U/n)$. Riccati gives $(2+r)X=2$. For $r=-1$ apply the same projection to the Riccati equation for $(x-jn)/z$ after controlling its error. This gives the order-two resonance $P=U$ in [Coeff.resonance](../../lean-pressure/QS/Proofs/PlaceSpinLiftSpinCoeff.lean). [Data.unit and Data.two_thirds](../../lean-pressure/QS/Proofs/PlaceSpinLiftSpinRegular.lean) use linear combinations of the projected rows with the constant equation of $M$. They force $H=0$ in both cases and

$$
 (d-3j b_{11}+9t^2)(2t^2-1)+t^2=0
$$

at $r=-1$. No division by $2t^2\pm1$ or reality conclusion about $t$ is needed. [Spin.extend](../../lean-pressure/QS/Proofs/PlaceSpinLiftSpinFit.lean) retains the full $N$ equation while preserving the original slots below 39.

### The exceptional ratio at first order

Start with X151's $A_{42}$ from [drop42.txt](../X151/drop42.txt). In X151's unscaled notation take

$$
 D=A_{42}+2n^3k^4 Q-n^2 k^2(16C/5+77TQ/10).
$$

This cancels weights six and five. Let $B$ be the weight four and three terms of $60D$. The proof uses a single direct [residual check](../../lean-pressure/QS/Proofs/PlaceSpinLiftDropVerify.lean) against X257's unrestricted $120 C_{42}$, removing the vanishing modes, the specified lower row multiples and $2B$. The residual has weight at most two and support in slots 0–39 and 44–47. Lean uses $3Q,24C,12M$ for the lower rows.

[Drop.lower_zero](../../lean-pressure/QS/Proofs/PlaceSpinLiftDropInterval.lean) verifies vanishing on the actual interval through $Q^{(5)},C^{(3)},M^{(2)}$. The final derivative needs no further rate, which matters because the fifth derivative of $Q$ already contains $T_7$. [Drop.at_germ](../../lean-pressure/QS/Proofs/PlaceSpinLiftDropTransfer.lean) transfers the reduced identity with the retained slots by Taylor expansion. The residual evaluates to $-2B$, so $z^4B=o(z)$ by [Drop.band_bound and projected](../../lean-pressure/QS/Proofs/PlaceSpinLiftDropOrder.lean). Thus its first projection vanishes.

For $r=-7/16$, $t^2=1/32$, we have $25X=32$. The [seven_test](../../lean-pressure/QS/Proofs/PlaceSpinLiftSevenCheck.lean) combination of this projection and the other rows, divided by 819200, is $(155925/4096)n^2t$, which is nonzero. [Spin.no_seven](../../lean-pressure/QS/Proofs/PlaceSpinLiftSeven.lean) gives the contradiction. This replaces J's second and third jet solves in the exceptional case. X257's `Quartic.c42_identity` and the orbit hypothesis supply the required vanishing of the raw quartic.

## Checks and integration

The last Lean change is `2f3a7d5b4a2888caadf92b0a6467c8d621494882`. The final local checks ran at `915524a86c6c71f705fb194de16378020448afea` with that exact Lean tree. The installed caches were current. Lake built both final consumers and the five queries each returned precisely `[propext, Classical.choice, Quot.sound]`.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X220 lake build QS.Proofs.ParticularPlaceFast
SW_MEM_GB=5 swarm/sw lean-pressure X220 lake lean scratch/Audit.lean
```

The scratch audit can be reproduced with this input.

```lean
module
import QS.Proofs.ParticularPlaceFast
#print axioms QS.PressurePlace.Orbit.fast_coeff
#print axioms QS.PressurePlace.Orbit.spin_fine
#print axioms QS.PressurePlace.Orbit.speed_pole
#print axioms QS.PressurePlace.Orbit.fast_lift
#print axioms QS.PressurePlace.Orbit.spin_pole
```

ORCH provided the X257/c42 cache from job 33285112 at `045294c` and X220/spin7b from 33302533 at `2f3a7d5`. The latter passed `lake build QS.Proofs.PlaceSpinLiftSeven` and all [eight axiom checks](cluster/README.md#spin7b). The first run on `a5d969a` exposed an extra final derivative guard, a missing reassociation and a kernel timeout. The fixes were `858e27a` and `2f3a7d5`. After a scratch quota failure and a 128 GiB out-of-memory failure, the unchanged direct check passed with 4 cores and 380 GiB allocated. Build wall time was 2055.11 s, user 1708.39 s, system 489.51 s, largest process RSS 189297516 KiB. The two finite heartbeat limits have comments immediately above them. There are two harmless unused simp argument warnings at `PlaceSpinLiftSpinHigh.lean:58`. The combined audit belongs to ORCH. There is no pending run or further cluster request.

X220 retains one [generated input](../../lean-pressure/QS/Data/PlaceSpinLift.lean). It gives the thirteen multipliers specifying the differential identity and the same 986-term polynomial used in the residual and first projection. Lean computes the derivatives, products and residual directly. The raw row is shared with X257. No duplicate raw row, file-size guard or separate intermediate tables are needed. Lean combines the standard list literal blocks into a single polynomial within the file. Neither file size nor local memory dictated any split. ORCH can reconcile the single draft `PlaceSpinLift` row in the register with X257's row at integration.

[Regeneration](../../lean-pressure/gen/place_spin_lift.py) without `--emit` compared equal with SHA-256 `be0320af3e2ed3a6e5da0040bc52863aeb74f04eefd56f15f5b833cbdf6d0873`. The coefficient lint found 820 distinct coefficients, all below $2^{64}$ in absolute value, maximum two-adic valuation 13.

```sh
SW_MEM_GB=5 swarm/sw run X220 lean-pressure/gen/place_spin_lift.py
SW_MEM_GB=5 swarm/sw run X220 swarm/M173/review/lint64.py lean-pressure/QS/Data/PlaceSpinLift.lean
```
