# X284 · Isolated spin direction

Both assigned lemmas are proved in Lean. No GAP found, no changes
proposed to frozen statements, and no new or inherited admissions
in either axiom closure. Checks are internal.

| Companion | Result | Consumer |
|---|---|---|
| 20 | [`QS.ParticularAlg.Fast.Branch.Isolated.exclude`](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean) proved as stated | Pole tests |
| 13 | [`QS.RankTransverse.V.Path.isolated`](../../lean-pressure/QS/Proofs/TransverseIsolated.lean) proved, with the more general `Correct.isolated` in the same file | Fourth alternative of `Fast.Chart.exceptional` in `Path.no_other` |

For 13 import `QS.Proofs.TransverseIsolated`. After unpacking `Other`,
the application is `h.isolated q hw hn hp hu hx ha hb hs`. Here `q` is
`Fast.Generic`, `hw hn hp` are the choice of W, its nonvanishing and
negative order, and the remaining inputs are smallness of u, x, a, b and s.
The cases W equal to X, $\alpha$ or $\beta$ contradict smallness of 1. This leaves T.
The proof needs neither the separate boundedness hypothesis nor
transcendence of G, the surface bound, or a particular square root of −1.
The overall `Path.no_other` and the other open tests in 20 are outside this
assignment and unchanged.

## Route and guards

Both companions use [Spin.exclude](../../lean-pressure/QS/Lib/AlgIsolatedSecond.lean).
The proof follows [X153 P](../X153/directions.md#the-isolated-direction-v1-xuabs0)
through the two leading systems. It replaces the implicit function argument
and the ideal and minor calculations. There are no new data tables.

### Entering the chart

Use $c=1/T$, $\delta =cD$, $(x,u,a,b)=c(X,p,\alpha,\beta)$, $s=c^2D\beta$ and $z=cN$.
Here $N$ is the frequency divided by squared curvature in 20, and $r$
in 13. It has order zero and is nonzero. The scaled reciprocal norm is
controlled by $1+u^2$, a unit since $u$ is small. The common
[Orbit](../../lean-pressure/QS/Lib/AlgIsolatedOrbit.lean) accepts a
Riccati remainder $W$ in degree zero for $DX=X^2+2NT+W$.

* For 20, [AlgIsolatedParticular](../../lean-pressure/QS/Proofs/AlgIsolatedParticular.lean)
  applies `Conic20.orbit` to the particular Laurent solution. The extra Fourier
  slots remain present. [AlgIsolatedChecks](../../lean-pressure/QS/Proofs/AlgIsolatedChecks.lean)
  checks four short identities directly on the lowered rows by kernel reduction.
  [AlgIsolatedLayers](../../lean-pressure/QS/Proofs/AlgIsolatedLayers.lean)
  accounts for the guard $24x_{43}(p^2+T^2)=1$ and the factor $24^k$ of each
  lowering. Terms with slot 43 have a factor $c^2$. The two corrections in
  the radial and angular rows are $36N$ and $-2880N$ before dividing by 12
  and 288. After removing the inverse curvature squared, the coefficient
  $-1285632N$ of $c$ in pressure cancels the radial contribution $428544\cdot 3N$.
  See [Frame.pressureRow](../../lean-pressure/QS/Proofs/AlgIsolatedRows.lean).
* For 13, [TransverseIsolatedGrade](../../lean-pressure/QS/Proofs/TransverseIsolatedGrade.lean)
  records the ordinary scaling degree and the minimum number of small factors
  at the same time. It uses `radialIdentity`, `angularLow`, and `accelerationLow`
  from the corrected equations. In [TransverseIsolatedRows](../../lean-pressure/QS/Proofs/TransverseIsolatedRows.lean)
  the angular coefficient is $4\cdot 3-22=-10$. In
  [TransverseIsolatedPressure](../../lean-pressure/QS/Proofs/TransverseIsolatedPressure.lean)
  the pressure coefficient vanishes by $124\cdot 3-372=0$. Both checks expand
  the original rows on the polar jets and grade the remainder. The method
  adapts the calculations in `TransversePolarC` and `TransversePolarM` and
  needs only the indicated parts of the next homogeneous layer. It does
  not use any C42/C43 combination from X282.

### Differential comparisons

Take the ideal of the six small coordinates. The degree zero ring includes
the norm guard and bounded coefficients with logarithmic rates proportional
to $u-x$. [Rows.diff_aux](../../lean-pressure/QS/Lib/AlgIsolatedChart.lean)
first proves preservation of ideal powers. The pressure row gives $b$
quadratic. Successive differentiation gives $s$ and then $z$ quadratic.
Now $\delta$ raises powers, so $s$ is cubic. At the improved weights pressure
gives X153's $R_2=0$ modulo cubes. This weaker precision suffices since the
angular error beyond the specified terms is $z$ times a quadratic.

Choose a nonzero scale $\rho$ of least order among the six coordinates.
It must be one of $x,u,a$. For an expression $f$ of degree $n$, form a
Taylor series whose $j$th derivative at zero is the residue of
$\delta^j f/(t\rho^{n+j})$. First use $t=1$. The second comparison uses $t$ of
least order among the nonzero elements of $x^2,xa,z,\rho^4$. In both cases
the scales enter **after** differentiation.
[Scale](../../lean-pressure/QS/Lib/AlgIsolatedScale.lean) proves bounds
for every jet, using a differential module on $x^2,xa,z$ at the second scale.
[Lead.mul](../../lean-pressure/QS/Lib/AlgIsolatedSeries.lean) proves the
product rule for the series. Their Laurent field allows division by any
nonzero series. No derivation on the residue field is assumed.

1. [First.vanish](../../lean-pressure/QS/Lib/AlgIsolatedComparison.lean)
   eliminates the leading tilt and $z$ as entire series. For nonzero tilt
   divide $U,A$ by it and $Z$ by its square, and rescale the derivation.
   The angular constraint gives $10Z=-(5+13A)$ in these ratios.
   Its derivative gives $(1040A+330)U=1456A^2+1517A+395$. A further
   derivative eliminates $U$ after multiplication, giving a nonzero
   polynomial of degree five in $A$. Separability makes $A$ stationary.
   The linear coefficient cannot vanish by substitution. Thus $U,Z$
   are stationary too, contradicting the two rate equations on each
   factor of $(13A+5)(10+31A-10U)=0$.
2. The second system keeps $L,P,Z,M$ for $x^2,xa,z,\rho^4$ divided by $t$.
   At least one survives. The product identity gives $LA=0$ even when $A$
   is zero. `First.quartic` computes the pure fourth degree term from the
   first motion via `defect`. For $A=0$, $U$ is nonzero. Divide the
   derivation by $U$. The four modes $L,P+L/4,Z,MU^4$ have distinct
   rates $0,2,-2,16$. Otherwise $L=0$ and we divide by $A$, using
   $U/A$ and $MA^4$. Eliminating $P$ gives a linear equation on $Z$ with
   coefficient $5U/A-7$. The case $M=0$ is checked separately.
   For nonzero $M$, eliminating $Z/(MA^4)$ by multiplication produces
   a nonzero polynomial of degree seven in $U/A$, hence stationarity.
   The rate equation rules out $U/A=7/5$ before cancellation. In both
   cases all four modes must vanish, a contradiction.

The short algebraic eliminations are in
[AlgIsolatedTests](../../lean-pressure/QS/Lib/AlgIsolatedTests.lean).
The differential tests work in characteristic zero over any field of
constants. They may also be used independently of the valuation argument.

## Verification

The code revision is `0093b396d817e44e8bc5f5189099e7e4cd174019`.
Both targeted commands passed on this code.

```sh
SW_TIMEOUT=2400 SW_MEM_GB=5 swarm/sw lean-pressure X284 lake build QS.Proofs.AlgFastBranchPoleTests QS.Proofs.TransverseIsolated
SW_TIMEOUT=2400 SW_MEM_GB=5 swarm/sw lean-pressure X284 lake lean scratch/X284.lean
```

The corrected M check built in 511 seconds. The path wrapper has the
usual linter warning on the concrete `[CharZero LField]` parameter, matching
`Path`. No global instance was added. The scratch check below reproduced
the branch application. All eight axiom queries returned just
`propext`, `Classical.choice`, and `Quot.sound`.

```lean
module

import QS.Proofs.AlgFastBranchPoleTests
import QS.Proofs.AlgIsolatedParticular
import QS.Proofs.TransverseIsolated
import QS.Lib.AlgIsolatedSecond

#print axioms QS.Spin.first_test
#print axioms QS.Spin.second_test
#print axioms QS.Spin.exclude
#print axioms QS.Conic20.isolated
#print axioms QS.ParticularAlg.Fast.Branch.Isolated.exclude
#print axioms QS.RankTransverse.V.Fast.Projective.Isolated.Setup.filtered
#print axioms QS.RankTransverse.V.Correct.isolated
#print axioms QS.RankTransverse.V.Path.isolated

namespace QS.RankTransverse.V

variable [CharZero LField]

example {z : Jet LField} {J : LField} {v : QS.MixedArc.Place LField} (h : Path z)
    (q : Fast.Generic z J v) (g : Fast.Other z v)
    (first : ∀ w, (Fast.chart z w).conic v → False)
    (second : ∀ w, v.Small (Fast.chart z w).t 0 → False) : False := by
  obtain ⟨W,hw,hn,hp,_,hu,hc|⟨_,ht,_⟩|⟨ht,_⟩|⟨hx,ha,hb,hs⟩⟩ := g
  · exact first W hc
  · exact second W ht
  · exact second W ht
  exact h.isolated q hw hn hp hu hx ha hb hs

end QS.RankTransverse.V
```

The sandbox made the worktree Git index read-only to the sync script.
Named commits were made with the permitted Git commands, then
`swarm/sw sync X284` ran with a temporary copy of the clean index.
