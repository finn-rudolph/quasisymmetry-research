# The transported clock at the fast point

**Lemma F (CLAIM, exact internal checks).** Use the disk and notation of
[the brief](BRIEF.md) and [the signed chart](chart.md). The quadratic
pair is nonzero. Any cubic and quartic phases are permitted. Work with an
irreducible algebraic orbit closure of dimension at most three, coming
from a real formal germ. Suppose a point of its closure in the indicated
chart is over the fast point
$$
 r=\ell=x=t=b=s=0,\qquad a=1,\quad Y=-4,\quad U_\pm=V_\pm=0 .
 \tag{F}
$$
Then every limiting value of $X=x/r$ there belongs to
$\{0,in/\sqrt2,-in/\sqrt2\}$, in particular it cannot go to infinity.
In dimension at most two, neither growing nor decaying endpoint of the
clock $\xi$ is possible there.

The argument uses the positive grading and logarithmic lift of
[X153 Lemma F](../X153/fast.md). Two features change. The quadratic
amplitudes themselves become coordinates at positive degrees, and a
different fifth-order compatibility is available. We keep the raw
reduced rows of [X152 J](../X152/global.md) with their *forced*
lower-row subtractions. In this proof $c,d$ without subscripts are the
cosine and sine of the degree-two transport.

## The positive chart

Project to the seven variables $x,t,a,b,s,Y,r$ and four variables
$U_+,U_-,V_+,V_-$ before taking the algebraic closure. At (F) use
$$
 \ell=r^2/(Y(1-t^2)),\quad
 z=r\sqrt{-4/(Y(1-t^2))},\qquad
 \Delta=-\delta/(1-x),\qquad \Delta z=z .
$$
The square root has value 1. All fields in [the chart](chart.md)
are regular here, since the auxiliary term $W=\Pi x^3 rY/(n\ell)$
is needed only in the residual, never in the field. The seven original
components of the linearization of $\Delta$ have eigenvalues
$1,1,1,1,2,3,4$ with semisimple eigenvalue 1, by the linearization in
[X153](../X153/fast.md#grading-at-the-fast-point). The only new
off-diagonal terms there are from $V_\pm$ in the $s$ component.
The new four equations are triangular at the point, with diagonal
$3,3,5,5$ and zero lower-left block. In particular the eigenvalue 1
is still semisimple.

Take an irreducible formal branch of this projection at (F) containing
an approaching formal arc of interest. This is legitimate for any point
of a larger chart over (F). A dense open set of the larger irreducible
variety can be approached along an algebraic curve through the point,
by successive proper cuts, or the complex curve selection lemma. Restrict
the curve to the open chart with $r\ne0$ generically. Its image arc
in the completion lies on at least one minimal prime, and $z\ne0$ there.
Minimal primes are invariant in characteristic zero. This transfers a
statement on the quotient $x/r$ or the clock along this arc to the
required limiting value. The same argument can be applied to the graph
closure in projective ratio coordinates to capture all possible limits.

For clarity, take generalized eigenspaces on the finite maximal-ideal
quotients of this completed domain. They lift surjectively along the
quotients. The positive integer eigenvalues on the cotangent space
imply stabilization of each weight since on the $k$th graded piece the
eigenvalues are at least $k$. By the product rule weights add. Lifts of
a generalized eigenbasis generate the completion and give a positively
graded domain whose completion it is, since each weight of each relation
is again a relation. Its dimension is at most that of the orbit closure.
The function $z$ is pure of degree 1. Let $L$ be $\Delta$ minus the
grading derivation. It is nilpotent on each weight space and kills
degree 1 and $z$. Divide weight-$m$ components by $z^m$. Their resulting
coefficients are in the weight-zero fraction field $F_0$, of
transcendence degree at most the dimension minus one. Indeed adjoining
$z$ to $F_0$ gives the fraction field of the graded domain, with $z$
transcendental. One can equivalently insert the polynomial
$\exp(wL)$ on each coefficient, so differentiation at order $m$
acts by $m+\partial_w$.

In these expansions the actual two exponentials of the quadratic sine
are
$$
 d_\epsilon=V_\epsilon/(j\ell r^3Y),\qquad \epsilon=\pm1.
$$
Their series start in degree zero. In fact
$\Delta V_\epsilon=(5+O(\mathfrak m))V_\epsilon$ implies first degree
5, and $V_\epsilon$ is nonzero on the branch by the nonzero constant
product of the two $d_\epsilon$. Write $d_{\epsilon,0}$ for the leading
coefficient, killed by $L$. These are reciprocals up to a nonzero constant.

Here and below a constant leading coefficient of such a quotient really
does give its limiting value. For example if $d_{\epsilon,0}=d_*$ is
constant, take $V_\epsilon$ modulo the invariant ideal $(z^5)$.
Its weight 5 vanishes there and its eigenvalue equation makes any
higher first weight impossible. So $V_\epsilon$ is divisible by $z^5$
in the completed branch, and $d_\epsilon$ is regular there with value
$d_*$. Similarly if $A$ is the constant leading value of $x/r$, then
$x$ has no component of weight 1 modulo $(z)$, and
$\Delta x=(1+O(\mathfrak m))x$ in this quotient. Thus $x$ is divisible
by $z$ and $X$ has value $A$. This reasoning does not assume an arc on
which $z$ has least order among all coordinates.

## Orders one to three

Use $\mathsf X=zX,\ V=z(p-X),\ U=zT$ **locally in this proof**, with
constant terms $0,1,0$, and write $A=\mathsf X_1,t_1=U_1$.
Thus $D=-V\Delta/z$. For an arclength jet normalized by $z^{i+1}$,
the next normalized jet is $V(i+1-\Delta)$ applied to it. For $Q,C,M,N$
use the powers $z^4,z^5,z^5,z^7$ respectively, as in X153. Retain only
the degree-two change when forming $N$. Its remaining direct cubic
source has no coefficient before order seven. Indeed on adjoining
$\xi$ if needed the nonzero unit series for $d_+$ gives a unit series
for $\xi$ by a square root over an algebraic coefficient extension.
Equivalently the cubic Laurent polynomial is integral over the
series ring. This statement holds in the Laurent series of the graded
fraction field after projection, since $\xi^2$ is recovered there.
No quartic enters these four rows.

The changes to $Q,C,M,N$ start at orders $\infty,5,4,3$ respectively
by [the explicit changes](../X152/transfer.txt), since $X,T$ have
order at least zero. At order three the change in $N$ is
$16(c_0+A d_0/n)/15$ and is killed by $L$. Thus the first log
comparisons in [X153](../X153/fast.md#jet-comparison) apply, including
the $w$ coefficient of the third equation. More explicitly,
$$
 V_1=0,\qquad V_2=Z+P w,\qquad
 P=n^2(d_{\rm prof}/2+3b_{20}-3b_{02}-3/4)
           +3nA b_{11}+(d_{\rm prof}/2+2)A^2 ,
$$
where $d_{\rm prof}=2-4b_{20}+2b_{02}-\mathrm{pp}$. The second
coefficient of $N$ and the linear log coefficient of its third give
$P=n^2+2A^2$ and $AP=0$. Both equations are over $F_0$. This proves
the assertion about $X$, including in dimension three.

## A combination detecting any moving clock

Suppose now that the dimension is at most two and a clock endpoint is
attained. By the divisibility argument $d_{+,0}$ cannot be constant.
It follows that $F_0$ has transcendence degree one, and $L=0$ on it,
since $L$ kills a transcendental generator up to algebraic extension.
In particular $P=0$ and $A^2=-n^2/2$.

Write $E=b_{02}-b_{20}$. Reality of the profiles in $P=0$ gives
$b_{11}=0$ and $d_{\rm prof}=12E+7$. Order three in $M$ is unchanged,
so [X151 Theorem I](../X151/affine.md#first-corrections-at-infinity)
gives $c_{21}=c_{03}=0$ in our gauge and
$$
 c_{30}=c_{12}-6 E^2/5-13E/5-47/60 .
$$
The third coefficient of $C$ fixes $t_1$ and that of $N$ fixes $Z$.
Writing $c_0,d_0$ for the full leading cosine and sine, we obtain
$$
 Z=Z_{\rm prof}+A c_0/(5n^2)-d_0/(10 n) .
$$
The terms $U_3,U_4$ remain free in this calculation. Lift Riccati,
$Q,C$ to order six with ordinary power series. Then
$$
 N_5-\tfrac85(M_6+A M_5)
     = \text{a constant} -\tfrac{n^2}{50}(c_0+A d_0/n).
 \tag{1}
$$
In particular neither free coefficient enters this combination.
[fast.py](fast.py) builds the raw disk and checks (1) over the rationals
with free remaining profiles. It uses [X152's engine](../X152/ordinary.py)
including $V\,dc/dz=2nd$, $V\,dd/dz=-2nc$, and $n^{-1}$ is a formal
inverse. The pivot on $Z$ is $32A/3$, inverted using $2A^2+n^2=0$.
None of the unused equations, including the fourth one of $C$, is
needed. [Transcript](fast.txt).

Since $c_0^2+d_0^2$ is constant and $1+(A/n)^2=1/2$, (1) forces both
$c_0,d_0$ to be constant. This contradicts the nonconstant leading
exponential. This finishes the lemma.

Reproduce from the repository root.

~~~sh
PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X159 -u swarm/X159/fast.py
~~~
