# X206 · Fixed nonzero modes at zero pairing

No GAP found. No proposed change to a frozen statement.

## Result

* Proved [`QS.zeroJoin_fixed_mode`](../../lean-pressure/QS/Proofs/ZeroJoinFixed.lean) with its original signature. The same radius works for both signs and every fixed nonzero integer frequency. The width threshold may depend on the radius, sign, frequency and tolerance.
* Separated the setting from the two downstream estimates. [ZeroJoinEstimates](../../lean-pressure/QS/Proofs/ZeroJoinEstimates.lean) retains the setting. [ZeroJoinLocal](../../lean-pressure/QS/Proofs/ZeroJoinLocal.lean) imports both downstream estimates. [ZeroJoinHigh](../../lean-pressure/QS/Proofs/ZeroJoinHigh.lean) retains the original statement and placeholder of `QS.zeroJoin_high_modes` for X207. That is the remaining dependency of `QS.ZeroPairingJoin.proof`. Witnesses and frozen modules are untouched.

## Route

I used [X197's inputs](../X197/result.md), [M250's reduction](../M250/result.md) and [X155 §§1–3](../X155/continuation.md) with [review §2](../X155/REVIEW.md). The main changes are the six variables, compactness argument and return test.

Write $\lambda=i n$, $s_0=Xu$, $U=A s_0$. The state is $(a,d,u,w,h,U)$ with $w=Xa$. The modes use the same signed frame and scalar Fourier convention as X197. [ZeroJoinFixedModes](../../lean-pressure/QS/Proofs/ZeroJoinFixedModes.lean) differentiates the integral in equivariant directions and gives the multiplier $\lambda$ for the angular derivative.

On a bad slab take $M$ to be the maximum of $F$ and the largest state norm, using the max norm on six complex coordinates. If the state exceeds $\eta F$ anywhere, $M>0$ and the normalized state at a maximizing point has norm at least $\min(1,\eta)$. This works also for $F=0$. [ZeroJoinFixedNormalize](../../lean-pressure/QS/Proofs/ZeroJoinFixedNormalize.lean) takes an ultrafilter through arbitrarily small bad widths. Every moving point in the compact slabs has a limiting position on the join and a limiting normalized state along this same ultrafilter. In products below each mode is divided by $M$ separately.

The transverse rows have bounded limits at every selection of points. For either $a$ or $d$, maximize a real projection of the normalized mode minus a large multiple of signed flux distance on the slab. At a positive maximum the direction $-\tau X$ back to the join contradicts the derivative bound. Both modes therefore tend to zero. This handles the two boundary levels, using the joining value at the first. See [ZeroJoinFixedTransverse](../../lean-pressure/QS/Proofs/ZeroJoinFixedTransverse.lean).

The [first-order rows](../../lean-pressure/QS/Proofs/ZeroJoinFixedRows.lean) and [commuted equations](../../lean-pressure/QS/Proofs/ZeroJoinFixedCommute.lean) now give the limiting right sides

$$
 Tu=Th=TU=0,\qquad
 Td=-\rho(bw+h+U),\qquad Tw=-\ell k\lambda u,\qquad
 Ts_0=I'\lambda(-bw-2A'u-2U).
$$

Here $A'$ is the derivative of the pairing profile in the primitive. The only potentially large part of $XQ$ comes from $D s_0$. In $X(\omega Q)$ it has factor $A I'$ and becomes $I' D U$. The bracket correction for $TX$ is $-\ell k T$.

### Selecting extrema

[ZeroJoinFixedChart](../../lean-pressure/QS/Proofs/ZeroJoinFixedChart.lean) uses the local coordinates $\langle y,T(x)\rangle$, $\psi(y)$ and $\langle E(y),o-x\rangle$. The last differential at the centre is $\langle E(x),dy\rangle$ since $\langle E(y),y-o\rangle=0$. In the basis $T(x),X(x),E(x)$ the chart has identity derivative there. The inverse image of a short straight segment between points at fixed $\psi,E$ stays in the slab and has velocity a bounded multiple of $T$. This controls the oscillation of $u,h,U$ in a chart by their vanishing tangent derivatives.

For any moving point, restrict to its compact slice with the same $\psi,E$. In a common chart all selections from the slice have the same limiting triple $(u,h,U)$. A finite subcover of the compact joining level therefore gives only finitely many possible limiting triples for that slice. Each one is isolated. Cut the slice down by a small closed ball around the desired triple. The cut is inactive at selected extrema for small widths along the ultrafilter. A short integral curve of $T$ through the extremum remains in the slice. Thus [`Pick.critical`](../../lean-pressure/QS/Proofs/ZeroJoinFixedSelect.lean) gives a point with the same limiting triple and zero tangent derivative of any smooth real test, without requiring a parametrization of the entire meridian.

For a mode tending to zero, subtract squared distances in position and normalized $w$ from a real projection of the mode before maximizing. This also preserves the limiting position and $w$, with vanishing derivative of the penalty. Hence any limiting tangent derivative determined by these data vanishes. [ZeroJoinFixedCritical](../../lean-pressure/QS/Proofs/ZeroJoinFixedCritical.lean) applies this principle in [ZeroJoinFixedBalance](../../lean-pressure/QS/Proofs/ZeroJoinFixedBalance.lean) first to $d$, then to $bw+h+U$. It gives $bw+h+U=0$ and
$$
 k\lambda u+\rho g(h+U)=0.
$$

### Return conditions

[ZeroJoinFixedPeriod](../../lean-pressure/QS/Proofs/ZeroJoinFixedPeriod.lean) uses the extrema of real projections of $s_0$ and $s_0 h$ on the selected compact slice. Neither test needs to stay bounded as the width shrinks. If the limiting derivative is $I'\lambda c$ for a constant $c$ determined by the triple, project onto $\lambda c$. Its derivative must vanish at the selected extremum, forcing $c=0$ since $I'>0$ and $n\ne0$.

1. Testing the unweighted $s_0$ gives $h-U=2A'u$. In particular the limiting $Ts_0$ is zero.
2. In $T(s_0 h)$ the first term tends to zero. The exact transport row gives $s_0 Th=-I'\lambda U h+s_0\mathcal E_h$. The last term tends to zero by the unnormalized orders $F^{3/4}$ and $F^{7/4}$ divided by $M^2$ with $M\ge F$. This proves $U h=0$ with no division by $A$. The argument replaces the phase-shift estimate and does not need the stronger unnormalized bound on $A h$.

Finally maximize $\langle x,T(x)\rangle$ on the slice to obtain $1+k\langle x,N\rangle=0$ at the limit. At that point the imaginary coefficient $k i n$ cannot cancel a real coefficient since $h+U=\pm2A'u$. Thus the triple vanishes, and so does $w$. [ZeroJoinFixedVanishing](../../lean-pressure/QS/Proofs/ZeroJoinFixedVanishing.lean) contradicts the maximizing lower bound. The stronger six-mode estimate `Family.state_small` transfers by $y=a+Lu$ and `Inputs.transfer` to every componentwise bound in the statement.

## Verification

At `de82aef` with Lean changes through `9e3fa16`, `LEAN_NUM_THREADS=1 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure X206 check.sh` passed, exit 0. The build completed 9,902 jobs. All 136 frozen hashes matched and the forbidden-construct scan was clean. The audit checked 25,543 declarations. I filtered the audit by module prefix `QS.Proofs.ZeroJoinFixed`. All 292 declarations in 16 modules use at most `propext`, `Classical.choice` and `Quot.sound`, including the target and both period identities. I compared the target signature and the high-mode declaration with the launch revision `641fa98`. The latter is identical including its placeholder. The reported status of 34 is exactly `sorry: QS.zeroJoin_high_modes`. Its witness is proved. This is an internal Lean check.

The sandbox mounted the Git worktree index read-only. The approved Git commands committed the named files directly. I ran `swarm/sw sync X206` after the direct commits and checked the worktree for outstanding changes. The wrapper's own staging step reports the read-only index even on a clean tree.
