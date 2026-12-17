# X283 · Exceptional phase obstructions in companion 25

## Results

* `QS.ClockCurve.Curve.Common.multiple` is proved. Laurent A puts every pole over K = 0. This proof works independently of the profile value d₀ = 33/16. Lean reports the retained hypothesis `hd` as unused.
* `QS.ClockCurve.Curve.Common.residue` is proved with rational A and d₀ = 3. This proof establishes the needed zero-place alternatives directly, removing the dependency on `first_zero` from the interim proof at 6a27206.

No new or inherited open obligations in either proof. No GAP found, no proposed frozen changes. Both proofs use only B = 0 from IrregularAt. The tests do not involve X282's C42/C43 combination. No generated tables or certificate writer are needed. All finite checks reduce the existing inputs in Lean's kernel.

## Verification

Internally checked at `9aaf4b1e6fd1f7ba6d6cf5f63ea098c6c89f80dc` on lane X283. Ran `SW_MEM_GB=5 swarm/sw lean-pressure X283 lake build QS.Proofs.ClockCurveExclusionBranch` successfully. For the axiom check I ran `SW_MEM_GB=5 swarm/sw lean-pressure X283 lake lean scratch/X283.lean` with the following contents.

```lean
import QS.Proofs.ClockCurveExclusionBranch
import QS.Lib.ClockPhaseBranches

open QS.ClockCurve.Curve
#print axioms Common.multiple
#print axioms Common.residue
#print axioms PhaseTest.Frame.multiple
#print axioms PhaseTest.Frame.residue
#print axioms PhaseTest.exclude
#print axioms PhaseTest.zero_test
#print axioms PhaseTest.unit_test
#print axioms QS.ClockCurve.PhaseSlow.slow_test
```

All eight closures contain only `propext`, `Classical.choice` and `Quot.sound`. This is a targeted check per the pressure guide. The surrounding companion 25 still has other obligations. No full audit or comparator was run.

## Argument

The entry points are [ClockPhaseBranches](../../lean-pressure/QS/Lib/ClockPhaseBranches.lean) and [ClockPhaseGlobal](../../lean-pressure/QS/Lib/ClockPhaseGlobal.lean). Neither proof needs the value of the first oscillator at a pole, the M,N rows, or the second-order expansion (7) of [X152](../X152/exception.md#use-the-phase-of-the-first-oscillator).

Use $D$ for arclength differentiation, $\delta=D/n$ and $K=k^2$. A bad place is a pole of $F$ at finite nonzero $z$. Laurent $K,G$ are regular there. For rational $A$ all of $x,p,Y,F$ are rational in $z$, and $D$ preserves regularity in this rational subfield. At each bad place choose $j^2=-1$ so $q=p-jY$ is the small component. The factorization $G=q(p+jY)$ gives bounded $Z=q/K$. At a zero of $K$ the key step is to exclude $Kp\to0$. Otherwise the speed identity bounds $A$, Riccati gives $A\to j$ for a choice of sign and $DK$ is a unit. Thus $(A-j)/K$ is regular, impossible at an $F$ pole. See ClockPhaseShift.

Put $s=x-jn/K$. The exact identity
$$Ds=s^2+n^2+2jnZ$$
shows that $t=1/s$ vanishes with $Dt\to-1$. For any rational function $T$ vanishing simply there, $s+DT/T$ is regular. Hence for $J=A+K\delta T/T$ both $J$ and $(J^2+1)/K$ are regular. This works over a multiple zero without taking a logarithmic derivative of $K$ as a simple local parameter. See ClockPhaseLocal and ClockPhaseRemoval.

The local tests in ClockPhaseFaces, ClockPhaseUnit, ClockPhaseZero and ClockPhaseSlowResult give the inputs of PhaseTest.Tests.

* For Laurent $A$, every pole lies over $K=0$. No value of $d_0$ is needed.
* For $d_0=3$, every bad place has $K\to4I_2^2$. The unit test uses Q2 and C. At either a simple or a multiple zero the corresponding test forces $I_2=0$.
* Except over a multiple zero of $K$, the tests also give $G,Z\to0$.

Reality pairs each pole over $a$ with one over $1/\bar a$. These points are distinct by the sign condition. For one pair take $T=\bar a z+a/z-c_0$, $c_0=1+|a|^2$. The end comparison makes $J$ at most linear in the harmonics and $J^2+1=eK$ for a nonzero real constant $e$. At a multiple zero this forces an imaginary value and zero derivative for $J$, impossible off the circle. Otherwise put $f=(J-j)/K$. Shifted Riccati gives
$$T(\delta f-f^2)+c_0+2(\delta T)f=2jTZ/n.$$
At the pole this fixes $f$, and differentiation using $Z\to0$ gives $\delta f=-f^2$ there. Since $(J+j)f=e$, the value of $J$ is imaginary and $\delta J=e$ there. The real first harmonic is therefore $J=-(e/c_0)\delta T$. Substitution gives $q=0$ identically, contradicting the pole of $p$. See ClockPhaseEnds, ClockPhaseLine, ClockPhaseRiccati and ClockPhaseSingle.

For two pairs, dividing $K-K_0$ by the two real linear factors gives a nonzero constant by the end bounds. These four simple roots exhaust the poles. The same comparison for $G-g(K-K_0)$ gives $L=2$. With $T=K-K_0$ and $X=rz+\bar r/z+2$, $U=\delta X$, the end terms now give
$$n^2K=gX^2+d,\qquad n^2J=gXU+e$$
with $d,e$ real. Subtract the divisible part of $n^4(J^2+1)$ and divide the remainder by $K$. This is regular everywhere and has limit $2ien^2$ at infinity, so reality forces $e=0$. The linear part then forces $d=0$ and the constant part gives $n^4=0$. See ClockPhaseTwo, ClockPhaseReverse, ClockPhaseChart and ClockPhaseRemainder.

## Reuse for X289

[ClockPhaseChecks](../../lean-pressure/QS/Lib/ClockPhaseChecks.lean) moves all six oscillators out of the signed slots and checks Q2, C and C32 with the original inputs. [ClockPhaseFaces](../../lean-pressure/QS/Lib/ClockPhaseFaces.lean) has the simple-zero test in the second residue chart, with $m=-DK/(2jn)$ evaluated at the zero and $q/K\to jnZ_0$. For $m(m+1)\ne0$ the two normalized equations are
$$I_2^2-3jB+(2m-2)n^2 Z_0=0,\qquad
(3m+5)(I_2^2-3jB)+(6m^2-164m-10)n^2 Z_0=0.$$
The determinant after removing $n^2$ is $-168m$. This test needs only the indicated scaled jet limits and $j^2=-1$.

For the slow branch [ClockPhaseSlowChecks](../../lean-pressure/QS/Lib/ClockPhaseSlowChecks.lean) and [ClockPhaseSlowRead](../../lean-pressure/QS/Lib/ClockPhaseSlowRead.lean) give exact identities before any rationality assumption. Use $P=DK/(2K)$, $Z=q/K$, $H=3B+jI_2^2-2nZ$. With the repository's integer row scalings, after removing the shared factor 64 from Tilt.full, the identities with the checked remainder bounds are
$$KQ_2=4nsH+O(1),$$
$$C_{32}-\mathrm{Tilt.mult}\,Q_2-16j DQ_2=
-672ns^3Z + (12s^3-72s^2P-32s(P^2+DP))H+O(t^{-2}).$$
Here $\mathrm{Tilt.mult}=-22js+6b_{02}/n+6I_2+3\,\mathrm{pp}/n-11Ks^2/n$. The checks directly bound the lower terms at weights $-1,1,1+i,0$ on $k,s,D^iP,D^iZ$ respectively, with regular oscillators. Thus the vanishing conclusion applies whenever $t=1/s$ is small, $k/t$ and $t^{i+1}D^iP$ are regular, and $Z$ and its required derivatives are regular. First $H\to0$, then $Z\to0$, hence $I_2=0$ if $B=0$.

The order assumptions are important. Here rationality in $z$ proves that $D$ preserves regularity, including that of the derivatives of $Z$. At ramified zeros of general algebraic functions that step would require a separate estimate. The identities could be reused with different weights by checking those bounds separately. The global argument also assumes Laurent $G$, so it does not supply first_zero's initial boundedness estimates.
