# Testing the surface at simultaneous large curvature and norm

**CLAIM, internal exact checks.** Continue with (1)–(3) of
[lproject.md](lproject.md). Suppose $w,G$ are algebraically
independent on the moving germ. By the projection lemma all states
are algebraic over this pair. Take a Puiseux expansion at
$r=\sqrt G\to\infty$ over $\overline{\mathbb C(L)}$,
$L=w/G$, and use largest exponents as degrees. Equivalently one can
use $R=\sqrt E$ over $\overline{\mathbb C(W)}$ with $W=w/E$, since
$R^2/r^2=1+L/4$, $W=L/(1+L/4)$. Write
$$
 d=\max(\deg x,\deg y)\ge1,\qquad \ell=\deg m,\qquad z=e m .
$$
We use
$$
            r'/r=-L(x+z)/4,\qquad
            L'=L(2x+L(x+z)/2),\qquad z'=e(1+2y/w).             \tag{4}
$$
Thus $D$ raises degree by at most $\max(d,\ell)$.
Equation (1) for the derivative of either $x$ or $y$ (choose
the other component of degree $d$) bounds $T$ in degree by
$\max(d,\ell)$, and then $\deg A\le 2+2\max(d,\ell)$.

## 1. Ordinary angles, $d=1$

Here $\ell<1$. For $\ell\ge1$, $D_*$ would have the unique top
term $-288wv^2m^4/e$. Indeed for $\ell=1$ the weights of
$x,y,m,T,A$ are $1,1,1,1,4$, of $w,G$ two. The indicated term has
weight six and all others have at most five. For $\ell>1$ increase
the weights of $m,T,A$ to $\ell,\ell,2+2\ell$ and use the bound of
four on the weight with respect to $m,T,A$ of weights $1,1,2$ in
the projection lemma.

The coefficient tests in this section are reproduced by

~~~sh
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/lregular.py
~~~

See [lregular.py](lregular.py), [lrodlead.py](lrodlead.py) for
the weight operations and [lregular.txt](lregular.txt) for the output.
For clarity, the regular rows here are
$$
 \left(eB/r^2,\ C/r^7,\ D_*/r^5,\ e b_*/r^3\right)
$$
with variables $X=x/r$, $Y=y/r$, $U=T/r$, $a=A/r^4$, $Z=z/r$,
and $t=1/r$. They are polynomial in those variables over the field
of $L$ and constants, except for the single negative-power term
$-288 L v^2 Z^4/(t e^5)$ in the third. We refer to these rows by
position. $Z$ has zero residue.

### When $X$ has nonzero residue

For this paragraph scale instead by $R=\sqrt E$. Use bars to
denote the leading values of $(x/R,y/R,T/R,A/R^4)$ and write
$g=1-W/4$. On coefficients the degree-one shift of $D$ acts as
$\partial=2W\bar x\,d/dW$ since $DR/R$ has degree less than one.
We have
$$
 \begin{gathered}
 \bar x^2+\bar y^2=g,\quad
 \partial\bar x=(2\bar y-\bar T)\bar y-W/4,\quad
 \partial\bar y=(\bar T-2\bar y)\bar x,\\
 \bar S=g\bar T+W\bar y/2,\quad
 \partial\bar S=\bar A,\quad
 \partial\bar T=\bar A/g,\quad \partial\bar A=0 .
 \end{gathered}
$$
The leading first row says
$$
       \frac1W\left\{\partial\left(\frac{2-\bar T\bar S}{W}\right)
                      -\frac{2\bar y\bar A}{W}\right\}
                         =\mathrm{const}.                      \tag{5}
$$
Indeed its derivative times $-4/3$ is the weight-two part of $e B$
at $Z=0$. The certificate checks the homogeneous identity with
$G=1$ before scaling, using the energy-preserving derivative on
$w,x,y,G,T,A$. Normalizing $G=1$ there is permissible by homogeneity.

We must have $\bar A=0$. Otherwise $u=\bar S/\bar A$ has
$\partial u=1$. At any pole of this meromorphic function on the
compact algebraic curve of the leading coefficients, $\bar x$
is bounded by the logarithmic derivative of $W$. Bounded $W$ would
give bounded $\bar y$ and $\bar S$ by its original definition
$\bar x\,\partial\bar y-\bar y\,\partial\bar x+(1+g)\bar y$.
If $W\sim c u^j$, $j>0$, then $\bar y^2\sim-W/4$,
$\bar T\sim3\bar y$ by $\partial\bar y$, and
$\bar S\sim-W\bar y/4$. Thus (5) is asymptotic to
$-3j/(8u)$, its two contributions being $-3j/(16u)$ each as in
[X156 (16)](../X156/rigidity.md). This is impossible for a constant.

Hence $\bar T=V$ is constant, $2\bar y=V+c/W$ by
$\partial(2W\bar y)=V\partial W$, and $\bar S=V+c/4$. We have
$$
 (\partial W)^2=-W^3+(4-V^2)W^2-2VcW-c^2=F_0(W).
$$
By (5), if $2-V\bar S\ne0$ then $\partial W$ is proportional
to $W^3$, contradicting this polynomial identity. So
$V(V+c/4)=2$.

Return to scaling by $r$. In the residue variables
$$
      2(1+L/4)^2-U^2-LYU/2=0,\qquad
      a=Z=0,\qquad U^2=V^2(1+L/4),\quad U\ne0 .                \tag{6}
$$
The first, second and fourth regular rows at $t=0$ vanish for
$a=Z=0$ on the entire first relation of (6) with $X^2+Y^2=1$.
Their Jacobian with respect to $U,a,Z$ has full rank at the given
residue. In fact the script reduces the determinant at $a=Z=0$ by
$X^2=1-Y^2$ and substitutes
$Y=4(1+L/4)^2/(LU)-2U/L$. The denominator is a monomial in $L,U$
and the numerator uses only even powers of $U$. Put
$U^2=\alpha(1+L/4)$. The coefficients in $L$ have gcd one as
polynomials in $\alpha$, so this holds for **every** constant $V^2$.
Also the column of first derivatives in $t$ on that locus is a
multiple of the $U$ column, by the checked two-row minors.

Apply the formal implicit function theorem for these three rows,
with the actual $Y$ and $L$ as parameters, using the branch of
$X$ fixed by its nonzero residue. At $t=0$ the nearby solution
still has $a=Z=0$, since the first relation of (6) solves for $U$
there. Its $U$ derivative is nonzero, also forced by the checked
rank (the rows vanish identically on this smooth relation, whose
$Y$ derivative is nonzero). The column comparison therefore gives
$Z=O(t^2)$ even with the moving parameters. This forces
$m=O(1/R)$.

The degree-zero part of $m'=1+2y/w$ now requires an algebraic
primitive of $dW/\sqrt{F_0(W)}$. This differential is holomorphic
and nonzero for three simple roots. At a double root it has a
simple pole with nonzero residue, also impossible after pullback
to a finite cover. There is no triple root. For
$c=4(2/V-V)$ the discriminant of $F_0$ is
$256(V^2-2)^2(3V^4+52V^2-108)/V^4$ and has no common root
with the discriminant of its derivative (at $V\ne0$). This
excludes all moving leading curves.

### When $x=o(r)$

Put $\sigma=\pm1$ so $y\sim\sigma r$, and
$n=\max(0,\deg x,\deg z)<1$. Now $D$ raises degree by at most
$n$ by (4). By the $x'$ equation
$$
 T=\sigma r(2-L/4)+\sigma\,U_2/r,\quad \deg U_2\le2n.
$$
The identity $A=S'$ gives, through degree $3+n$,
$$
        A=-\sigma r^3 L((16+L)x+(24+L)z)/16+o(r^{3+n}).
$$
Indeed $S=\sigma r^3(2+L/4)+O(r^{1+2n})$ and use (4).
In the rest of this subsection, identities involving degree two
in $x,z$ and constants are taken **modulo degree below $2n$**.
For $n>0$ we first use only the first row and (1), avoiding the
negative-power term in the third row.

Define
$$
 p_*=3e a_3-6eP+12H_{22}+36H_{13}z/e+72v z^2/e^2,\qquad
 h_0=3L^2+16L-32 .
$$
The first row has no constant or first-degree term in
$(x/r,z/r,1/r)$ after the substitution, and solves at second
degree for
$$
 \begin{split}
 8h_0 U_2={}&8L^2 p_*+(56L^2+128L)e\\
 &+(3L^3+88L^2+1440L+1280)x^2\\
 &+(6L^3+128L^2+448L)xz+(6L^3+104L^2)z^2 .
 \end{split}
$$
Then $x'=-U_2-(1+L/8)x^2-Lxz/4$. Also
$A+3e(wmy-x)/2$ is $-\sigma w r((16+L)x+Lz)/16$
through degree $3+n$. Differentiating by (1) yields
$$
  (16+L)x'+(8+L)e+((16+L)x+Lz)(2x-L(x+z)/4)+L'(x+z)=0 .
$$
Thus
$$
 x'=-\frac{L^2(x+z)^2+4Le+32e+128x^2}{4(L+16)}=:F,
$$
and after eliminating $x'$,
$$
 \begin{split}
 0=M={}&(L+16)L^2p_*+(4L^3+88L^2+160L+256)e\\
 &+(24L^3+360L^2+2688L+3072)x^2\\
 &+(36L^3+384L^2+768L)xz+(21L^3+216L^2)z^2 .
 \end{split}
$$

For $n>0$ both $x,z$ must have degree $n$ by the nonzero
coefficients of $x^2,z^2$ (including the $p_*$ contribution).
Write $\rho$ for the residue of $x/z$. Equation $x'=F$
and $z'=e+o(1)$ require
$$
 \rho_L L(2\rho+L(\rho+1)/2)
       =-\frac{L^2(\rho+1)^2+128\rho^2}{4(L+16)} .
$$
Expand the algebraic coefficient $\rho$ at $L=0$. The quadratic
$M/z^2$ in residue forces $\rho\sim cL$ with
$3072c^2+768c+216+1152v/e^2=0$. But the differential equation
gives $(2c+1/8)^2=0$, inconsistent with $v>0$.

For $n=0$ take the degree-zero values of $x,z$. Equations
$x'=F,z'=e$ and (4) now hold on coefficients. In the third
regular row the exceptional term is of order $r^{-3}$ and
the second-degree equation after the same substitutions is
$$
 \begin{aligned}
 0=Q={}&L(L-8)p_*+(4L^2-8L+96)e\\
 &+(24L^2+424L+640)x^2+(36L^2+176L)xz+(21L^2-80L)z^2 .
 \end{aligned}
$$
These expansions are checked with both signs, including the absence
of a first-order dependence on $A/r^4$ which could otherwise affect
the second-order equation. Eliminating $p_*$ between $M,Q$ gives
$$
 N=L^3(40x^2+41xz+13z^2)+L^2(32e+476x^2+320xz+28z^2)
       +L(160e+1792x^2+384xz)+128e+1536x^2=0 .
$$
Put $\mathcal D=4(L+16)(F\partial_x+e\partial_z+L'\partial_L)$.
Eliminate $e$ via $N$ in $\mathcal DN,\mathcal D^2N$ **after**
differentiation. They are binary forms of degrees three and four
in $x,z$ with nonzero resultant over $\mathbb Q(L)$, as certified
by the nonzero resultant at $L=1$ with no simultaneous root at
infinity. This is a test of a rational identity in a transcendental
variable. Hence $x=z=0$, impossible in $N$ with $e\ne0$.

## 2. Large angles, $d>1$

Choose the sign of $i^2=-1$ so $y\sim i x$. In this section write
$$
 h=1/x,\quad \rho=1/G,\quad q=G h^2,\quad
 Z=L e m h/4,\quad U=T/(i x),\quad b=A/(iG x^2).
$$
Here $h$ is a local small variable, unrelated to the fixed coefficient
of the primitive. In the following order, use rows
$$
 \mathscr R=(eG h^4 B,\ h^5 C/G,\ h^5 D_*/i,\ eG h^5 b_*).
$$
Insert $y=i x\sqrt{1-q}$. The rows are regular series in
$(h,\rho,q,Z)$ with polynomial coefficients in $U,b$ over the
field of $L$ and the profile constants. The only exceptional
term occurs in row three and equals
$$
                73728 i v^2 G h Z^4/(L^3 e^5).               \tag{7}
$$
This support assertion follows by replacing all positive powers of
$G$ accompanied by an available pair of $h$ factors by $q$.
At $h=\rho=q=0$ the regular parts are just those of the
large-angle projection calculation, with the monomial row scalings
indicated above.


For all checks in this section run

~~~sh
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/lhigh.py
~~~

See [lhigh.txt](lhigh.txt), [lhigh.py](lhigh.py),
[lisojets.py](lisojets.py), [diagonal.py](diagonal.py). These
share the exact raw equations of lproject.md.

### Large shear

First exclude $\ell>d$. Put $\xi=1/Z$, $\tilde U=U\xi$,
$\tilde b=b\xi^2$. These are bounded by the initial degree estimates,
and $\xi\to0$. Multiply **all four** rows by $\xi^4$.
The regular parts are still regular at $\xi=0$, by the bound of
four on the weight with respect to $m,T,A$. At $h=\rho=q=0$
they are precisely the three-variable calculation called
`mass` of lproject.md with $X=\xi$, up to the monomial row factors
which cancel its powers of $G$. Indeed the last three rows there
were divided by $X$ after the weight-five division. Thus at
$\xi=0$ first solve $\tilde b=-2(\tilde U-\sigma)$ with
$\sigma=\pm1$. Rows two and four require $\tilde U=\sigma$ in
residue by the initial gcd test. The regular third row then has
zero residue as well. Its additional term (7) is now a nonzero
constant times $G h$, so $G h\to0$ is necessary.

For detail, put $a=G h$ and $\theta=\tilde U-\sigma$.
Here $h=\rho a$, $q=\rho a^2$. Solve the first equation for
$\tilde b$ and take the remaining three equations in
$\theta,\xi,a$ over the power series ring in $\rho$.
The pure coefficients in $\theta,\xi$ are those in the mass
calculation (rescaled as above), since no $G$ remains in those
coefficients. The linear column in $a$ is supported just in row
three, with nonzero residue from (7), since the pure $h$ terms in
rows two and four vanish for all fixed $G$ by the same calculation.
Thus at $\sigma=-1$ the linear matrix is invertible. At $\sigma=1$
we have $a=O(\max(|\theta|,|\xi|)^2)$, then
$\theta/\xi\to4$ or $27/5$, then $a=o(\xi^2)$, by the same two
quadratic comparisons. The remaining cubic requires
$(\theta/\xi)^2+5\theta/\xi-27\to0$, impossible. No coefficient
with a negative power of $\rho$ has been used in this comparison.

For $\ell\le d$, $\delta=D/x$ preserves upper degrees. If
$\ell=d$, then $\delta m/m$ has zero residue, and the leading
variables $L,U,b,Z$ obey (3) in lproject.md. The same leading
equations for $L,U,b$ hold at $\ell<d$, where $Z$ has zero residue
and $\delta Z$ has zero residue directly. Applying (3) through
two derivatives to the first, second and **fourth** rows gives a
unit ideal with an inverse for $Z$ in the residue equations. At
$Z=0$ these three rows and their two derivatives imply
$2U^2+LU-2b=4Ub+bL=0$. The checks are in `faces`. We can therefore
assume $\ell<d$, with residue pair
$$
           (U,b)=(0,0),\quad(-L/2,0),\quad(-L/4,-L^2/16).
$$

### Conventions for the local solves

In each of these three charts solve the first two equations for
$U,b$ near the indicated residues. The determinants are respectively
$$
 \frac43 L(5L-2),\qquad \frac29 L(L-12),\qquad
 -L(5L^3+472L^2+1984L-1536)/1152.
$$
Use the last two residuals, in order, after that solve. To compute
coefficients one can first hold $G,m$ fixed and expand in $h$,
using $Z=Lemh/4$ and $q=Gh^2$. This is how lisojets.py works.
It substitutes the binomial series for $y/(ix)$ and solves
successive two-by-two systems, checking cancellation of both rows.
The inverse determinant is used only where it is a nonzero rational
function of the **free** $L$. The ancillary inverse variables in
that code are $\mathrm{il}=1/L$, $g=1/G$, $i^2=-1$ and
$j=(5L-2)^{-1}$ or $(L-12)^{-1}$ in the first two charts.

Here is the support justification for reading such coefficients
when $G$ is large. The regular residuals have formal series in
$h,q,\rho,Z$. Replace every $q\rho$ by $h^2$, so positive and
negative powers of $G$ no longer mix in a monomial.
A term $G^j h^n m^p$ has $n\ge p+2\max(j,0)$ and is exactly
recovered by this fixed-$G$ expansion. At each fixed order only
finitely many powers occur since the initial implicit inverses
are independent of $G$ and the coefficients are Laurent polynomials.
The regular expansions before the replacement have no pure positive
powers of $\rho$ multiplying a term of order zero in the other
variables, since the leading divided polynomials are independent
of $\rho$.

In the first two charts, there are no terms $q^j$ or $h q^j$
in the regular residuals when $Z=0$. To see this, hold $q$ fixed
and use $\rho=h^2/q$. Then $X=1/\sqrt q$ and
$Y=i\sqrt{1-q}/\sqrt q$ in the notation of §1. At $h=0$
the first relation of (6) becomes
$$
          U^2+LU\sqrt{1-q}/2+2q(1+L/4)^2=0,\qquad b=0 .
$$
This gives exactly the two indicated branches. All four rows vanish
there and the derivative in the small variable $1/r=h/\sqrt q$
is a multiple of the $U$ column, by the identities of §1 on the
whole first relation of (6). Thus the solved residuals vanish
through degree one in $h$ as rational or algebraic functions of
$q$. Expanding at $q=0$ proves the assertion.

Finally, on these charts
$$
 \begin{aligned}
 \delta L&\sim L(2+L/2),&
 \delta h/h&\to2-U_0,&
 \delta\rho/\rho&\to L/2,\\
 \delta m&=h+2i\rho\sqrt{1-q}/L,\qquad
 \delta R/R\to0 ,
 \end{aligned}                                                  \tag{8}
$$
where $U_0$ is the residue of $U$ and $R=\sqrt E$. Consequently if
$\ell>-\min(d,2)$, the leading coefficient of $m$ in powers of $R$
is constant in $L$. Also
$$
 x\sim c R^d
 \begin{cases}
        1/W & (U_0=0),\\
        (1-W/4)/W & (U_0=-L/2),\\
        \sqrt{1-W/4}/W & (U_0=-L/4)
 \end{cases}                                                     \tag{9}
$$
with $c\ne0$, by solving the leading logarithmic derivative in
(8). The symbols $\sim,\to$ throughout are formal leading-term
statements.


### The residue $U_0=-L/4$

In the solved pair of residuals the linear columns in $mh$ and $q$
are independent and the fourth-row entry of each is nonzero. The
column in $h$ including its powers of $\rho$ is exactly proportional
to that in $mh$. These facts are checked in `root2`, which multiplies
both residuals by the determinant to compute linear coefficients.
There is no hidden $G$ term in the first-order solves.

The fourth row gives $mh=O(q+h)$. If $d<2$, then $h=o(q)$ and
$mh/q$ must have a nonzero rational residue in $L$. This gives
$\ell=2-d>0$. By (8)–(9) the residue of $mx/G$ is a nonzero
constant times $1/(W\sqrt{1-W/4})=(1+L/4)^{3/2}/L$, which is
not rational. If $d\ge2$ we have
$mh=O(h)$, and $q$ dominates $h^2$ strictly. Cancel the $mh$ column
between the two residuals. This kills the entire order-$h$ term.
The surviving $q$ column is nonzero, the higher regular orders
are $O(h^2)$, and (7) is $O(G h^5)=o(q)$. This excludes the chart.

### The residue $U_0=-L/2$

Divide the solved pair by $h^2$. The leading expression, with
$A_0=e m^2$, $B_0=i(2I-P)m$ here only, is
$$
           (U_*,V_*)+G h m (U_1,V_1)
                           +o(\max(1,|m|^2,|Ghm|)),           \tag{10}
$$
where
$$
 \begin{split}
 U_*={}&-\frac{L^2 e}{L-12}\{2A_0(L^3+13L^2+66L+72)
           +B_0(L^3+13L^2+68L+144)-6L-72\},\\
 V_*={}&\frac{Le}{6}\{2A_0(L^2+8L+8)+B_0(L+4)^2-8\},\\
 U_1={}&\frac{3Le}{4(L-12)}(L^4+17L^3+124L^2+368L-576),\\
 V_1={}&-\frac e8(L^3+12L^2+48L-64).
 \end{split}
$$
This applies to the fourth row unconditionally, and to the third
when $m$ is bounded. For the latter (7) divided by $h^2$ is
$O(Gh^3)=o(1)$. The other terms follow from `root1` and the support
argument. After the constant and linear terms in $h,mh,q$ vanish,
the degree-two terms at $q=0$ give $(U_*,V_*)$ after division,
and with $q$ present the new leading term is $q m h$. The pure
$q^j,h q^j$ terms vanish as explained above.

If $\ell>0$, the fourth row requires $m$ comparable to $Gh$,
so $d<2$ and $\ell=2-d$. The limiting $m/(Gh)$ is
$-3V_1/(Le^2(L^2+8L+8))$, nonzero at $L=-4$. But by (8)–(9)
it must be proportional to $(1+L/4)/L$. This is impossible as an
identity. For bounded $m$ and $d<2$, $Ghm$ must be bounded, hence
$m\to0$. The constant vector in (10) at $m=0$ is independent of
$(U_1,V_1)$ by the checked determinant, also impossible.
For $d=2$, a nonzero limiting $m$ would be constant and $Gh$
proportional to $L/(1+L/4)$, giving an uncancelled pole at $L=-4$
in the fourth row. A zero limit would leave its nonzero constant.
For $d>2$, $Gh\to0$ and the limit of $m$ is a constant including
possibly zero. The polynomial in braces in $V_*$ requires
$A_0\to-1/2$, $B_0\to1$. This leaves $-4L$ in the braces of $U_*$.
Thus this chart is excluded.

### The residue $U_0=0$

Here use first the fourth row only. Define
$$
 \begin{gathered}
 Q=-\frac{16e(8L+41)}{3(5L-2)},\\
 \alpha=197-88 H_{22}/e+392I-182P,\qquad
 \beta=96 H_{22}/e-48P+24a_3-11,\\
 A_0=-\frac{i(\alpha L+328)}{8L(8L+41)},\qquad
 B_0=\frac{\beta L^2+24L+128}{8L(8L+41)} .
 \end{gathered}
$$
The solved fourth row divided by $Q h^3$ gives
$$
 Gm+\frac{204 e^2}{8L+41}m^3-A_0-B_0Gh
                           +o(\max(|Gm|,|m|^3,1,|Gh|))=0.    \tag{11}
$$
Indeed `root0` checks vanishing at fixed $G,m$ through $h^2$,
the $Gm,m^3$ and constant coefficients at $h^3$, and the pure
$G$ coefficient at $h^4$. To see the remainder, put $u=mh$.
Terms involving $u$ and a positive power of $q$ are controlled
by $qu$ with only that monomial needed in leading order.
Without $q$ the terms have degree at least three in $u,h$.
The omitted cubic terms $u^2 h,u h^2$ are smaller than the
displayed envelope, by comparing with $u^3$ when $m$ diverges and
with $qu$ otherwise. Pure terms involving $q$ are controlled by
$q h^2$ by the support argument. Extra powers of $\rho$ lower
degree in the Puiseux sense.

If $\ell>-\min(d,2)$ then $Gm$ dominates $1,Gh$. Cancellation
requires $\ell=1$ and $m^2/G\to-(8L+41)/(204 e^2)$, but that
residue must be a constant times $1+L/4$. Hence
$$
      m=A_0\rho+B_0h+o(\max(|h|,|\rho|)).
$$
Act by (8), writing $D_L=L(2+L/2)\partial_L$ on coefficients.
The difference in the $m$ equation at this scale is
$\rho F_A+h F_B$ with
$$
 \begin{aligned}
 F_A&=D_L A_0+LA_0/2-2i/L
             =-9iL(\alpha-64)/(16(8L+41)^2),\\
 F_B&=D_L B_0+2B_0-1\\
    &=\{(73\beta-1216)L^2+(328\beta-12544)L-32304\}/(16(8L+41)^2).
 \end{aligned}
$$
In particular $d<2$ is impossible since $F_B$ is nonzero.
For $d>2$ first $\alpha=64$. One must allow additional powers of
$\rho$ before reaching order $h$. In fact the **entire** fixed-$G$
coefficient of $h^3$ evaluated at $m=-i/(LG)$ is
$-2ie(\alpha-64)/(3(5L-2))$ by the certificate, so vanishes.
Its $m$ derivative is $QG+O(1)$ near that value. Since $m=O(\rho)$,
all the terms after this coefficient, on dividing by $h^3$, are
$-Q B_0Gh+o(Gh)$. To check this, the no-$q$ terms cost $O(h)$,
a single $q$ gives the terms of degree at least two in $(u,h)$
after removing $qu$, and for $q^j$ with $j\ge2$ the possible
$q^j u/h^3$ is $O(q^2\rho/h^2)=O(q)=o(Gh)$.
It follows that $m+i/w=B_0 h+o(h)$. But
$\delta(m+i/w)=h+O(\rho q)=h+O(h^2)$, again requiring $F_B=0$.

The remaining possibility is $d=2$. By (9) the limiting $Gh$
is $K L/(L+4)^2$ for some $K\ne0$. Thus
$(L+4)^2 F_A+K L F_B=0$. Comparing coefficients gives
$$
   \beta=-11,\qquad K=3i(64-\alpha)/673.
$$
In particular $H_{22}=e(2P-a_3)/4$. Write $K=i k_0$.
The necessary limits of $C_0=Gh$ and $Y_0=Gm$ are
$$
        C_0\to\frac{i k_0 L}{(L+4)^2},\qquad
        Y_0\to i\left(\frac{(10L+34)k_0}{3(L+4)^2}-\frac1L\right).
$$
To test the next coefficient, keep $C_0,Y_0$ as **free variables**
and substitute $h=\rho C_0,\ m=\rho Y_0$ before expanding. Solve
the first two rows through degree four in $\rho$ as above, now
using $\sqrt{1-C_0^2\rho}$. Denote the third solved row minus
$9L/2$ times the fourth by $D_{\rm diff}$. With
$H_{22}=e(2P-a_3)/4$ the coefficients through degree three vanish
identically. So at degree four one can insert the stated limiting
values and
$$
        22a_3=-673 k_0/3-133-392I+226P .
$$
Call this fourth coefficient $F(L)$. The exact calculation
`diagonal` in lhigh.py checks by polynomial multiplication
$$
 -\frac{35888671875}{19078}F(1)
 +\frac{6944162400}{9539}F(2)
 -\frac{346032180025}{1545318}F(3)=e k_0^6 .
$$
Here the variable called $m$ in the last output stands for $k_0$.
The three arguments are regular for this rational expression.
Because $L$ is transcendental, the required identity $F(L)=0$
would give zero on the left. The right side is nonzero.
The check uses just the four specified rows. The optional fifth
row in diagonal.py is unnecessary.

This finishes every large-angle case. Consequently the lower state
on a moving arc must have transcendence degree one by the projection
lemma. It is algebraic over $w$.

