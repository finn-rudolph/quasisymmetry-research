# Lift tests along the moving norm curve

Use [the tilt chart](horizon.md) and its notation. On (H2) put
$D=d_{\rm prof},\ a_0=D y/12$. For a choice of $j^2=-1$ use
the following normal variables:
$$
  a=a_0+A,\quad b=j(a_0+B),\quad s=j[-a_0(1+2a_0)+S],
   \quad u=U,\quad v=-jV,\quad w=W,\quad c=c .
$$
In computations these are a,b,s,u,v,K,c in order. For arbitrary
$m,z,z_c,y$ the zero normal subspace is invariant and the residuals
$R,N$ vanish there. Thus normal Taylor truncation commutes with
Lie differentiation including its base components. The two signs
give the same checks by the substitution $j\mapsto-j$, with the
other coefficients conjugated if necessary.

As in [X153 L](../X153/lifts.md), take approaching points in the
open domain with $y$ fixed exactly by small flow time, at any chosen
base value where $y$ is moving. Such points exist at every point of
the rational curve away from its finitely many omitted points.
Write $\epsilon$ for the largest normal magnitude and take a limit
$q$ after division by $\epsilon$. Then $q_c=0$ since
$c^2=m y(U^2-V^2)$. For the column of rows $R,N,\delta R,\delta N,\ldots$
the errors from direct cubic transport are
$O(|m|^2\epsilon^2 |z|^{3/2})$ by (1) there.
The linearized equations with $m=c=0$ thus hold on $q$.

At a point with $z\ne0$, [hfnormal.py](hfnormal.py) gives the
determinant of the first six rows on $(A,B,S,U,V,W)$:
$$
 \frac{49 D^5 y^6 z(4D+3)(D y+12)(157D y-286)}{2304000}.
$$
This is nonzero generically along (H2) except for $D=0,-3/4$.
At $z=0$ the initial test with the first five derivatives starting
with $R$ itself in [X153 L](../X153/lifts.md#family-h2-initial-tests)
is unchanged at the limit. At $y=1$ or $2$ it requires $q_W\ne0$
and $q_U^2-q_V^2\ne0$ unless
$D=0,-3/4,-21/11,-3/8$. Yet
$$
 n^2m W^2=\Pi^2 y^3(U^2-V^2)
$$
forces $q_U^2=q_V^2$ when $q_W\ne0$.

## Projections uniform in the base

For all remaining tests set $y=1$. Write $\mathcal F$ for the
column of jets in the preceding order, and $L(m,z,z_c)$ for the
linear matrix in the seven normals at zero normals. A projection
off the linear columns means a constant linear map $\mathcal P$
with kernel the span of the indicated columns. We take a rational
span by separating the monomials in all profiles and base variables,
with $j^2=-1,\ n\,n^{-1}=1$ reduced first. In particular if we
use all columns of $L(m,z,z_c)$, then
$\mathcal P L(m,z,z_c)=0$ identically. This is the **full**
projection below. Applying it before division by $\epsilon^2$
gives homogeneous quadratic equations on $q$, with no restriction
on relative rates. The code in [hminus.py](hminus.py) forms this
map by pivoting a rational matrix, as in X153 L. The alternative
of retaining a parameter as a symbolic coefficient in the quadratic
rows always uses constant linear combinations when we take the
rational row span.

For $D=-21/11,-3/8$ we need only the $z\to0$ cases. Use the jets
of orders zero through seven. The limiting vectors on the first
six slots are proportional respectively to
$$
 \left(\tfrac{10695}{14377},\tfrac{13082}{14377},
 \tfrac{108535}{316294},-\tfrac{937}{1307},1,0\right),
 \qquad (8,32/5,1/2,-32/5,32/5,1).
$$
The full projection uses a span of dimension six in each case.
On these vectors the projected quadratics span the constant 1,
by [hexc.py](hexc.py), [transcript](hexc.txt).

## $D=0$

Solve the linear rows for $A,W$. The answers, exact at the linear
level for any $m,z,z_c$, are
$$
\begin{aligned}
 A&=-3j V m b_{11}+3 c n b_{11}/10+U m I_2^2-13U/10,\\
 W&=8(Uz-j z_c c n)/3 .
\end{aligned}
$$
The error in these formulas is $O(\epsilon^2)$ by the two constant
pivot columns, which span all the linear columns. Project off them
and use the formulas in the quadratic rows through jet order eleven.
[hzero.py](hzero.py) checks the following consequences by exact
rational spans ([transcript](hzero.txt)):
$$
 (qU)^2=0,\quad (qS)^2+4(qV)^2/7=0,\quad
 (qB)^2-2(qB)(qV)+11(qV)^2/7=0 .
$$
Thus $qV,qS$ are nonzero and the norm relation involving $W$
forces $\Pi=0$, so $W=0$ identically. One more projected quadratic
is exactly $V S z$ modulo $c V z$ times a regular function,
**uniformly** in the base parameters. Its magnitude is
$O(\epsilon^3)+O(|m|^2\epsilon^2 |z|^{3/2})$, allowing for (1)
of Lemma H. This implies $z=O(\epsilon)$ since $z$ stays bounded,
$c=o(\epsilon)$ and $V,S$ are comparable to $\epsilon$.

Now the changes to $R$ and its finite jets are $o(\epsilon^2)$.
Indeed $Uz,c z_c$ have that order, $z_c=O(z)$, and $\delta U$
has linear part $-U$ here. The field correction has size
$O(cmz)=o(\epsilon^2)$ and the same bounds hold for derivatives
by the field. Hence the $W=0$ projected quadratics of
[X153 L at zero profile](../X153/lifts.md#the-zero-value-of-d)
apply. They require $qU\ne0$, a contradiction.

## $D=-3/4$

Use the fourteen entries of $\mathcal F$ through jet order six.
At $m=c=0$ the kernel on $A,B,S,U,V,W$ for any $z$ is the line
$$
             (-5/4,3/4,3/16,1,1,8z/3).
$$
[hfnull.py](hfnull.py) checks that five-column minors have
constant gcd ([transcript](hfnull.txt)), so no special value
of $z$ is lost. On this vector the full projection of the
quadratics at $m=c=0$ contains $z$ in its rational span by
[hminus.py](hminus.py), [transcript](hminus.txt). Thus $z$
tends to zero. Use $V$ as size variable, writing $v_*=|V|$ and
$$
                       t=|z|+v_*^2 .
$$
We have $c=o(V)$, $z_c=O(z)$ and $v_*$ comparable to $\epsilon$.
The error in $\mathcal F=0$ due to the cubic is $o(c^2)$ directly
from (1) of Lemma H and the norm identity.

### A reference graph

For $c=0$ take
$$
 U=V,\qquad A=-Vy/4+V[(I_2^2-3j b_{11})m y-1]/(1+4V),
 \qquad B=A+2V ,
$$
and choose $S$ by $\delta(B-A-2V)=0$. This graph in the four
coordinates is invariant with $\delta V=-V-2V^2$, as checked in
[X153 L](../X153/lifts.md) since the field on them is unchanged
at $c=0$. Set
$$
 W_e=W+16 V^3 y-8V z/3,\qquad P=V^2(z-12 V^2 y),\qquad G_5=V^5 y .
$$
On the graph, [hgraph.py](hgraph.py) verifies
([transcript](hgraph.txt))
$$
 R=-3W_e/4,\quad N=-16P/15,\quad
 \delta W_e=(4V-5-2a)W_e+32P/3 .
$$
Also
$$
 \delta P=(-6-2V-2a)P+48G_5,\qquad
 \delta G_5=(-7-8V-2a)G_5 .
$$
Consequently at $y=1$ and $W_e=0$ the jet column on this graph is
$$
           P_0 P+G_0 G_5+O(v_*|P|+v_*^6).                       \tag{5}
$$
Here $P_0,G_0$ are constant columns. To get them, iterate the
displayed linear equations for $W_e,P,G_5$ with $V=0$, $a=-y/16$,
$\delta y=(-2+y/8)y$, and set $y=1$ after differentiation.
This is [aux in hoddspan.py](hoddspan.py). The estimate is uniform in
$m,z,z_c$ by invariance and analyticity, since the discarded
coefficients and their finite derivatives are $O(V)$.

### The two ranks used at the next orders

All columns in this paragraph are for the fourteen rows at $y=1$.
Use the full projection $\mathcal P$ of rank loss six. Also use
$\mathcal P_0$ of rank loss five, projecting off just the columns of
$L(m,0,0)$ for all $m$ and profiles. Write $\mathcal V(m)$ for the
linear slope of the graph at $z=0,W_e=0$, with $V$ slope one.
The first five rows on $(A,B,S,U,W)$ are invertible at $m=z=z_c=0$.

Let $\mathcal C(m)$ be the vector giving the response to $c$, with
zero $V$ component, normalized so its $c$ component is
$$
               b_m=1-12m(I_2^2+3j b_{11})/5 .
$$
That is, solve $L(m,0,0)\mathcal C=0$ by those five pivots.
The remaining equations agree identically. Its $U$ component $T$
is independent of $m$, and the $W$ component is $-17T/144$.
Let $\mathcal B(m)$ be the cross coefficient of $V c$ in the
quadratic part at $z=z_c=0$ on
$V\mathcal V(m)+c\mathcal C(m)$. Here $V,c$ are just scalars
extracting the coefficient, so the actual $c$ contribution uses
$\mathcal C/b_m$.

We use three identities checked in [hoddjet.py](hoddjet.py) and
[hoddcheck.py](hoddcheck.py) ([full projection](hoddbroad.txt),
[restricted projection](hoddcheck.txt)):

1. If $T=0$ then $\mathcal P\mathcal B(m)=0$ identically. This is
   tested by solving the linear equation $T=0$ for $j_2$, a profile
   with nonzero coefficient since $n\ne0$.
2. $\mathcal P P_0\ne0$ and
   $\mathcal P\mathcal B(0)=T(E_0+H_0\mathcal P P_0/4)$ with
   $E_0$ a constant column independent of $\mathcal P P_0$.
   Here $H_0$ is the profile combination of [X153 H](../X153/horizon.py).
   In the script this is verified as a polynomial identity by the
   two coefficient rows $T,T H_0$ and the rank-two matrix expressing
   all projected entries in them.
3. $\mathcal P_0 G_0$ lies outside the span of $\mathcal P_0 P_0$
   and **all** coefficient columns of $\mathcal P_0\mathcal B(m)$
   in the profiles and $m$. The rank increases from five to six.

### Estimates and contradiction

Compare the actual normals with the reference graph at the same
$V,m,z,z_c$, with $W_e=0$. Their difference is
$$
       c\mathcal C(m)/b_m+
       O\big(|c|(v_*+|z|)+|c|^2+v_*^2t\big).                  \tag{6}
$$
Indeed use the five invertible rows, Taylor expansion at the
reference graph and (5). The inverse of the pivot matrix stays
bounded. Its change from the linearization at $V=z=z_c=0$ is
$O(v_*+|z|)$ at fixed $m$. First this gives a bound
$O(|c|+v_*^2t)$ on the difference, absorbing its square, then the
displayed linear term. In particular
$$
 \begin{aligned}
 U-V&=Tc/b_m+O(E),\\
 W&=-16V^3+8Vz/3-17Tc/(144b_m)+O(E),\\
 E&=|c|(v_*+|z|)+|c|^2+v_*^2t .
 \end{aligned}                                                 \tag{7}
$$

* If $\Pi\ne0$ then $c=n m W/\Pi$ and (7) gives $c=o(v_*t)$.
* If $\Pi=0$, $T\ne0$, then $W=0$ and (7) gives $c=O(v_*t)$.
* If $\Pi=T=0$, the same $W$ equation gives
  $z=O(v_*^2+|c|)$, using $c=o(V)$ to absorb $|c z|$.
  Now $U-V=O(|c|v_*+v_*^4)$ and
  $c^2=m(U+V)(U-V)$ gives
  $|c|^2=o(|c|v_*^2+v_*^5)$. Thus $c=o(v_*^2)$,
  $z=O(v_*^2)$, and $z/V^2\to6$ by (7).

In all three cases $c^2=o(v_*^2t)$. Project with $\mathcal P$
first. Equations (5) and (6) give
$$
 0=(\mathcal P P_0)P+\mathcal P\mathcal B(m)\,cV/b_m
                         +o(v_*^2t).                           \tag{8}
$$
For clarity, the normal linear terms cancel for every $m,z,z_c$.
In the quadratic cross term the change of its coefficients and
of the graph slope from $z=z_c=V=0$ is $O(v_*+|z|)$.
Together with the remainder in (6) and the higher normal powers,
the additional error is bounded by a constant times
$$
 v_*(v_*+|z|)|c|+v_*^3t+|c|^2 .
$$
This is $o(v_*^2t)$ also in the last case since $c=o(v_*^2)$
and $t=O(v_*^2)$. The term $G_5$ is smaller at this scale.

In the last case identity 1 makes (8) incompatible with
$z/V^2\to6$. In the first case $c=o(v_*t)$ makes its cross term
negligible. In the second case use identity 2 at $m=0$ with
$c=O(v_*t)$. The independence of the columns gives $c=o(v_*t)$
there as well. Both of these cases require
$P=o(v_*^2t)$, hence $z/V^2\to12$ and $c=o(v_*^3)$.
For $\Pi=0$, $T\ne0$, the $W$ equation now has uncancellable
coefficient $16$ at $V^3$.

Finally for $\Pi\ne0$ use $\mathcal P_0$ in (5) and (6).
This projection need not kill the linear columns varying with $z$,
but the loss is $O(|z|(|c|+v_*^2t))=o(v_*^5)$.
All other errors just estimated, including $v_*|P|$ in (5), are
$o(v_*^5)$ now. Therefore
$$
 0=(\mathcal P_0 P_0)P+(\mathcal P_0 G_0)V^5+
             (\mathcal P_0\mathcal B(m))\,cV/b_m+o(v_*^5).
$$
Identity 3 makes the $V^5$ term impossible. This completes the
normal exclusions for every profile.
