# The first pair cannot occur on the leading face

**Proposition 1. CLAIM, written proof with exact internal checks.**
Use [X152 U](../X152/signed.md) in dimension three with a nonzero first
pair. Write $\xi=\rho^\delta$ with $\delta>0$, and keep U's $\gamma$.
Then **$\delta<1+\gamma$**. Only the three lower rows are needed
after U. The proof allows every later pair, including the simultaneous
quadratic, and arbitrary common profiles. The sign of the signed
direction need not agree with the sign of the growing oscillator.

## Normalization

Suppose $\delta=1+\gamma$. Write $j^2=-1$, $I=je$, $e^2=1$ as
in U. Use $K=k^2$, $E=2K\partial_K$,
$$
 t=\rho^{-1},\quad x=jn(S+1/K),\quad
 p=jnP,\quad p-jY=jnQ,\quad D=jn d.
$$
The coefficient field is algebraic over $\mathbb C(S,K)$ with $S,K$
independent. In these coordinates
$$
 dK=2KP-2SK-2,\qquad dS=S^2-1+2Q/K,\qquad dt=-et/\delta .
$$
The growing terms of $(a,b)$ are $(a_0,-je a_0)t^{-\delta}$,
$a_0\ne0$. Put
$$
 H=t^\gamma/n^2,\qquad A=\frac{a_0}{(jn)^3 B},\qquad
 g=C+HK/4+AK(6-(S+e)K)/48,\qquad Z_0=A(S+e) .
$$
Here $B,C$ may be Puiseux series in $t$ over
$\overline{\mathbb C(S)}$, $B$ a unit. Choose their constants by U:
$$
 P=\frac{B}{Kt}(1+y),\qquad 2t^\gamma P Q=g+l,
 \qquad y,l=o(1).
$$
Indeed $G=-(n^2)(2PQ-Q^2)$ and $Q/P=o(1)$. The $H$ term is
included even at positive $\gamma$. We use $Z_0$ also for its
nonzero constant term in $t$ when taking a symbol.

Take the reduced rows of [X152 transfer](../X152/transfer.py),
named $\mathcal Q,\mathcal C,\mathcal M$ in order. Multiply by
$1,-j,K$ respectively and divide by
$(jn)^{d_0+2}(B/(tK))^{d_0}t^{-\gamma}$ with $d_0=2,3,4$.
Write the signed arclength jets of $p,p-jY$ as
$$
 (jn)^{i+1}(B/(tK))^{i+1}P_i,\qquad
 (jn)^{i+1}(B/(tK))^{i-1}t^{-\gamma}Q_i .
$$
With the second oscillator set aside the normalized monomials
come with factors
$$
 (t/B)^a t^{(1-r)\gamma},\qquad a\ge0,\quad a\ge2r-2 ,
$$
where $r$ counts $Q_i$ and oscillator factors. For $r=0$ absorb
$t^\gamma=n^2H$ in the coefficient. The opposite first phase costs
an extra $2\delta\ge2$ and has the same bounds in $K$. These
inequalities are the endpoint checks of U, also repeated by
[faces.py](faces.py).

Call $h=2-\gamma>0$. Through loss $h$ (the exponent of $t$) the
possible $(a,r)$ are $(0,0),(0,1)$, the same slopes at $a=1,2$,
and $(2,2)$. For $r=0,1$ the $K$-degrees of the polynomials before
substitution of the jets, counting $P_i,Q_i$ as degree $0,2$, are
bounded by $2,3,5$ at $a=0,1,2$. The bound for the opposite first
phase follows also by replacing $e$ by $-e$.

## Linear columns at infinity of the coefficient curve

Use $\deg$ for growth in $K$ at any chosen place over $K=\infty$.
On the coefficient field $E$ and $\partial_S$ preserve upper bounds
on this degree by termwise Puiseux differentiation at fixed $K$.
The normalized jet recursion at zero explicit loss starts with
$P_0=1+y$, $Q_0=(g+l)/(2(1+y))$ and acts at each step by
$$
     (1+y)(E-2(i+1)),\qquad (1+y)(E-2(i-1))
$$
respectively. The two extra parts at positive explicit loss come
from $-(SK+1)E+K((S^2-1)\partial_S-(e/\delta)t\partial_t)$
times $t/B$, and $2K Q_0\partial_S$ times $t^h/B^2$,
applied also to the prefactors of the jets. Thus the first part
raises degree by at most one. The second part evaluated at the
base $y=l=0$ raises degree by at most three.

The zero-loss polynomials vanish at $y=l=0$ for arbitrary
$A,C,H$. Denote their linearization by $\mathcal L(y,l)$.
It is Euler differential with coefficients of degree $\le2$ on
$y$ and constant on $l$. At $K^{z/2+2}$ on a pair
$(y_0 K^{z/2}, l_0 K^{z/2+2})$ the columns on $Z_0y_0,l_0$ are
$$
 \begin{pmatrix}
 -z/9 & 4z(z+4)/3\\
 -z^3/48+5z/6 & -z^3/2-8z^2-24z\\
 -z^3/3+z^2/6+29z/3+12 & -4z^3-72z^2-368z-576
 \end{pmatrix}.                                                   \tag{1}
$$
The first two rows have determinant $z^2(z+4)(z^2+2z-16)/36$.

In particular for right sides in the first two rows of degree
$\le m$, $m\ge2$, the bounds are $\deg y\le m-2$, $\deg l\le m$.
Otherwise take $z/2+2=\max(\deg y+2,\deg l)$, so $z>0$ rational.
Also the homogeneous kernel of all three rows consists only of
changes of $B,C$. Indeed subtract a constant change of $B$ to
remove the constant of $y$ (the corresponding change of $l$ is
$-AK(6-(S+e)K)y_0/48$). A remaining $K^2$ term of $l$ is killed
by the third row. Subtract a constant of $l$. With $z<0$ the
only rational exceptional exponent is $-4$, at which $l$ has
no constant left and the first column is nonzero.

## Successive losses

If present, the growing part of the second sine has normalized
amplitude $F t^{1-\gamma}$ after division by
$j(jn)^5 B^3 t^{-3-\gamma}$, with $F$ a unit. Its cosine is $je$
times its sine at this order. By U, $1-\gamma>0$ if present.
At its first occurrence the extra column on $F$ is
$$
        (0,-K^3/2,-10K^3-2(S+e)K^4).
$$
Before $\min(1,h)$, until that occurrence, absorb all corrections in
$B,C$ by the homogeneous kernel, successively in a common Puiseux
lattice. At the occurrence, of loss at most one and strictly below
$h$, the ordinary sources have degree at most three by the degree
bounds and the jet recursion. The first two rows give $\deg y\le1$,
$\deg l\le3$ at this loss. Now the $K^4$ term in the third row
is impossible. This excludes the second pair.

If $1<h$, every correction to $y,l$ from loss one up to but
excluding $h$ has degrees at most $1,3$. This follows by the same
induction, since $h\le2$ and products of these corrections are
still absent. Lower changes of $A,C,H$ have degree zero and affect
the zero-loss equations only through the same linearization with
the varying coefficients.

At $h$ the previously bounded corrections and all explicit ordinary
terms have degree at most five. Indeed two loss-one corrections
(or two ordinary jet shifts) raise the leading bound two by at
most two. The second extra part of the jet recursion raises it by
at most three. The only possibly higher source is therefore $(2,2)$
on the base. Its degree is at most six, and at $K^6$ it gives
$$
       \frac{Z_0^2}{B^2}\,(-1/72,\ 1/48,\ -1/24)^t .             \tag{2}
$$
The first two rows again bound the corrections by $4,6$ in
degree. At $K^6$ one must augment (1) at $z=8$ by the numerical
column in (2). The determinant is **$-512/9$**, a contradiction.

## Exact computations

[critical.py](critical.py) and [transcript](critical.txt) verify
the degree bounds, the zero-loss solutions and kernel variations,
(1), the extra column, (2) and the determinant. Run from the root

    PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 swarm/sw run X160 swarm/X160/critical.py

The verifier regenerates the three disk rows with X152's
[meridian.py](../X152/meridian.py) and changes to signed jets.
It checks (2) also before adding the extra jet shifts. The
variables $M,R,b,c$ of faces.py, used only to check some degree
bounds again after explicit jet substitution, stand for
$(S^2-1)B'/B+e/\delta,(S^2-1)C'+\gamma eC/\delta,B'/B,C'$.
All statements here are local at an auxiliary divisor. No
convergence of the axial Taylor series is used.
