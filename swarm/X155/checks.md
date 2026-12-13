# Internal algebra controls

These are supporting **exact** tests. The [proof](continuation.md) uses written calculations for arbitrary smooth data. All checks here are internal.

## Free coefficient identities

[check_rows.py](check_rows.py) expands the cylindrical strain equations and commutators, applying the rules $Tc=qc$, $T\rho=t\rho$, $X\rho=-cz\rho$, $TA=0$ and $XA=A'$. Derivatives left unconstrained in a check are formal symbols. The script checks the low-mode terms, absence of negative powers of $A$, scaled leading coefficients (17), fast row (18), and cancellation (19). See [check_rows.txt](check_rows.txt).

## Full determinant in different coordinates

[check_det.py](check_det.py) starts afresh in orthogonal plane coordinates $(x,\theta)$, with $x=\psi-\psi_0$, $X=\partial_x$, $T=a^{-1}\partial_\theta$ and metric
$$
 \ell^2 dx^2+a^2d\theta^2+\rho^2d\phi^2.
$$
Here $a$ is the angular scale factor. With $T=(C,S)$ and $N=(-S,C)$ in the plane, generate Taylor jets using
$$
 \rho_x=-\ell S,\qquad a_x=-\ell k a,\quad
 C_x=-S T\ell,\quad S_x=C T\ell,\qquad
 b_x=b\ell k-\frac{\mathcal P'+AA'/\rho^2}{b}.
$$
The first four relations come from the commuting mixed derivatives of the plane map, and the last is (22). The input meridian is $\rho=4+2\cos\theta,\ Z=-2\sin\theta$ near $\cos\theta=3/5,\ \sin\theta=4/5$. The ordinary speed is $2+\sin\theta$. The shear test sets $b=17/\rho^2$. The ratio test prescribes $\partial_\theta\log b=-1/\rho$ locally with initial $b=2$, so $\rho g/k=1$ on the arc. This last germ deliberately lacks periodic strength. The tuples in the output give the speed choice, the constant through quadratic coefficients of $A(x)$, and the constant $\mathcal P'$. They are only controls of the formulas on local jets.

Write $v=(d/\ell,f/a,u)$ in this coordinate basis, $y=f+Au/b$. The second implementation uses the coordinate Lie derivative and divergence, $\partial_\theta$ in place of $P$, $e_{\rm new}=\partial_\theta d$, $s_{\rm new}=u_x$, $w_{\rm new}=h_x+A u_{xx}$, and ordinary commuting partials. It directly forms the determinant over $\mathbb Q[D]$ and, for the two exceptional geometries, its transverse Taylor coefficients by exterior products. Conversion to the main proof multiplies its predicted determinant by $a^{43}$ to compare to this version. In fact $e_{\rm old}=e_{\rm new}/a+\omega Dd$ and the shifts in $s,w$ are triangular, so the old-from-new column map has determinant $1/a$. The commutator on $e_{\rm old}$ is $a^{-2}$ times the coordinate commutator on $e_{\rm new}$, since the lower commutators are already imposed. The $j$-th further row gains $a^{-j}$ up to earlier rows. Thus the power for the new determinant is $\sum_{j=0}^7(2+j)-1=43$.

[Output](check_det.txt) at both Taylor caps has identical polynomial hashes. Ordinary points have degree 21. The shear test has degrees $19,19,19,19,21$ at transverse orders zero through four. The ratio test gives the zero polynomial (degree printed as $-1$), degree 19, then degree 21. In every case the first nonzero coefficient of $D^{21}$ agrees exactly with the two-factor formula. All computed polynomials are divisible by $D^2(D^2+1)^2$, a check against the rigid motions. In particular an argument that required the entire angular polynomial to be nonzero at the initial point would fail on the local ratio data.

The highest flux coefficient read is order four. Geometry enters with one derivative in the initial rows, at most two further transverse differentiations before the final constraint, and only tangential differentiations thereafter. The generator uses one meridional derivative per radial step. The runs keep transverse orders through 8 and 10 and meridional orders through 20 and 24, respectively. The second run checks stability of every coefficient read under increasing both caps. These finite tests have no independent referee status.

## Single-leaf calculation

[check_leaf.py](check_leaf.py) tests the orders in [one_leaf.md §§2–3](one_leaf.md#2-the-speed-of-the-generator-on-this-torus) from the coordinate formula for the Lie derivative. It treats the initial speed separately. For the induction it replaces $x^j$ by $Z$, differentiates using $Z_x=jZ/x$, divides out each stated leading monomial and checks that the denominator is independent of $x,Z$. Thus reading the constant terms is legitimate for every $j\ge1$, including the first nonlinear step. [The output](check_leaf.txt) covers the tangencies and pairing terms used in the calculation as well as the strain components.

## Reproduction from the root

~~~sh
SW_MEM_GB=2 swarm/sw run X155 swarm/X155/check_rows.py > swarm/X155/check_rows.txt
SW_MEM_GB=2 swarm/sw run X155 swarm/X155/check_leaf.py > swarm/X155/check_leaf.txt
(
  SW_MEM_GB=2 swarm/sw run X155 swarm/X155/check_det.py &&
  SW_MEM_GB=2 swarm/sw run X155 swarm/X155/check_det.py --extra 2
) > swarm/X155/check_det.txt
diff <(sed -n '2,8p' swarm/X155/check_det.txt) <(sed -n '10,16p' swarm/X155/check_det.txt)
~~~
