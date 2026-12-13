# The surviving signed directions at a clock pole

**Theorem U. CLAIM, exact internal checks.** Keep the hypotheses of
[Theorem T](vertical.md) and take any place as in that theorem,
so $k,x$ are generic at $u=\infty$. Choose $j^2=-1$ so that
$Y/p\to-j$. Write $K=k^2$, $N=n/K$, $I=i\,\mathrm{sign}(w)$,
$\xi=u^{|w|}$, $s=x-jn/K$, and
$$
 Z=j(s/n+I)K .
$$
Thus $s$ is an independent residue parameter. For a positive power
$\rho$ of $\xi$ choose the leading coefficient $U$ by $p\sim \rho U$.
Put $\gamma=\max(0,\text{growth exponent of }G\text{ in }\rho)$,
so $\gamma<2$ for $G=p^2+Y^2$. Put $H=K$ if $\gamma=0$ and
$H=0$ otherwise. Use $(a,b),(c,d)$ for the first two pairs,
and $(a_3,b_3),(c_3,d_3)$ for degree three, in order of index.

Then
$$
 a=O(\rho^{\gamma+1}),\quad d=o(\rho^{\gamma+3}),\quad
 a_3,c_3=o(\rho^{\gamma+5}),\qquad
 G\sim \rho^\gamma g,\qquad g\ne0 .
$$
Companions have the same bounds. With $a_*=\lim a/\rho^{\gamma+1}$
and constants $B,C$ algebraic over $\mathbb C(s)$, $B\ne0$, the
complete list of necessary leading forms is
$$
\begin{array}{cl}
 a_*\ne0: & U=B/K,\qquad
  g=C-H/4+a_*/(8U)+Za_*/(48U),\\[2mm]
 a_*=0,\ H=0: & U=B/K,\qquad g=C,\\[2mm]
 a_*=0,\ H=K: & U=B(K-4C)^{r/2}/K,\qquad g=C-K/4,
                    \qquad r=0,1,2 .
\end{array}
$$
This is a restriction over the auxiliary divisor. It makes no assertion
about existence of a corresponding differential field. It also applies
in degree two at a bounded-tilt place of [S](transcendental.md) if
$s$ in these formulas is its constant residue and $s\ne-In$.
There the constants $B,C$ belong to $\mathbb C$.

## 1. A one-variable reduction

On the residue field $D/p$ induces $E=k\partial_k$ with $s$ held
fixed. Indeed $Dk=k(p-x)$, and with $q=p-jY$ the shifted Riccati
equation gives $Ds=s^2+n^2+2jnq/K$. Termwise differentiation in
$\xi$ is valid in either dimension since $\xi$ has constant
logarithmic derivative and the coefficients lie in a separable
algebraic extension of the indicated rational field. The residue
field is algebraic in $k$ over the algebraic closure of the field
of constants for $E$ given in the statement. We initially allow
$g=\lim G/\rho^\gamma=0$ when $\gamma=0$. Then
$q/\rho^{\gamma-1}\to g/(2U)$.

Use $Q,C_{32}^{\rm red},M,N_{43}$, hereafter written
$Q,\mathcal C,\mathcal M,\mathcal N$, obtained as in
[full.py](full.py). In signed jets give $D^i p,D^i q$ weights
$1+i,\gamma-1+i$ respectively. The row bounds are $\gamma+d_0$
for $d_0=2,3,4,5$ respectively, assigning weights
$\gamma+1,\gamma+3,\gamma+5$ to the three oscillator degrees.
These bounds are checked at zero and two, so hold throughout.
They bound the actual amplitudes by the successive pivots
$2(ap+bn)/3$ in $Q$, $-d/2$ in $\mathcal C$, and
$(3c_3-a_3)/5$ in $\mathcal N$. For the last step index three
grows faster than index one if both occur. These statements use
reality. Write $d_*=\lim d/\rho^{\gamma+3}$ and
$T_*=\lim(3c_3-a_3)/(5\rho^{\gamma+5})$.

To specify the computations precisely, the face at $\gamma=1$
is common to $0<\gamma<2$. The extra face at zero contributes
the column with $H$. On jets substitute
$$
 D^i p\leadsto U^{i+1}P_i,\qquad D^i q\leadsto U^{i-1}Q_i,
 \qquad P_0=1,\ Q_0=g/2,
$$
$$
 P_{i+1}=(E+(i+1)v)P_i,\quad Q_{i+1}=(E+(i-1)v)Q_i,\quad
 v=EU/U.
$$
The arrow means coefficient at assigned weight. Divide each row
by $U^{d_0}$, multiplying also by $-j$ for $\mathcal C$ and
by $K$ for $\mathcal M$. The first equation becomes
$$
 (E-2)(U E g+H U/2)=-a_*/2.
$$
Set
$$
 L=g+H/4,\quad A=a_*/U,\quad F=d_*/(jU^3),\quad
 W=b_* K/U .
$$
The integral of the first row is $E L=W+A/4$ with $b_*$ constant
for $E$. The second row is exactly
$$
 (E+2v)\{g(Ev+v^2+2v)+W(v-2)+A(v+2)/4\}=F/2 .
$$
In particular $U^2F$ is an $E$ derivative. The other rows are
linear in $L,H,W,A,F,ZA,ZF$ with coefficients polynomial in $v$
and its Euler derivatives, plus $T_*/U^5$ in $\mathcal N$.
[The verifier](signed.py) derives these equations by the above
substitutions, with $X$ there denoting $x$, and $G,U,V,A,D,Z$
in its final polynomial ring denoting $L,H,W,A,F,Z$ respectively.
The phase sign cancels using the growing parts $b=-Ia,c=Id$.
The identities and the specific evaluations used below are in
[signed.txt](signed.txt). Reproduce by

    SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/signed.py

## 2. An infinite place of the coefficient curve

Choose any place over $k=\infty$ on this **residue** curve.
Write $U\sim c k^m$, $c\ne0$, $m$ rational. Then $v\to m$ and
all positive Euler derivatives of $v$ tend to zero. Here $Z$ is
a nonzero constant times $K$, including in the stated degree-two
extension. For reference the coefficients in $\mathcal C$ on
$L,H,W,A,F$ at constant $v=m$ are
$$
 2m^2(m+2),\quad -m(m+1)(m+2)/2,\quad
 2(m+2)(m-1),\quad m(m+2)/2,\quad -1/2 .
$$
In $\mathcal M$ those on $ZA,ZF$ are $2m(m-1),2$.
The integral $EL=W+A/4$ bounds the size of $L$ by the largest
of $1,K/U,1/U$ with absent terms dropped, since $E$ preserves
every nonzero Puiseux exponent with nonzero multiplier.

Suppose $m>0$. If $H=K$, its term dominates $\mathcal C$,
impossible. Hence $H=0$ and $g=L\ne0$. If $W\ne0$, $m=2$
is impossible by taking the constant term of $EL$. Otherwise
$L\sim W/(2-m)$, since for $m>2$ a nonzero integration constant
would dominate $\mathcal C$. The leading $\mathcal C$ now requires
$3m-2=0$. At $m=2/3$ the $ZA$ term in $\mathcal N$ has zero
coefficient and that row divided by $L$ tends to $-4096/243$.
Indeed $ZF=o(L)$ and the direct term also drops out.

Thus $W=0$. A nonzero integration constant is still impossible.
Now $A\ne0$, $L\sim-A/(4m)$ and the $ZA$ term of $\mathcal M$
forces $m=1$. At that value the linear response of the $ZA$
coefficient to a first term of $v-1$ proportional to $k^{-h}$
is $2-h$. Every other term in $\mathcal M$ is $O(A)$, so
$v-1=O(k^{-2})$. At $h=2$ the response is zero in $\mathcal M$
and also in $\mathcal N$ by the checked factor
$2(h-1)(h-2)/15$. Put $d_0'=\lim ZF/A$. At order $A$ the two rows
therefore require $12+2d_0'=8-4d_0'/15=0$, impossible.

For $m=0$, the $W$ term would be of order $K$ with nonzero
coefficient in $\mathcal C$ while the $L,H$ coefficients vanish
at this order. Hence $W=0$. Taking constant terms in $EL$ and
in the Euler derivative equal to $U^2F/2$ gives $A=F=0$.

For $m<0$ a nonzero $ZF$ would dominate $\mathcal M$ since
$2-3m>2-m$, so $F=0$. If $W\ne0$ then $L\sim W/(2-m)$ and
$\mathcal C$ forces $m=-2$. The leading $\mathcal M$ then reads
$-576L+12ZA$ at order $k^4$, forcing $W=ZA/12$ identically.
If $W=0$ a nonzero $ZA$ would dominate that same equation.

## 3. Rigidity of the leading forms

In the case $W=ZA/12\ne0$ the coefficients of $L,H$ in
$\mathcal C$ vanish identically at $v=-2$, as does the $A$
coefficient. If $v+2$ had first exponent $-h<0$, at relative
order $k^{-h}$ compared to $ZA$ its multiplier in this equation
would be
$$
             (h^2-2h-16)/48 ,
$$
using $L/(ZA)\to1/48$. This has no rational root. Thus $v=-2$,
so $U=B/K$ and integration gives exactly the first form in U.

Otherwise $W=A=F=0$, $L=C$ constant. If $H=0$ then $C\ne0$.
The top of $\mathcal C$ forces $m=0$ or $-2$, with zero excluded
by the $-64C$ term in $\mathcal M$. At $-2$ the linear multiplier
of $\mathcal C/C$ for a perturbation of $v$ of order $k^{-h}$ is
$(h+2)(h+4)$. This proves the second form.

For $H=K$, $\mathcal C$ forces $m=-2,-1,0$. At each $m$ a
solution is
$$
               v=(m+2)K/(K-4C)-2 .
$$
Substitution in the three rows, omitting the direct term, is
checked with $T=K/(K-4C)$, $E T=2T-2T^2$, using the linearity
in $C,K$ to set their normalized values to $(T-1)/4,T$.
A first difference of order $k^{-h}$ from this expression would
give in $\mathcal C/K$ the respective multipliers
$$
  -(h+2)^2/4,\qquad -(h^2-2)/4,\qquad -(h-2)^2/4 .
$$
The only possible positive rational root is $h=2$ in the last case,
where $\mathcal M/K$ has multiplier $-h^2+14h-16=8$.
Therefore the expressions are exact, giving the last form.

In all cases the verifier checks $\mathcal N$ without its direct
term vanishes on the listed expressions. Thus $T_*=0$ and both
third-degree harmonics are strictly below the bound. The expressions
for $g$ are nonzero, including in the first case because $Za_*/U$
has nonzero degree-four coefficient in $k$. This also excludes
vanishing $G$ at the starting place and completes the proof.

