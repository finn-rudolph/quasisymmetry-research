# Two exceptional limits of the comparable family

**Proposition 3. CLAIM, with exact internal checks.** In the setting of
[scales.md](scales.md), suppose $0<\beta<g=2m$ and the leading solution
at this weight has
$$
 T=D_0+B/R,\qquad P^2=T^2+C,\qquad
 A_* B=8 C D_0^2+4 C^2,\qquad BC\ne0,\qquad F=L=0 ,
$$
where $A=A_*R$ in the leading equations. Assume (3).
Then $D_0\ne0$ and $D_0^2+C\ne0$.

These are the two cases where either $T$ or $P$ tends to zero at
$R=\infty$. We test whether a solution of the leading equations
can be lifted at the **same weight** to a solution of the exact
equations. All comparisons below are in a Puiseux field in $t$.
The coefficient $R$ is still transcendental over
$\overline{\mathbb C(S)}$.

## 1. A frame for a finite set of jets

Write $p_s=p/(jn), q_s=(p-jY)/(jn)$ and $\mathscr D=D/(jn)$.
For both exceptional cases $A_* B\ne0$, so
$$
              \delta=3m-\beta>m .
$$
Put $\alpha=a_0/(jn)^3$, thus $A_*=-(S+e)\alpha$. Use a scalar
$c$ of order $m$ that will be frozen in forming the jets. Set
$$
 P_i=c^{i+1}\mathscr D^i p_s,\quad Q_i=c^{i+1}\mathscr D^i q_s,\quad
 T_i=P_i-Q_i,\qquad H=c^2 K/n^2,\qquad \ell=1/(K(S+e)) .
$$
Use $P,Q,T$ without subscripts for the **current** zeroth jets in
this frame. Pick $c$ algebraically to make
$$
                  P^2-T^2-H/4=-1 .
$$
Then $c\sim t^m/d_*$ with $d_*^2=-C$. If $D_0^2=-C$ use
$d_*=D_0$. Put
$$
        U=-T_1/(2P),\qquad d=T-U .
$$
At leading order $U=B/(d_* R)$ and $d$ tends to $d_0=D_0/d_*$,
either $0$ or $1$. Here $P,T$ have limits on the conic
$P^2=T^2-1$, with $T$ nonconstant and therefore transcendental
over $\overline{\mathbb C(S)}$.

Use the full growing terms in
$$
 A=-(S+e)K c^3 \alpha t^{-\delta},\qquad
 F=-\frac{(S+e)Kc^5 d_{\rm osc}}{j(jn)^5}t^{-2\delta},\qquad
 L=\frac{c^7 c_{30}^{\rm osc}}{(jn)^7}t^{-3\delta}.
$$
Here $d_{\rm osc}$ is the growing second sine coefficient. The
orders of the small quantities, when present, are

|quantity|$c$|$\ell$|$H$|$F$|$L$|
|---|---:|---:|---:|---:|---:|
|order|$m$|$\beta$|$2m-\beta$|$\beta-m$|$3\beta-2m$|

All are strictly positive by hypothesis. In particular $F$ is
absent for $\beta\le m$. The opposite first phase has order
$2\delta>2m$ in the $A$ slot, and the opposite second phase and
both index-one cubics and opposite index-three cubic have order
$>2m$ too. By the all-phase bounds in [scales.md](scales.md) the
corresponding terms in every row remain of order $>2m$. We keep
these errors implicit, as every comparison below is through order
at most $2m$.

For precision, first form each exact equation with its multiplier
$1,-j,K,1$ and the factor $(c/(jn))^{d_{\rm row}+2}$. Prolong by
$c\mathscr D$ holding $c$ constant, and **only then** evaluate
the frozen scalar at the above choice. In the jet variables the
prolongation increments jet subscripts and has the additional rules
$$
\begin{aligned}
 \dot S &= c(S^2-1)+2\ell(S+e)Q,\\
 \dot H &= 2(P-cS-c(S+e)\ell)H,\\
 \dot\ell &= (-2P+c(S+e)+2c(S+e)\ell-2\ell Q)\ell,\\
 \dot A &= (2P-cS-2c(S+e)\ell+2\ell Q)A,\\
 \dot F &= (2P+c(e-S)-2c(S+e)\ell+2\ell Q)F,\qquad
 \dot L=3ecL .
\end{aligned}
$$
These follow from $\mathscr D K=2K(p_s-S-1/K)$,
$\mathscr D S=S^2-1+2q_s/K$ and $\mathscr D t=-et/\delta$.
They preserve the order bounds. For example, differentiating the
identity used to **choose** $c$ as if it held for the frozen
prolongation would be incorrect.

All rows are regular polynomials in the small quantities with
coefficients in the jet variables and rational in the fixed
parameters, with $n,S+e$ units. In the expansion of
[scales.md](scales.md) this follows by replacing every $K^{-1}$
by $(S+e)\ell$ and $K c^2$ by $n^2H$. We have
$H\ell=\mathcal B c^2$ with $\mathcal B=1/(n^2(S+e))$.
Any term still containing $c^2$ after that replacement can
equivalently use $n^2(S+e)H\ell$. This latter convention is used
in [normal.py](normal.py), so pure $c^2$ terms are included.
Prolongations preserve total degree lower bounds in
$c,\ell,H,F,L$.

## 2. Elimination with unit pivots

Subscripts on rows in this proof count **additional frozen derivatives**.
Use the fourteen equations
$$
  \mathcal Q_{0,\ldots,5},\quad \mathcal C_{0,\ldots,4},
          \quad\mathcal M_{0,1,2}
$$
for the fourteen slots
$$
       P_1,\quad (P_i,Q_i)_{2\le i\le 7},\quad A .
$$
Here $P^2=T^2-1+H/4$, $Q=P-T$ and $Q_1=P_1+2P(T-d)$.
At $c=\ell=F=L=0$ for arbitrary $H,d$ the simultaneous equations
including all the residuals below have the family solution
$$
 \dot P=-2TU+H/4,\quad\dot T=\dot U=-2PU,\quad \dot H=2PH,\qquad
 A=(4-8d^2)/U-2Hd .
$$
It gives all higher jets by differentiation. This is the affine
family of [the leading equations](scales.md), with $C=-1$.
At zero small quantities the actual limiting jets are precisely
these by the leading derivation. The displayed choice of slots
has invertible Jacobian for generic $T$ at both $d_0$. A witness
for both determinants is the rational point
$$
                         P=3/4,\quad T=5/4 .                    \tag{6}
$$

Thus one can solve formally for the slots at fixed $S,T,d$, with
coefficients regular near (6) and $d=d_0$. Equivalently, expand in
the small quantities and solve with the same Jacobian at each
degree. The unique series applies to the actual jets by the
unit determinant, also when $T,d$ are substituted at their current
values. The $>2m$ errors do not affect the solution through $2m$.
After substitution retain
$$
             \mathcal M_3,\quad\mathcal M_4,\quad
             \mathcal N_0,\quad\mathcal N_1 .
$$
Every residual vanishes at $c=\ell=F=L=0$ for all $H,d$ by the
family, so there are **no pure $H$ or $d-d_0$ errors**. The only
terms involving $L$ are $3L/5$ in $\mathcal N_0$ and
$9ecL/5$ in $\mathcal N_1$. Indeed the original third-degree
dependence in these four undifferentiated rows is just
$(3c_3-a_3)/5$ in $\mathcal N$.

All evaluations at (6) below are tests of identities or ranks in
the function field of the conic. Retain $S$ as a free parameter.
In particular, a nonzero minor at (6) gives independence even over
an algebraic extension of the generic coefficient field. When a
ratio of two sources varies with $T$, we substitute its known
function of $T$ before evaluating. We never require that a general
unknown Puiseux correction have a regular specialization to (6).

## 3. The limit $d_0=0$

At (6) and $d=0$, the degree-one part of $\mathcal M_3$ is
$$
               -192 S c/19 - 4608\ell/95 .
$$
The coefficient of $F$ in the linear part of $\mathcal N_1$ is
$32/55$. Thus either the $c$ or the $\ell$ column, taken with
the $F,L$ columns, has rank three there. If $\beta\ne m$, compare
at the smallest order among the present sources $c,\ell,F,L$.
At most one of $c,\ell$ occurs at that order, which is impossible
by this rank test. Here $H$ may be larger than all sources, but
always comes with a source factor.

Now $\beta=m$, $\delta=2m$. The ratio in the residue field is
$$
     \lim\ell/c=\frac{d_*^2 U}{(S+e)B}=\frac{\alpha U}{4C}
$$
where $U=T$ on this limiting conic. Hence $\mathcal M_3$ at (6)
requires $S+3\alpha/(2C)=0$. This constraint cannot be reconciled
with the arclength variation of the leading coefficient $C$.

To see this use $\varepsilon=t^m$ in place of $c$, so
$\mathscr D\varepsilon=-e\varepsilon/2$. Use $P,Q$ now for the
limits of $\varepsilon p_s,\varepsilon q_s$ in the original leading
frame, so $P^2=C+B^2/R^2$, $Q=P-B/R$. Put
$$
 V=2p_s q_s-q_s^2-K/(4n^2),\qquad
 G_\varepsilon=\varepsilon^2 V,\qquad
 J_\varepsilon=\varepsilon^3\mathscr D V .
$$
Then $G_\varepsilon\to C$ and $J_\varepsilon=O(\varepsilon)$.
Indeed the frozen jets differ from the family at the **current**
$T,d,H$ by $O(\varepsilon)$ since all sources are $O(\varepsilon)$.
On that family $\dot{(P^2-T^2-H/4)}=0$, and $\varepsilon/c$ is a
unit. This gives the bound even with fractional lower corrections
to $d$.

Let $j_1=[\varepsilon]J_\varepsilon$. The first row gives
$$
                         (E-2) j_1=S C-\alpha/2 .
$$
For detail, in the frozen frame the terms of degree one in
$c,\ell$ at $H=0$ in $\mathcal Q_0$ are
$-4Sc(PG+\dot G/2)/3-2\ell A P/3$ with $G=2P Q-Q^2$,
checked before elimination. With scalar $\varepsilon$,
$\ell A=-\alpha\varepsilon$ and $\dot G$ has zero limit.
The leading part $4f/3$ is
$4(\varepsilon^4\mathscr D^2 V-2\varepsilon p_s J_\varepsilon)/3$
modulo $O(\varepsilon^2)$ since $H=O(\varepsilon)$ and
$\dot H-2PH=O(\varepsilon^2)$, also after a frozen derivative.
In $\varepsilon^4\mathscr D^2 V$ one can use
$\varepsilon\mathscr D J_\varepsilon$ to this accuracy. This proves
the stated equation after division by $4P/3$.

Write $g_1=[\varepsilon]G_\varepsilon$. In
$\varepsilon\mathscr D G_\varepsilon
   =J_\varepsilon-e\varepsilon G_\varepsilon$
all coefficients at powers of $\varepsilon$ strictly between
$0$ and $1$ are $E$-constants by induction. The only part of the operator
outside the $R$ derivative is $O(\varepsilon)$ on coefficients and
logarithmic powers. Therefore
$$
 \begin{aligned}
 j_1 &= b_1 R-SC/2+\alpha/4,\\
 P E g_1 &= j_1-(S^2-1+2Q/R)C'(S)-e C .
 \end{aligned}
$$
At $R=\infty$, $1/P$ has nonzero constant and no $R^{-1}$ term,
and $Q$ is bounded. Since an Euler derivative of an algebraic
function has zero constant coefficient, this gives
$$
            (S^2-1)C'(S)+(S/2+e) C=\alpha/4 .
$$
But $C=-3\alpha/(2S)$ with $\alpha$ a nonzero constant does not
satisfy this identity in the independent variable $S$.
This excludes $d_0=0$.

## 4. The limit $d_0=1$

Write $r=d^2-1$, and let $X$ be the largest in size of $c,\ell,F$
(order the minimum of their orders). The linear terms in those
three sources at $H=0$ are divisible by $r$ in $\mathcal N_0$ and
by $r^2$ in $\mathcal M_3,\mathcal M_4,\mathcal N_1$. These
divisibilities hold symbolically on the conic for variable $d$.
After division, their values at $d=1$ and (6) are

|row|$S c$|$F$|$\ell$|
|---|---:|---:|---:|
|$\mathcal N_0$|$448/195$|$16/39$|$-512/65$|
|$\mathcal M_3$|$-5184/65$|$-1728/65$|$13824/13$|
|$\mathcal M_4$|$2592/13$|$864/13$|$-34560/13$|
|$\mathcal N_1$|$896/65$|$32/13$|$-3072/65$|

In addition to the exact $L$ terms and these linear terms at
current $d$, use the degree-two part in $c,\ell,F,H$ at $d=1$.
The remaining error is
$$
         O\big(X(H+X)(r+H+X)\big)
$$
in order notation, where sums here and below stand for the
largest size without cancellation. This follows by regularity
and the exact zero-source family of section 2. The degree-two
coefficients used below are in [certificate.txt](certificate.txt).
In them $H\ell$ is written $\mathcal B c^2$.

### $\beta<m$

There is no $F$, and a present $L$ would have order
$3\beta-2m<\beta$, impossible in $\mathcal N_0$. Now $X=\ell$,
$H=o(\ell)$ and the $\mathcal N_0$ coefficient in the table
gives $r=O(\ell)$. In $\mathcal M_3$ only the $\ell^2$ term
survives at order $2\beta$. Its coefficient at (6) is
$2752928/169$, a contradiction.

### $\beta>m$

Set $f_0=\beta-m\in(0,m)$. The orders of $H$ and, if present,
$L$ are $m-f_0$ and $m+3 f_0$.

* With $F$ present its order is $f_0$, so $X=F$ in size.
  The $\mathcal N_0$ equation gives $r=O(H+F)$ since $L=o(HF)$
  when present. At the size $F(H+F)$ we see the $F^2,HF$ columns
  in $\mathcal M_3,\mathcal M_4$, taking only the larger one if
  unequal. Their determinant at (6) is $-404991/4394\ne0$.
* With $F$ absent, $X=c$ and $H$ dominates $c$. At size
  $c(r^2+H)$ in $\mathcal M_3,\mathcal N_1$ the possible columns
  are those of $c r^2,c H$. This also covers $r=0$. The term
  $c L$ is smaller, and so are $\ell r^2$ and $H\ell$.
  Their two-column determinant at (6) is
  $5056128 S^2/4225\ne0$.

In both cases independence makes cancellation impossible. Even if
the two monomials have equal order and their ratio depends on the
conic parameter, the rank obstruction applies.

### $\beta=m$

Again $F$ is absent. A present $L$ would have order $m$, impossible
in $\mathcal N_0$ since $r=o(1)$. Now $c,\ell,H$ have the same
order. Let $v$ denote the value of $\lim\ell/c$ at (6). This is
well defined and nonzero, as the ratio on the conic is
$d_*^2(T-1)/((S+e)B)$. Also $\lim H/c$ at (6) is $\mathcal B/v$.

If $v\ne7 S/24$, the first row of the table forces $r=O(c)$.
If $v=7 S/24$, the $\mathcal M_3$ row still gives $r^2=O(c)$
because the tabulated coefficient on $S c,\ell$ at this ratio
is nonzero. In the latter case, if $r^2$ has the same order as
$c$, the $\mathcal M_3$ equation determines its leading ratio to
$c$ as a regular function near (6) by that same nonzero coefficient.
Equivalently one can cross-multiply to eliminate this unknown
before evaluating.

Thus at order $c^2$ at (6), take
$\mathcal M_4+5\mathcal M_3/2$ to cancel any $r^2c,r^2\ell$
contributions. The terms involving $H$ and $\mathcal B$ cancel
as well. The requirement becomes
$$
 \frac{-128720 S^2+1189184 S v-2620704 v^2}{507}
                 -124ev+16=0 .
$$
At $v=7 S/24$ it reads $-19 S^2/2-217 e S/6+16=0$, impossible.
Otherwise $r=O(c)$, so we may also impose the ordinary quadratic
part of $\mathcal N_1$ at (6), divided by $c^2$,
$$
 -4144 S^2/507+(378/65)S\mathcal B/v
       +(12800/169) S v-(1296/65)\mathcal B-(27648/169)v^2=0 .
$$
At any place $S=\infty$ the preceding equation from the two
$\mathcal M$ rows requires $v\sim z S$ with $z\ne0$ by degree.
But the two leading quadratics in $z$ have gcd one by
[certificate.py](certificate.py). This excludes the tie and
completes the proposition.

## Exact checks

Run from the root

    SW_THREADS=1 swarm/sw run X160 -u swarm/X160/certificate.py

The [transcript](certificate.txt) includes the pivots, the
specialized projected first and second terms, and the nonvanishing
tests. [lift.py](lift.py) groups every signed term by the remaining
powers of $1/K,c$ and generates the exact family jets.
[normal.py](normal.py) builds the full differentiated equations
through degree two and solves the linear and quadratic variations
at (6) with rational matrices, also including the square-root
variation of $P$. Substituting the solved variations by direct
products modulo the cube of an auxiliary parameter checks the
second-order residuals of all nineteen equations.
[tangent.py](tangent.py) separately implements
the Jacobian elimination algebraically for the first variation in
$c,\ell,F,L$ at $H=0$. It uses the differentiated $\mathcal Q$ and
$\mathcal C$ to eliminate the higher jets, leaving three pivots
for $\mathcal M_{0,1,2}$. The numerator of a projected row has
the extra factor $\det\, U^2$ from Cramer's rule and clearing the
$A$ denominator. The verifier checks the stated factors of
$d^2-1$ before specialization. In these scripts the code names
T, V, B stand respectively for $L,d,\mathcal B$ in the final
coefficient tests. No oscillator phases or profile parameters
are fitted at the test point.
