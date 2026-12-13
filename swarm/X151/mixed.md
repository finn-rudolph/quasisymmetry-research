# All algebraic germs reduce to a single affine torsion

**Theorem K.** A moving real algebraic germ through level six, in the
setting of [the brief](BRIEF.md), must have
$$
 T=t+b n/k^2,\qquad t,b\in\mathbb R .
$$
Every pole of curvature has the same type. In particular
**any real analytic intrinsically periodic data which are algebraic
on a moving subarc are impossible**, by [Theorem I](affine.md).
These are exact identities and a written argument, internally checked.

We use [Theorems H](infinity.md), [I](affine.md) and [J](spin.md).
There are two remaining steps. Exclude the pole with both tilt and
spin linear in $k$. Then show different finite spin limits cannot
coexist. Both use only level 5 locally. Use the chart of Theorem I,
$$
 K=k^2,\quad y=Y^2,\quad z=1/(Yk),\quad
 x=X/z,\quad L=V/z,\quad T=U/z,\quad D=-V\,d/dz .
$$
A fast pole has $X_0=0$, linear tilt has $X_0=1$, and $V_0=1$.
Keep the definitions $B=b_{11}$, $\Delta=b_{02}-b_{20}$,
$W=nI_2$, $R=j_2/n$, $d=2-4b_{20}+2b_{02}-\mathrm{pp}$.
For linear tilt, coefficients $M_j,A_j,N_j,B_j$ here denote those
of $z^4 M,z^8 A_{42},z^7 N,z^{10} \mathcal B$.
These rows are the residuals of Theorems E, H and J with the
additional residual $\mathcal B$ obtained from $Q_4$ by
[its explicit multipliers](dropQ4.txt) in the same manner. This
subscripted $B_j$ denotes a row coefficient, never the profile $B$.

## Linear tilt with divergent spin is locally impossible

Here $y=-3711/57904$, $d=177/4$, $\Pi=0$ as in Theorem H,
and $U_0=S$, $S^2=29/(16y)-4<0$. The indicial determinant of
Riccati, $Q,C$, computed as in Theorem I, is proportional to
$$
 j(j+2)(j+3)(143492j^3-2805516j^2+16999595j-32205205).
$$
It has no positive rational root, so integer Laurent lifting applies.
Use $M_0$ for $c_{30}$. Lift Riccati, $Q,C$ at order one.
The real part of $B_1$ is a nonzero monomial multiple of $b_{11}$
in the Laurent ring of $n$. Thus $B=0$, which also gives
$c_{03}=c_{21}$. Use $M_1,N_1$ successively for $R,b_{20}$.
This gives
$$
 X_1=-1237 S W/(433569n),\qquad V_1=2 X_1,\qquad
 U_1=-57352 W/(1300707n).
$$
Lift Riccati, $Q,C$ at order two, use $M_2$ for $I_4$, then
lift Riccati, $Q,C$ at order three. All pivots are units in
$\mathbb Q(S)[n,n^{-1}]$. Write $[S]$ for the coefficient
of $S$ after reduction to degree at most one. At real profiles
it must vanish separately. The following exact combination
is a contradiction, since $N_2$ itself is real:
$$
 [S]\!\left(N_3-\frac{463232}{11133}M_3+\frac n3 A_3\right)
 -\frac{1237 W}{433569n}N_2
 = \frac{602796}{1237}n .
$$
[Linear lift](lin_full.py) and [identity](lin_kill.py).


## Mixed finite spins cannot occur

All remaining curvature poles are fast, with $y=-1/4$, or of linear
tilt with $y=-1/9,5/583$. Theorem I gives $B=0$ and fixes one common
finite limit of $T$ within each type. Suppose both types occur,
allowing the two limits to be different. Denote by $F,Z$ the fast
and linear limits multiplied by $n$, and put $C_*=3b_{20}+4c_{12}$.
The linear residue fixes $d=8+80y$, then the fast pole fixes
$\Delta=(d-7)/12$. Compare $c_{30}$, the fast $C$ at orders 3,4
and the linear $C$ at order 1. These are the equations of Theorem I
with separate limits. The resulting four equations are nonsingular
in $R,C_*,F,Z$ at each $y$. In particular
$$
 C_*+W,\quad F+W,\quad R
$$
are constants and $Z$ is affine in $W$. The entries are printed
under 'profiles' in the [transcript](mixed_cert.txt). At linear
tilt, $M_2$ fixes $I_4$ and $N_2=0$ gives the following values
of $n^4$, called 'nu' in these two profile lines.

* $y=-1/9$ gives $-67(333312W+8777)/402361344$.
* $y=5/583$ gives
  $-65(194965423488W+362101695761)
  (15388851992032640W+92323091735843783)/
  1129917517852406580844382015488$.

Continue at linear tilt with the Riccati, $Q,C$ lifts of orders
three and four, using $N_3$ to set $e_{13}=-2\Delta c_{21}$.
The lifts are nonsingular by Theorem I. In each row the Laurent
powers of $n$ at this stage are congruent modulo four. Remove
the common remainder power and put in the expression for $n^4$.
All denominator guards follow from $n\ne0$.

For $y=-1/9$ the order-four $B_4$ coefficient then equals
$97929216/(5(333312W+8777))$, impossible.
For $y=5/583$ it gives
$$
 128309279747958144W+109269801340288512 b_{20}
 +1249287930886411445=0 .
$$
Use this value in $M_4$ and
$A_4\,\partial_{e_{04}}N_4-N_4\,\partial_{e_{04}}A_4$.
The two numerators are cubics in $W$ alone with constant gcd.
This is an exact contradiction.

Theorem J removed the bounded-tilt divergent-spin poles and X87
removed the all-bounded poles. Thus all poles have one finite
spin limit $t$ and $T=t+O(1/K)$ by Theorem I. By Theorems D,H
$K(T-t)$ has no other poles. Compactness now gives $T=t+bn/K$
for a real $b$, as asserted.

## Replay

Run `SW_MEM_GB=2 swarm/sw run X151 swarm/X151/mixed_cert.py`
from the repository root. [Verifier](mixed_cert.py) and
[exact output](mixed_cert.txt). This rebuilds the residuals
from the X87 exporter using [pole7.py](pole7.py).
[Finite mixed case](lin_mix.py). No saved Taylor jets or scratch
files are required.

