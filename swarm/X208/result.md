# X208 · Two necessary moving geometries at P5

**22, QS.ParticularConics.** The proof of the frozen implication from
19, 20 and 21 is complete. [ParticularConics.lean](../../lean-pressure/QS/Proofs/ParticularConics.lean)
contains the independently checkable theorem `QS.ParticularConics.of_dependencies`
and the application `QS.ParticularConics.proof`. There are no open X208
lemmas. In this checkout the latter theorem still depends on three
unfinished frozen proofs, `QS.PressureRows.proof`, `QS.ParticularAlgebraicity.proof`
and `QS.ParticularPlaces.proof`. No GAP found. No proposed statement change.

## A shorter passage from 21 to 22

Write $p=p_d$ and $Y=Y_c$ as in 21. At a moving center of
an algebraic arc supplied by 20, adjoin to the usual $G=p^2+Y^2$ the function
$$
  H=K(x^2+n^2)+n^2/K,\qquad K=k^2.
$$
This $H$ is unrelated to X151's shear parameter. Statement 21 gives regular
$G$ everywhere. It also gives regular $H$ at finite $k$. Indeed over zero
write $z=Jn$ with the local sign of 21. Then
$$
  H=(x-z/K)(Kx+z)+Kn^2
$$
is bounded. Riccati and $Dk/k=L=p-x$ give
$$
  DH=2pH + 4nxY-4pn^2/K .
$$
If $H$ had a pole, $k$ would have one too. The bounded terms at infinity
give $DH/H\equiv 2p$ in the residue field. At a common pole with $Dk/k$
bounded, the power rule gives
$$
  DH/H\equiv qL,\qquad q=\operatorname{ord}(H)/\operatorname{ord}(k)>0 .
$$
But 21 gives $L\not\equiv0$ and either $2p\equiv0$ or $2p\equiv-2L$.
Thus $H$ is constant. This avoids the expansion (P2), which is outside 21.

[Curve.pole](../../lean-pressure/QS/Lib/ParticularConicPole.lean) uses
the existing MomentField order extension, uniformizer and power rule.
It converts the ambient order to a discrete place of the actual eight-germ
field. The derivative acts in the ambient Laurent field. We need neither
closure of the eight generators under differentiation nor a derivation
preserving every valuation ring.

Write $R=H/2-n^2/K$. Then
$$
 pR+nxY=0,\qquad
 R^2+n^2x^2=H^2/4-n^4,\qquad
 (p/x)^2(H^2/4-n^4)=n^2G .
$$
Here $x$ is nonzero in the field by the limit at a pole of $k$. If the
parenthesis vanishes, reality gives $p=0$. Otherwise $p/x$ has constant
square and hence is constant. A pole of $k$ identifies this constant
$b$ as $0$ for $E=-1/2$ and $1/2$ for $E=0$, where $E=B_{02}-B_{20}$.
Consequently $nY=-bR$. The proof of
[germRelations](../../lean-pressure/QS/Lib/ParticularConicInvariants.lean)
uses no common choice of the signed square root of $-1$ at different places.
It does not use the full list of infinity types, the $Y$ limit in the first
case, or the sharper zero estimates on $p-JY$.

## One signed frequency and one phase

Take $w=(1-b)n$, $a=n/w$. The profiles fix these before any restriction
to subintervals. On every moving open subinterval 19's cubic increment gives
zero residual and 20 supplies a smaller moving analytic interval. Apply 21
and the calculation above at each center. The real Taylor transfer and
[Riccati calculation](../../lean-pressure/QS/Lib/ParticularConicPatch.lean)
there give
$$
 V=K'/(2w)=-Kx/n,\quad A=K+V'/(2w),\quad 2KA=K^2+V^2+1,
 \quad \sigma=L/w,\quad \tau=I_2+(1-a)Aw-w/K.
$$
The first definitions of $V$ and $A$ make sense on the entire arc.
Differentiating the circle equation gives $2KA'=0$. Also $A'=0$ on every
open flat interval, so continuity makes $A$ constant on the connected
arc. This replaces the X85 and polar continuation steps of P.
The oscillator $K'=2wV$, $V'=-2w(K-A)$ conserves $(K-A)^2+V^2$.
At one moving point the circle identity gives $A>1$ and radius squared
$A^2-1$. Hence no open interval can be flat. The tilt and torsion
formulas extend by density. [Oscillator](../../lean-pressure/QS/Lib/ParticularConicOscillator.lean)
chooses the phase from the two signed initial values and proves equality
on the whole interval by conservation of the squared distance between
solutions. No division by $K'$ or sign restriction on $n$ occurs.

## Verification

The Lean commits are `6a65cf7` and `876ef1f`. On the latter,
`SW_MEM_GB=4 swarm/sw lean-pressure X208 check.sh` exited 0 with PASS.
It checked 136 frozen hashes, found 0 forbidden constructs, covered all
954 project files and audited 17,788 declarations. The proof dependency
row for 22 lists only 19, 20 and 21. All three are whole-proof stubs
in this checkout. The witness is outside this assignment.

To check the distinction directly, run `swarm/sw lean-pressure X208 lake lean scratch/Audit.lean`
with the following scratch module.

```lean
module
import QS.Proofs.ParticularConics

#print axioms QS.ParticularConics.of_dependencies
#print axioms QS.ParticularConics.proof
```

The first command reported `propext`, `Classical.choice`, `Quot.sound`.
The second additionally reported `sorryAx`. These checks are internal.

The worktree index is read-only to the sandboxed `swarm/sw sync X208`.
I used approved Git commands to commit the named files, then ran sync
and checked Git status separately. No frozen, witness or vacuum file changed.
