# Internal verification from Cartesian equations

**Exact computation, internally checked.** This is an additional
test of the algebra entering [the proof](proof.md). It is separate
from the degree-one clock-pole calculation in [critical.md](critical.md).
Run from the repository root

    SW_THREADS=1 swarm/sw run X160 -u swarm/X160/audit.py

The [transcript](audit.txt) covers all the steps below. This audit
does not reprove the input theorems of X152 or serve as a referee.
The first two steps can also be run alone with
[cartesian.py](cartesian.py), giving [this output](cartesian.txt).

## 1. Reconstruct the unreduced disk equations

[cartesian.py](cartesian.py) uses both Cartesian disk variables and
the two homogeneous components of the covector residual
$$
 R_x=W\cdot X_x-S_{\rm disk}(x\beta-y I/q),\quad
 R_y=W\cdot X_y-S_{\rm disk}(y\beta+x I/q)
$$
in the notation of [X152 section 1](../X152/axis.md). The variables
$x,y$ in this paragraph are disk coordinates and $X$ is the map.
Recompute $S_{\rm disk}=H_{\rm disk}/b^2$, $H_{{\rm disk},\psi}=
-p_\psi\langle S_{\rm disk}\rangle$ and $\beta$ through the needed
degrees. The angular primitive uses $-R_\theta$, $-R_\theta/4$,
$-(R_\theta^3+10R_\theta)/9$ at degrees one, two and three. The
script checks the transport equation with all oscillators and
the initial tilt equation. The axial component and determinant are
computed on homogeneous triples in the moving Frenet frame.

At each degree $m$ eliminate the tangent term by the radial
contraction, fix the normal term by the axial equation, integrate
the determinant in $y$, then keep independent symbols for the free
binormal coefficient and its derivative. Compute
$$
   [\partial_x R_y-\partial_y R_x]_{m-1}/(m+1).
$$
This is the same obstruction as in the angular formula by Euler's
identity. The extra tangent term of degree $m+1$ has curl zero.
Solve the $x^{m-2}y$ coefficient, substitute its solution and
derivative, and separately rebuild the residual from the updated
triples. All coefficients of $Q_2,C_{32},Q_3,C_{42},C_{43},Q_4$
agree with the meridian implementation, before any leading-weight
or phase substitutions.

## 2. Certify the reduced equations

Switch back to the tilt $x=-n\sigma$ and $p,Y$ of the brief.
The reduced $\mathcal Q$ is $Q_2$. Use the pivot
$$
          [D^{i+2}p] D^i Q_2=8p/3,\qquad 0\le i\le4 ,
$$
where the highest jet occurs only linearly. Independently of the
degree-lowering algorithm in transfer.py, eliminate the $p$ jets
in descending order from each of
$$
\begin{aligned}
 &\mathcal C-C_{32},\\
 &\mathcal M-Q_3-2x(D C_{32}-2p C_{32})/n
      +(14n/k^4-16Y/k^2-4 I_2/k^2-2n)\mathcal C,\\
 &\mathcal N-C_{43}+(k^2/15)\big(
    ((-16x^2 p-8x Dp)/n+n(4x-8p))\mathcal C\\
 &\hspace{34mm} +((15x^2-8xp)/n+13 n)D\mathcal C
      +(6x/n)D^2\mathcal C+4(p\mathcal M-D\mathcal M)\big).
\end{aligned}
$$
The divisions of the high-jet coefficients by $p$ are all exact,
and the three remainders are identically zero. In particular the
proof does not rely on a rank decision used to discover the
multipliers of the last row.

## 3. Check scales and truncation by reversing the order of operations

[audit.py](audit.py) works directly with these unsigned polynomials.
Introduce free speed and norm scalars $v,w_0$. Substitute
$$
 D^i p=(jn v)^{i+1}P_i,\qquad
 D^i Y=n(jn)^i(v^{i+1}P_i-v^{i-1}w_0 Q_i),
$$
and $x=jn(S+1/K)$. For the three growing columns use
$$
 a=(jn)^3 v w_0 A'/K,\qquad
 d=j(jn)^5 v^3 w_0 F'/K,\qquad c_3=(jn)^7 v^5 w_0 L .
$$
Here $A=-(S+e)A'$, $F=-(S+e)F'$. The opposite and lower phases
are handled by the distinct unspecialized bounds in
[scales.md](scales.md). Collect Laurent coefficients of
$v^a w_0^b K^k$ after applying the row multipliers and dividing by
$(jn)^{d_0+2}v^{d_0} w_0$. Only $-a-2b=2k$ can contribute to an
initial form for $0<\beta\le g\le2m$ since the full vertex
$g=\beta=2m$ lies on every possible such face. The corresponding
block has powers $b+k,k$ of $\kappa,H$, and includes a factor
$n^{2k}$. All blocks match the primary implementation.

For [Proposition 3](exceptional.md), first differentiate the
**unscaled** multiplied polynomials, including the $K$ factor on
$\mathcal M$. Apply the same direct substitution, replacing $d_0$
by $d_0+i$ for the $i$th derivative, and set $w_0=v^2$, $v=1/c$.
For $-a-2b=2h+r$, $r=0,1$, the monomial of the preceding paragraph
becomes
$$
                 c^r(n^2 H)^h((S+e)\ell)^{h-k}.
$$
All remaining powers are nonnegative. Retain total degree through
two in $c,H,\ell,F,L$. All nineteen polynomials, up to seven jets,
agree with the calculation which truncates **before** differentiating
in the normalized ring. This checks the frozen differentiation
convention including mixed terms and the $H\ell$ relation.

The separate Laurent product check in [ends.py](ends.py)
recomputes the local series constraints of
[Proposition 2](decreasing.md). It uses truncated polynomial
products and the original jet powers, after the convolution solver
has supplied the coefficients. The identities needed to derive the
necessary slots from these constraints are verified in FLINT using
multipliers supplied by Singular. See [classify.txt](classify.txt)
and [structure.txt](structure.txt).
