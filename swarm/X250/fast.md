# The angular branch is impossible already with N regular

**Companion 20, CLAIM with exact internal checks.** Use the chart F of
[X153](../X153/fast.md) with arbitrary constant profiles and nonzero
frequency $n$. Use the same reduced rows $Q,C,M,N$ as
[X158](../X158/algebraicity.md), so $Q=C=M=0$. In the graded frame
assume just that $z^7 N$ vanishes through order four. Then the first
and third coefficients of the normalized spin are scalar. This rules
out the required angular branch. No bound on the transcendence degree
of the coefficient field is required. In particular one can stop
using the residual hypothesis at regularity of $N$ on this frame.

## Inputs

In the launch tree use the [frame](../../lean-pressure/QS/Proofs/ParticularAlgFrame.lean)
in `QS.ParticularAlg.Fast`. Write $L$ for its coefficient
derivation over $\mathbb C$. Each coefficient is killed by a power
of $L$. Put
$$
 k=\kappa/z,\quad \kappa^2=-4,\quad
 (\mathsf X,V,U)=z(X,p-X,T),\quad
 \Delta=z\partial_z+L,\quad D=-V\Delta/z .
$$
At zero the three values are $0,1,0$. Their first coefficients are
killed by $L$. Write $Q_i,C_i,M_i,N_i$ for order $i$ after multiplying
the four rows by $z^4,z^5,z^5,z^7$, respectively.
All explicit powers following normalization of the jets are nonnegative.
The jet rule for $z^{m+1}D^m p$ or $z^{m+1}D^mT$, starting with
$\mathsf X+V$ or $U$, is $f_{m+1}=V(m+1-\Delta) f_m$.
The other equation is
$$
 V(1-\Delta)\mathsf X=\mathsf X^2+n^2z^2(1-z^4/16)-nz^3U/2 .
$$
Use [X153's indicial matrix](../X153/fast.md#jet-comparison) for this equation
and $Q,C$. At order $i$ the diagonal is
$1-i,8(i-1)(i-2)/3,(i-1)(i-3)(i-4)$ with $i$ replaced by $i+L$,
and the only extra entry is $8(i-1+L)^2/3$ in position $(2,1)$.

## Two extra coefficients at order four

On each coefficient apply $\exp(wL)$, a finite polynomial by
nilpotence. This respects products by Leibniz. Then $L$ acts as
$\partial_w$. Away from resonance a scalar pivot with constant
part nonzero determines the whole polynomial uniquely by comparing
from the top down. A simple resonance gives one free constant.
Thus verifying a polynomial solution with the specified free constants
suffices even without any prior degree bounds on its logs.

Use $A=\mathsf X_1$, $t=U_1$, $Z=V_2$, $R=U_3$, $H=U_4$ for the
values at $w=0$ of the free slots. In formulas below take row coefficients
after the exponential substitution. $N_1=-32V_1$ kills $V_1$.
At order two $\mathsf X_2=-n^2-A^2$, $U_2=0$, and the speed slot becomes
$Z+Pw$ with
$$
 P=n^2(d/2+3b_{20}-3b_{02}-3/4)+3nA b_{11}+(d/2+2)A^2
   =n^2+2A^2+5N_2/32 .
$$
Here $d=2-4b_{20}+2b_{02}-\mathrm{pp}$. Solve just Riccati, $Q,C$
through order four with $A$ still free. The new comparison is
$$
 [w^2]N_4=128P^2/5 .
$$
Hence $P=0$, $A^2=-n^2/2$. Thus $A=nS$ with a scalar $S$ satisfying
$S^2=-1/2$. Eliminate $b_{02}=b_{20}+(d-7)/12+S b_{11}$.
With $d$ used as profile coordinate no reality argument is needed.
Now the same calculation gives
$$
 [w]N_4=(16/5)n^2 t^2+\text{affine in }t,\qquad
 [w^0]N_3=(32/3)A Z+\text{polynomial in }t.
$$
Both remainders have scalar coefficients, independent of $R,H,Z$.
So $t$ and then $Z$ are scalar by algebraic closure and $A\ne0$.
The third and fourth spin coefficients have become $R+w r$ and
$H+w h$, where $r,h$ are scalar polynomials in $t$. In particular
$LR,LH$ are scalar. The small check uses none of the $M$ equations
so far.

## The two highest homogeneous parts

Through order 14 solve the same three equations in scalars and formal
$R,H$, giving both variables polynomial degree one. Map the polynomials
into the actual field at the end. Differentiation by $L$ acts by
$r\partial_R+h\partial_H$ and strictly lowers positive degree.
At order $i$ the total degree is at most $\lfloor i/3\rfloor$. This holds
for the free slots. Products preserve the bound by addition of orders,
and beyond order four the indicial matrix is invertible by a finite
series in $L$, which also preserves the bound. This argument can
start at order one, treating the resonant slots in their known form.
In particular the induced degree bound holds for the row coefficients.

Give $z^i R^a H^b$ weight $i-3(a+b)$. These weights are nonnegative.
A nonzero action of $L$ increases weight by three. Keep only weights
0 and 1 in the state, so $\Delta$ is simply Euler differentiation here.
The only explicit weight-zero term of $z^5M$ is a scalar multiple
of $\mathsf X^3$. Its contribution through weight two vanishes since
$\mathsf X$ starts in weight one, as also follows from Riccati.
Thus these two state weights suffice to evaluate weight two of $z^5 M$.

Here is the entire table through order 13, with omitted entries zero.
Each row gives the polynomial multiplying the indicated power of $z$.

| $i$ | $\mathsf X$ | $V$ | $U$ |
|---|---|---|---|
| 0 | | 1 | |
| 1 | $A$ | | $t$ |
| 3 | | | $R$ |
| 4 | | $-tR$ | $H$ |
| 6 | | $-R^2/2$ | |
| 7 | | $2AR^2/5-RH$ | |
| 10 | | $-tR^3/2$ | $2AR^3/21+R^2H/42$ |
| 12 | | $-R^4/8$ | |
| 13 | | $226AR^4/1155-11R^3H/21$ | |

Substitution in the three equations verifies the table at both weights.
The free slots agree and the indicial pivots prove uniqueness.
The $M$ equation now gives
$$
 M_8=36 A R^2-12RH+O_{\deg}(1),\qquad
 M_{14}=-34 A R^4+14 R^3 H+O_{\deg}(3),
$$
where the errors are polynomials in the two slots of the indicated
maximum total degrees. If $R$ were transcendental, the first equality
to zero would express $H$ as a rational function of $R$ with leading
part $3AR$. The second would then have leading coefficient
$(-34+42)A=8A\ne0$ in degree four. This is impossible. Equivalently,
clear the cube of the linear denominator from the second polynomial
and compare degree seven. Therefore $R$ is scalar.
[Angular.excludes](../../lean-pressure/QS/Lib/ParticularAlgCurve.lean)
applies with zero coefficient of $Z$.

## Checks and use

Run `swarm/sw run X250 swarm/X250/fast.py` at the root.
[The check](fast.py) uses [X151's rows](../X151/pole7.py) and
[X153's polynomial log jet engine](../X153/fast_space.py). It solves
and re-evaluates the low coefficients with general profiles. For
the table it verifies the entries directly, marking weight by a
variable whose cube is zero. No large system is solved. The degree
four correction uses a separate temporary variable for the log square
in the speed, cleared before introducing $S$. This distinction matters
when $P$ has not yet been set to zero.

This uses the English reduced equations. The [Lean coefficient tests](../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean)
remain to be proved, including the normalization factors of the
packed tables and the residual lift. In particular verify $N_1,N_2$
and $[w^2]N_4$ on the actual lifted row before investing in any
higher calculation. Reuse the current `fast_branch` with its degree
bound discarded. In [regular_algebraic](../../lean-pressure/QS/Proofs/ParticularAlgPositive.lean)
derive the contradiction immediately from the frame, the angular
condition and regularity from `PoleBound`. The new route bypasses
`Tests.force`, `FastPlace` and the subsequent spectral contradiction.
It still needs the pole estimate and the geometry producing F.
