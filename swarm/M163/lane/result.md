# M163 — result

**Summary.**

- *Clean form of (T)* (Theorem C, equivalent to (T)): **every nonconstant solution of the fifth-order system is
  isolated** — it has no deformation among such solutions except a shift of $s$; equivalently there are only finitely
  many nonconstant solutions up to shifts, each an algebraic curve. In terms of fields (Theorem D, from (T)): the
  seven invariants along the axis are pairwise algebraically dependent, and a profile has only finitely many
  non-Killing realizations up to motions.
- *Why it holds, as far as a reason goes* (Theorems A, B, E, proved here without (T)): the eight rows are four; the
  four say that the six constants of levels 4 and 5 are *functions on the chart* (a profile map
  $\Pi:U\dashrightarrow\mathbb C^6$ of rank $6=\dim U-1$), so $Z$ is a fibre of $\Pi$ and is a curve for all constants
  outside a closed set of codimension $\ge2$; there (T) is true for a trivial reason. The shape of the rows at every
  order (one scalar plus the $W$-conditions) comes from one divergence identity.
- *Where the reason stops* (Theorem G, proved here with an interval-arithmetic certificate): **the first-order
  version of (T) is false.** The first-order version — "the linearized fifth-order system along a solution has no
  solutions except the velocity", i.e. the tangent spaces of the invariant locus $Z_\infty$ have dimension $\le1$ —
  implies (T) and is what rank counts, observability and infinitesimal rigidity prove. But there are real,
  stellarator-symmetric, axisymmetric Killing data $p^*$ at which the linearized fifth-order system has a
  two-parameter family of oscillating non-Killing solutions (the tangent space of $Z_\infty$ is two-dimensional).
  There the truth is of second order: certified nonzero second-order coefficients show that no invariant surface
  passes through $p^*$, and more: **for all constants near those of $p^*$, every solution of the fifth-order system
  near $p^*$ is constant (Killing)**. So at such data the rigidity is real but not infinitesimal, and it is decided by
  the values of particular numbers, not by a count. (The method — expansion in the amplitudes of the surviving modes,
  sorted by frequency — is general; for Killing data with one surviving mode it gives a dichotomy: either the
  invariant curve of $D$ along the mode consists of solutions, or there are no nonconstant solutions nearby for any
  nearby constants.) What Theorem G does *not* show is that (T) itself needs such
  numbers: (T) concerns nonconstant solutions only, and the first-order statement restricted to nonstationary points
  ((T₁′) below) is open — I know no nonconstant solution on which to test it.
- *My answer to "conceptual or irreducibly computational"*: the form of (T) and its truth at general constants are
  conceptual. For its truth at all constants I have neither a conceptual reason nor a proof that there is none; what
  I can say precisely is which features a soft argument has to get past: the jumped fibres of the profile map (if
  they exist: open), and the fact that the invariant scheme $V(D^kR_i)$ is not reduced at resonant Killing data
  (Theorem G), so that a uniform first-order argument cannot work.

What is proved here independently of the long proof of (T): Theorems A, B, C, E, F, G and parts (i), (ii), (iv) of
Theorem D. What uses (T): Theorem D (iii) and Corollary D′. What stays open: a proof of (T) on the exceptional
constants by an argument rather than by cases (Section 5).

Notation. $\kappa$ denotes the fourteen constants, $\kappa_{\rm low}=(\delta,h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},
\ell_{FG},\ell_{GG})$, always $\delta\ne0$. $Z(\kappa)\subset U$ is the zero set of the eight rows,
$\operatorname{Stat}=\{p\in U: D(p)=0\}$, and $Z_\infty(\kappa)=V(D^kR_i:\ 0\le i\le7,\ k\ge0)$. Put
$$b:=a+\delta t,\qquad Da=h_F-a^2-2\delta tc,\qquad Db=h_F-b^2+2\delta td\ \ (=Da+\delta\,Dt).$$
(For real data $b=\bar a$, and $a=g/K$, so $Da\cdot Db=|(g/K)'|^2$.) $\mathsf M$ is the symmetric trilinear form on
$\mathbb C^2$ with $\mathsf M(X,X,X)=m_{FFF}X_1^3+3m_{FFG}X_1^2X_2+3m_{FGG}X_1X_2^2+m_{GGG}X_2^3$, and $v_a=(1,a)$,
$v_b=(1,b)$.

---

## 1. Statements

### Theorem A (the eight rows are four)

In $\mathcal O\otimes\mathbb Q[\text{constants}]$ the following four identities hold:
$$
\begin{aligned}
R_4&=\tfrac4t R_3+tc\,R_1-\tau_1R_0,\\
R_5&=\tfrac6{t^2}R_3+\big(c+\tfrac a4\big)R_1+tc\,R_2+\tfrac14\,DR_1-\tau_2R_0,\\
R_6&=\tfrac4{t^3}R_3+\tfrac1t\big(\tfrac23c+\tfrac23d+\tfrac16a\big)R_1+\big(c-\tfrac16a\big)R_2+\tfrac1{6t}DR_1+\tfrac16DR_2-\tau_3R_0,\\
R_7&=\tfrac1{t^4}R_3+\tfrac1{t^2}\big(\tfrac16c+\tfrac16d+\tfrac1{24}a\big)R_1+\tfrac1t\big(\tfrac14c+\tfrac14d-\tfrac1{24}a\big)R_2
      +\tfrac1{24t^2}DR_1+\tfrac1{24t}DR_2-\tau_4R_0,
\end{aligned}
$$
with
$\tau_1=-2cd+cu-\tfrac16\delta\omega_G$, $\ \tau_2=\tfrac1t(-4cd+\tfrac52cu-\tfrac12dv-\tfrac12\delta\omega_G)$,
$\ \tau_3=\tfrac1{t^2}(-2cd+2cu-dv-\tfrac12\delta\omega_G)$, $\ \tau_4=\tfrac1{t^3}(\tfrac12cu-\tfrac12dv-\tfrac16\delta\omega_G)$.

Consequently, for every value of the constants:

1. $(R_0,\dots,R_7)=(R_0,R_1,R_2,R_3,DR_1,DR_2)$ as ideals of $\mathcal O$; in particular
   $Z=V(R_0,R_1,R_2,R_3,DR_1,DR_2)$.
2. An irreducible $D$-invariant $S\subset U$ satisfies $R_0,\dots,R_7\in I(S)$ if and only if
   $R_0,R_1,R_2,R_3\in I(S)$.

So **(T) is equivalent to (T) with the four rows $R_0,R_1,R_2,R_3$**: one scalar of level 4 ($R_0=\Xi_4-h_{FFF}$), the
two "$W$-rows" of level 5 (a mirror pair: $R_1\circ j=-t\,R_2$ for $j(t,c,d,a,u,v,\eta;\delta)=(t,d,c,a+\delta
t,v,u,-\eta;-\delta)$), and one scalar of level 5 ($R_3=-\tfrac1{24}(h_{FFFF}-\widetilde\Xi_5)$, with
$\widetilde\Xi_5$ free of $h_{FFFF}$).

### Theorem B (the fifth-order conditions are the fibres of a profile map; (T) is trivial off a set of codimension 2)

Fix $\kappa_{\rm low}$ with $\delta\ne0$.

1. *(The four rows, solved for the six constants.)* $R_0=\Xi_4-h_{FFF}$;
   $R_1=-\frac\delta t\big(\mathsf M(v_a,v_a,v_b)-\mathcal N_1\big)$,
   $R_2=-\frac\delta{t^2}\big(\mathsf M(v_a,v_b,v_b)-\mathcal N_2\big)$ with $\mathcal N_1,\mathcal N_2\in\mathcal
   O[\kappa_{\rm low}]$; and $(R_1,R_2,DR_1,DR_2)^{\!\top}=A\,m+r$ with $m=(m_{FFF},m_{FFG},m_{FGG},m_{GGG})^{\!\top}$,
   $A,r$ free of $m,h_{FFF},h_{FFFF}$, and
   $$\det A=-\,\delta^8\,t^{-2}\;Da\cdot Db .$$
   Hence on $U^\circ=U\setminus\{Da\cdot Db=0\}$ there are regular functions
   $$\Pi=(\Xi_4;\ M_{FFF},M_{FFG},M_{FGG},M_{GGG};\ \Xi_5):\ U^\circ\to\mathbb C^6,\qquad M=-A^{-1}r,\quad
   \Xi_5=\widetilde\Xi_5\big|_{m=M,\ h_{FFF}=\Xi_4},$$
   depending only on $\kappa_{\rm low}$, such that for $P\in U^\circ$:
   $$P\in Z(\kappa)\iff \Pi(P)=(h_{FFF};m;h_{FFFF}).$$
   That is, **$Z(\kappa)\cap U^\circ$ is the fibre of the profile map $\Pi$ over the six constants of levels 4 and 5.**
2. *(Count.)* $\Pi$ has rank $6=\dim U-1$ at a general point. The incidence variety
   $\mathcal Z=\{(P,\kappa):P\in Z(\kappa)\}\subset U\times\{\delta\neq0\}\times\mathbb C^{13}$ is irreducible of dimension
   $15$ and dominates $\mathbb C^{14}$.
3. *(Exceptional constants.)* The set $\mathcal E_0$ of constants $\kappa$ ($\delta\neq0$) for which $Z(\kappa)$ has an
   irreducible component of dimension $\ge2$ is contained in a Zariski-closed set $\mathcal E\subset\mathbb C^{14}$ of
   dimension $\le12$, stable under the scaling symmetry. For $\kappa\notin\mathcal E_0$, $Z(\kappa)$ is empty or a curve
   (every component has dimension exactly 1).
4. *(Consequence for (T).)* For $\kappa\notin\mathcal E_0$, (T) holds for the trivial reason $\dim Z(\kappa)\le1$,
   and every solution of $P'=D(P)$ with values in $Z(\kappa)$ — constant or not, real or complex — has Zariski closure
   a point or a component of the explicit curve $Z(\kappa)$. For every $\kappa$, an $S$ as in (T) must lie in a
   component of dimension $\ge2$ of $Z(\kappa)$, hence in the set where the $6\times7$ Jacobian
   $\partial(R_0,R_1,R_2,R_3,DR_1,DR_2)/\partial P$ has rank $\le5$. So **(T) is equivalent to: for
   $\kappa\in\mathcal E_0$, no component of dimension $\ge2$ of the fibre $Z(\kappa)$ contains an irreducible
   $D$-invariant subvariety of dimension $\ge2$ on which $D\neq0$.**

*General form of items 3 and 4* (it is all that their proof uses; no derivation occurs in it). Let $X$ be a variety,
$\mathcal Z\subset X\times\mathbb C^N$ closed and irreducible of dimension $N+1$, with fibres $Z(\kappa)$ over
$\mathbb C^N$, and suppose that at one point of $\mathcal Z$ the fibre through it has a one-dimensional Zariski tangent
space. Then the $\kappa$ whose fibre has a component of dimension $\ge2$ lie in a closed subset of $\mathbb C^N$ of
dimension $\le N-2$, and for every other $\kappa$ the Zariski closure of any connected analytic curve in $Z(\kappa)$ —
in particular of any solution of any differential equation whose solutions stay in $Z(\kappa)$ — has dimension
$\le1$. For the chart system $N=14$, and $\dim\mathcal Z=15$ is the statement that the conditions through level 5
determine exactly $\dim U-1=6$ constants as functions on $U$ (items 1, 2).

### Theorem C (isolation form of (T); a general equivalence)

Let $X$ be a smooth complex affine variety, $D$ a derivation of $\mathcal O(X)$, $R_1,\dots,R_N\in\mathcal O(X)$,
$Z=V(R_i)$, $Z_\infty=V(D^kR_i)$, $\operatorname{Stat}=\{D=0\}$. The following are equivalent.

- **(T)** There is no irreducible $D$-invariant closed $S\subset Z$ with $\dim S\ge2$ and $D|_S\ne0$.
- **(C1)** $\dim\big(Z_\infty\setminus\operatorname{Stat}\big)\le1$.
- **(C2)** *(finiteness)* There are finitely many irreducible curves $C_1,\dots,C_N\subset X$ such that every
  nonconstant holomorphic or real-analytic solution of $P'=D(P)$ with values in $Z$ has its image in one $C_i$.
  (Then $Z_\infty\setminus\operatorname{Stat}=\bigsqcup_i(C_i\setminus\operatorname{Stat})$ is a smooth curve, and
  each $C_i\setminus\operatorname{Stat}$ is a single complex orbit.)
- **(C3)** *(isolation)* Every $p\in Z_\infty\setminus\operatorname{Stat}$ has a neighbourhood $V$ with
  $Z_\infty\cap V=$ the local orbit of $p$.
- **(C4)** *(rigidity)* Every holomorphic family $P_\tau(s)$ of solutions with values in $Z$ with $P_0$ nonconstant
  is $P_\tau(s)=P_0(s+\sigma(\tau))$.

Moreover (*isolated* $\Rightarrow$ *algebraic*, for a single solution and an arbitrary, possibly infinite, set of
constraints): if $P$ is a nonconstant solution with values in $Z$ and $Z_\infty$ coincides with the orbit of $P$ near
one nonstationary point of $P$, then the image of $P$ lies on an irreducible algebraic curve; and a sufficient
condition for this is that the differentials $d(D^kR_i)$ span a space of dimension $\ge\dim X-1$ at that point.

For the chart system this gives the clean equivalent of (T):

> **(T) $\iff$ for every $\kappa$ with $\delta\ne0$, every nonconstant solution of the fifth-order system
> ($P'=D(P)$, $P\in Z$) is isolated: it has no deformation among such solutions other than a shift of $s$.
> Equivalently: there are only finitely many nonconstant solutions up to shifts, each an algebraic curve.**

### Theorem D (fields)

Let $(\mathbf B,\mathbf u)$ be a pair along $\Gamma$ with $W=w_0\ne0$ on $\Gamma$, normalized as in Part B, with
constants $\kappa$, and $\Gamma_1\subset\Gamma$ a subarc on which $Q\ne0$, with its curve $P:\Gamma_1\to U$.

1. $P(\Gamma_1)\subset Z(\kappa)=V(R_0,R_1,R_2,R_3,DR_1,DR_2)$, and at every point of $\Gamma_1$ where
   $(g/K)'\neq0$ the six constants $h_{FFF},m_{FFF},m_{FFG},m_{FGG},m_{GGG},h_{FFFF}$ are the values at $P(s)$ of the
   six rational functions $\Xi_4,M_\bullet,\Xi_5$ of Theorem B: *the six constants of levels 4 and 5 can be read off
   from the seven invariants at a single point of the axis.* If $P$ is not constant, $(g/K)'\ne0$ outside a discrete
   subset of $\Gamma_1$ (if $g/K$ is constant, $\mathbf u$ is Killing near $\Gamma_1$).
2. *(Without (T).)* If $\kappa\notin\mathcal E_0$, the Zariski closure of $P(\Gamma_1)$ is a point — and then
   $\mathbf u$ is a Killing field near $\Gamma_1$ — or an irreducible component of the curve $Z(\kappa)$.
3. *(With (T).)* For every $\kappa$: any two of the seven functions $t,c,d,a,u,v,\eta$ of arclength are
   algebraically dependent over $\mathbb C$; there are finitely many irreducible curves $C_1,\dots,C_N\subset U$,
   depending only on $\kappa$, such that either $P$ is constant (and $\mathbf u$ is Killing near $\Gamma_1$) or
   $P(\Gamma_1)$ lies on exactly one $C_i$ and $P'\neq0$ everywhere.
4. *(Without (T): local rigidity at generic Killing data, Theorem F.)* If $(P(s_0),\kappa)$ is close enough to a
   generic Killing datum, then $P$ is constant and $\mathbf u$ is Killing near $\Gamma_1$. ("Generic" cannot be
   dropped from the first-order argument, by Theorem G.3; at the certified resonant data the conclusion still holds,
   by the second-order argument of Theorem G.5.)

**Corollary D′ (finiteness; uses (T)).** For a given profile $(h,w)$ (all Taylor coefficients, $w_0\ne0$) the
non-Killing pairs with $Q\neq0$ are, up to Euclidean motions and sliding the base point along the axis, finite in
number: there are finitely many maximal real solution curves $P^{(1)},\dots,P^{(N)}$ of $P'=D(P)$ such that for every
such pair $P(s)=P^{(j)}(s+s_0)$ on $\Gamma_1$, and two pairs with the same profile whose curves $P_1,P_2$ take a common
value at points $x_1,x_2$ of their axes are congruent near these points.

### Theorem E (the conditions of the expansion at every order: one scalar plus the $W$-conditions)

Let $\chi=s+\sum_{n\ge2}\chi_n$ be harmonic (a formal expansion along $\Gamma$ as in Part B, the functions
$K,c_2,c_3,\dots$ of $s$ arbitrary), $\mathbf B=\nabla\chi$, $F,G,H,W$ as in Part B, and let $h,w$ be (formal) series
at $(1,0)$ with $w(1,0)\neq0$ and $\partial_Gh=h\,\partial_G\log w+G\,\partial_F\log w$. Put
$\varepsilon_H=H-h(F,G)$ and $\varepsilon_W=1/W-1/w(F,G)$. Let $\partial_G:=W^{-1}(\mathbf B\times\nabla F)\cdot\nabla$
(the derivative in $G$ at fixed $F$ and $\chi$).

1. *(Divergence identity.)*
   $$\partial_G\Big(\frac{\varepsilon_H}{W}\Big)=-\,\mathbf B(\varepsilon_W)+\varepsilon_H\,\partial_G\varepsilon_W-h_G(F,G)\,\varepsilon_W .
   \tag{DI}$$
2. *(Level structure.)* Let $n\ge3$ and assume levels $<n$. Then
   $$\frac1{w_0}\,\partial_{G_1}\,(H-h)_{n-1}=-\,\mathcal B_1\big[(\varepsilon_W)_{n-2}\big],\qquad
   (\varepsilon_W)_{n-2}=-w_0^{-2}(W-w)_{n-2},$$
   where $F_1=K\bar\zeta+\bar K\zeta$, $G_1=g\bar\zeta+\bar g\zeta$ are linear coordinates on the normal plane,
   $\partial_{G_1}$ is the derivative in $G_1$ at fixed $F_1$, and $\mathcal B_1=\partial_s+2(\bar
   Q\zeta\partial_{\bar\zeta}+Q\bar\zeta\partial_\zeta)$. Consequently
   $$(H-h)_{n-1}=\lambda_n(s)\,F_1^{\,n-1}+\mathcal L_n\big[(W-w)_{n-2}\big],$$
   with $\mathcal L_n$ linear in the coefficients of $(W-w)_{n-2}$ and their first $s$-derivatives: **level $n$
   consists of the $W$-conditions $(W-w)_{n-2}=0$ and of one scalar equation $\lambda_n=0$**, which is the equation
   for the single new $F$-derivative $h_{F^{n-1}}$ of $h$. (If levels $<n$ fail only by the scalar of level $n-1$, the
   same holds with an extra term proportional to $\lambda_{n-1}$ and no derivative of it.)
3. *(Meaning of the scalars.)* If $W=w(F,G)$ holds identically, then $H-h(F,G)=w(F,G)\,k(F,\chi)$ for a function $k$
   of two variables, and the scalar conditions of all levels together say $k\equiv0$: *$H$ is a function of $F$ along
   the surface $\{G=0\}$.*

Theorem A is the instance $n=5$ of part 2 in the chart ($n-3=2$ $W$-rows, $R_3\propto\lambda_5$, $R_0\propto\lambda_4$
giving the terms $\tau_jR_0$); the known facts "$(H-h)_2=\mathcal C_3\,F_1^2/(2K^2\bar K^2)$" and "$R_0$ carries the rest
of level 4" are the instances $n=3,4$.

### Theorem F (generic Killing solutions are isolated, already at fourth order)

Let $\mathcal K=\{(p,\kappa)\in\mathcal Z: D(p)=0\}$ (the Killing data of level 5). $\mathcal K$ is irreducible of
dimension 10. For $(p,\kappa)$ in a dense Zariski-open subset of $\mathcal K$ (which contains a dense open set of real
Killing data), with $\Lambda=\partial D/\partial P(p)$:

1. $\Lambda$ is invertible and $\operatorname{rank}\,[\,d\Xi_4\,\Lambda^k\,]_{k=0}^{6}=7$ ("the linearized axis
   dynamics is observable through $\Xi_4$ alone"). Hence $p$ is an isolated point of $V(D^k\Xi_4:k\ge1)$: near $p$
   there is *no* other point whose trajectory keeps $\Xi_4$ constant, for the same $\kappa_{\rm low}$. In particular
   $p$ is an isolated point of $Z_\infty(\kappa)$.
2. In the total space (constants free) the scheme $V(D^kR_i)\subset U\times\mathbb C^{14}$ is smooth of dimension 10
   at $(p,\kappa)$ and coincides with $\mathcal K$ near it: no family of non-Killing solutions of the fifth-order
   conditions, with whatever constants, accumulates at a generic Killing datum.

### Theorem G (the first-order version of (T) is false: resonant Killing data, where the second order decides)

For $p\in Z_\infty(\kappa)$ let $T_pZ_\infty=\bigcap_{i,k}\ker d(D^kR_i)(p)$ be the Zariski tangent space of the scheme
$V(D^kR_i)$ (at a nonstationary point it contains the velocity $D(p)$). The *first-order version of (T)* is

> **(T₁)** for all constants with $\delta\ne0$ and all $p\in Z_\infty(\kappa)$: $\dim T_pZ_\infty\le1$.

(T₁) implies (T), because $T_qS\subset T_qZ_\infty$ for every point $q$ of an invariant $S\subset Z$; it says that
the linearization of the fifth-order system along a solution has no solutions except multiples of the velocity. The
theorem says that (T₁) is false, at real data, and what replaces it there. (The failure is at stationary points. The
weaker statement **(T₁′)**: "$\dim T_pZ_\infty\le1$ at all *nonstationary* $p\in Z_\infty(\kappa)$" still implies (T),
because an $S$ as in (T) has smooth nonstationary points $q$, and there $\dim T_qZ_\infty\ge\dim T_qS\ge2$; Theorem G
does not decide (T₁′), see Section 5.)

Call the constants *symmetric* if $\omega_G=\ell_{FG}=m_{FFG}=m_{GGG}=0$, and let
$\theta(t,c,d,a,u,v,\eta)=(t,-d,-c,-a-\delta t,-v,-u,-\eta)$ (for real data: the stellarator symmetry
$P(s)\mapsto\theta P(-s)$).

1. *(Local form of (T) at a constant solution; general.)* Let $p\in\operatorname{Stat}\cap Z(\kappa)$,
   $\Lambda=\partial D/\partial P(p)$, and let $T_p$ be the largest $\Lambda$-invariant subspace of
   $\bigcap_{i=0}^{3}\ker dR_i(p)$. Then $T_p=T_pZ_\infty$; it is the
   space of initial values of the solutions of the *linearized fifth-order system*
   $\delta P'=\Lambda\,\delta P$, $dR_i(p)\,\delta P\equiv0$; and every irreducible $D$-invariant $S\subset Z(\kappa)$
   through $p$ has $T_pS\subset T_p$. So if $\dim T_p\le1$, no $S$ with $\dim S\ge2$ passes through $p$
   ("(T) holds at first order at $p$"; by Theorem F, $T_p=0$ at generic Killing data); and if $\dim T_p=2$, such an $S$
   is a surface, smooth at $p$, tangent to $T_p$.
2. *(Symmetry.)* For symmetric constants $\theta$ is an involution of $U$ that reverses $D$ and preserves $Z(\kappa)$;
   $\operatorname{Fix}(\theta)=\{d=-c,\ a=-\delta t/2,\ v=-u,\ \eta=0\}$. At
   $p\in\operatorname{Stat}\cap Z(\kappa)\cap\operatorname{Fix}(\theta)$, $\Lambda$ anticommutes with $\Theta=d\theta$:
   the spectrum of $\Lambda$ is $\{0,\pm\lambda_1,\pm\lambda_2,\pm\lambda_3\}$, and $T_p$ is $\Theta$-stable (modes
   survive in pairs $(\lambda,e)$, $(-\lambda,\Theta e)$).
3. *(Existence; certified.)* There are symmetric real constants $\kappa^*$ with $\delta\ne0$ and a real point
   $p^*\in\operatorname{Stat}\cap Z(\kappa^*)\cap\operatorname{Fix}(\theta)$ with zero torsion (a real *axisymmetric*
   Killing datum, the axis being a circle), such that
   $$\dim T_{p^*}=2,\qquad T_{p^*}=\operatorname{span}(e_1,e_2),\quad \Lambda e_1=i\omega\,e_1,\ \ \Lambda e_2=-i\omega\,e_2,
   \qquad \omega=0.512601699672\ldots$$
   (in the normalization: curvature of the axis $=1$). So at this constant solution the linearized fifth-order system
   has the real two-parameter family of oscillating solutions $\delta P(s)=\mathrm{Re}\,(z\,e^{i\omega s}e_1)$,
   $z\in\mathbb C$, none of them tangent to $\operatorname{Stat}$: **(T₁) is false.** The datum, in
   real form: $t=1$, $\delta=-0.727286667714\ldots i$, $c=-d=-\delta/4$, $a=-\delta/2$, $u=v=\eta=0$,
   $\omega_F=4.29036439513\ldots$, $\ell_{GG}=-3.885960254\ldots$, $m_{FGG}=19.3876937188\ldots$, the remaining
   constants being determined by $D(p^*)=0$, $p^*\in Z$. The same holds on a curve (modulo scaling) of symmetric
   Killing data with helical axis; fifteen of its points are certified in the same way (one of them:
   $\omega=0.767048742823\ldots$, curvature $1$, torsion $\pm0.1194\ldots$); numerically, $p^*$ is the zero-torsion point of this curve.
4. *(The second order decides.)* If $\dim T_p=2$, $T_p=\operatorname{span}(e_1,e_2)$ with $\Lambda e_i=\lambda_ie_i$,
   and a $D$-invariant surface $S\subset U$ passes through $p$ with $T_pS=T_p$, then for $i\le j$
   $$D''(p)[e_i,e_j]\ \in\ \operatorname{Im}\big(\Lambda-(\lambda_i+\lambda_j)\big)+T_p ,$$
   a condition which is not empty exactly when $\lambda_i+\lambda_j$ is an eigenvalue of $\Lambda$. At $p^*$,
   $\lambda_1+\lambda_2=0$ is an eigenvalue (item 2) and $D''(p^*)[e_1,e_2]\notin\operatorname{Im}\Lambda$
   (certified: a $4\times4$ determinant $\Omega\ne0$). Hence **no $D$-invariant irreducible $S\subset Z(\kappa^*)$ with
   $\dim S\ge2$ passes through $p^*$** — the conclusion of (T) at $p^*$, obtained here without (T), from a
   second-order coefficient of $D$ and not from the first-order data, which are those of a smooth invariant surface.
5. *(Rigidity at second order, constants free.)* Let $(p,\kappa)\in\mathcal K$ with $\dim T_p=2$,
   $T_p=\operatorname{span}(e_1,e_2)$, $\Lambda e_j=\lambda_je_j$, $\lambda_1=-\lambda_2\ne0$, and
   $2\lambda_1,2\lambda_2$ not eigenvalues of $\Lambda$. Put, for $j=1,2$ and $i\le3$,
   $$q_j=-\tfrac12(\Lambda-2\lambda_j)^{-1}D''(p)[e_j,e_j],\qquad
   \rho_j(R_i)=dR_i(p)\,q_j+\tfrac12R_i''(p)[e_j,e_j]$$
   (derivatives with respect to $P$; $\rho_j(R_i)$ is the coefficient of $\varepsilon^2e^{2\lambda_js}$ in $R_i$ along
   the solution $p+\varepsilon\,e^{\lambda_js}e_j+O(\varepsilon^2)$ of $P'=D(P)$). If $\rho_1(R_i)\ne0$ for some $i$ and
   $\rho_2(R_{i'})\ne0$ for some $i'$, then there is a neighbourhood $N$ of $(p,\kappa)$ in $U\times\mathbb C^{14}$
   such that
   $$\{(p',\kappa')\in N:\ p'\in Z_\infty(\kappa')\}=\mathcal K\cap N:$$
   **for all constants near $\kappa$, every solution of the fifth-order system that comes near $p$ is constant**, and
   $p$ is an isolated point of $Z_\infty(\kappa)$. The hypotheses hold at $p^*$ (certified:
   $\rho_j(R_i)\ne0$ for $j=1,2$ and all $i\le3$) and at the helical datum of item 3. So the conclusion of Theorem F.2 holds at
   these resonant data although its linear mechanism fails there: as a set the invariant locus is $\mathcal K$ near
   $(p^*,\kappa^*)$, but as a scheme $V(D^kR_i)$ is not reduced there (the fibre over $\kappa^*$ is a point with a
   two-dimensional tangent space).
   The method is general (Section 3.7): it gives the same *second-order rigidity criterion* for any number of
   surviving modes.
6. *(One surviving mode: a dichotomy; general.)* Let $(p,\kappa)\in\mathcal K$ with $T_p=\mathbb Ce$,
   $\Lambda e=\lambda e$, $\lambda\ne0$, and no $k\lambda$ ($k\ge2$) an eigenvalue of $\Lambda$. Then either the
   invariant curve of $D$ through $p$ tangent to $e$ lies in $Z(\kappa)$ — it is then a nonconstant solution of the
   fifth-order system with the same constants, tending to $p$ — or there is a neighbourhood of $(p,\kappa)$ in
   $U\times\mathbb C^{14}$ in which every point of the invariant locus is a Killing datum. In particular nonconstant
   solutions near such a Killing datum cannot be produced by changing the constants. (Such data exist, also real
   ones, and at the examples computed the second alternative holds: Section 3.7, Remark (d), floating point.)

---

## 2. Relation to (T)

| statement | relation to (T) | status |
|---|---|---|
| Theorem A, item 2: (T) with the rows $R_0,R_1,R_2,R_3$ | **equivalent** to (T) | equivalence proved here (exact identities) |
| Theorem B, item 4, first half | **proves (T)** for $\kappa\notin\mathcal E_0$ ($\mathcal E_0$ inside a closed set of codimension $\ge2$), and does (T)'s job there for all solutions | proved here, independently of the long proof |
| Theorem B, item 4, second half: no invariant surface in a jumped fibre | **equivalent** to (T) | equivalence proved here; the statement itself rests on (T) |
| Theorem C: isolation / finiteness / rigidity | **equivalent** to (T) | equivalence proved here; the statement rests on (T) |
| Theorem D (iii), Corollary D′ | **follow from (T)** and **do (T)'s job** (for all pairs, all constants) | proved here from (T) and Part B |
| Theorem D (i), (ii), (iv) | (ii) does (T)'s job for $\kappa\notin\mathcal E_0$ | proved here without (T) |
| Theorem E | (T) is not an instance; it explains the form of the rows at every level, and Theorem A is its instance $n=5$ | proved here |
| Theorem F | neither implies nor follows from (T); a local, linear version of the hidden-symmetry conjecture | proved here (exact computation) |
| Theorem G | (T₁) $\Rightarrow$ (T₁′) $\Rightarrow$ (T) (proved in the statement of Theorem G; the first implication is trivial). Item 3: **(T₁) is false** at real axisymmetric data, so (T) cannot be proved by proving (T₁); (T₁′) is open. Items 4, 5: the conclusion of (T) near $p^*$ **without (T)**, in the stronger form "no nonconstant solution near $p^*$ for any constants near $\kappa^*$"; this neither implies (T) nor follows from it. Item 6 concerns closures of dimension one near the Killing family, which (T) leaves aside | proved here (exact algebra + interval-arithmetic certificate) |

Proofs of the equivalences.

*(T) $\iff$ (T) with four rows.* By Theorem A.2 the two statements quantify over the same set of subvarieties $S$.

*(T) $\iff$ "no invariant surface in a jumped fibre".* An irreducible $S\subset Z(\kappa)$ with $\dim S\ge2$ lies in
an irreducible component of $Z(\kappa)$ of dimension $\ge2$; such components exist only for $\kappa\in\mathcal E_0$
(definition of $\mathcal E_0$). So (T) at $\kappa\notin\mathcal E_0$ is empty, and (T) at $\kappa\in\mathcal E_0$ is
the displayed statement.

*(T) $\iff$ (C1)–(C4).* Theorem C applied to $X=U$ and the eight rows (proof in Section 3.3).

*Theorem D (iii) from (T), and (T)'s job.* The closure $S$ of $P(\Gamma_1)$ is irreducible and $D$-invariant
(Lemma 1(d)), $R_i\in I(S)$ by Part B, and $D|_S\neq0$ iff $P$ is not constant. So (T) gives $\dim S\le1$, which is
(T)'s job verbatim; the rest of (iii) is (C2).

---

## 3. Proofs

### 3.1 Theorem A

The four identities are identities of Laurent polynomials over $\mathbb Q$ in the seven chart variables and the
fourteen constants. They are verified by exact computation, all constants symbolic:

- `pyenv/bin/python work/syzygy_explicit.py` (python-flint, about 15 s): computes the coefficients from the rows
  (Cramer's rule for the $m$-linear system, exact division by $\det A$) and checks each identity term by term; prints
  `ALL FOUR IDENTITIES VERIFIED` and the coefficients displayed in Theorem A (also written to
  `work/syzygy_coeffs.txt`).
- `python3 work/syzygy_pointwise_laurent.py` (plain Python, only `rows/laurent.py`, 5 s): an independent check of
  the four displayed identities at random rational points of all 21 variables, with $DR_1,DR_2$ computed by
  `laurent.Data.D`; prints `ALL OK`.

*Item 1.* The identities give $R_4,\dots,R_7\in(R_0,R_1,R_2,R_3,DR_1,DR_2)$. Conversely, the second identity gives
$DR_1=4\big(R_5-\frac6{t^2}R_3-(c+\frac a4)R_1-tcR_2+\tau_2R_0\big)\in(R_0,\dots,R_7)$, and then the third gives
$DR_2\in(R_0,\dots,R_7)$. *Item 2.* If $S$ is $D$-invariant and $R_0,\dots,R_3\in I(S)$, then $DR_1,DR_2\in I(S)$,
so $R_4,\dots,R_7\in I(S)$ by the identities. $\square$

The mirror relations $R_0\circ j=R_0$, $R_1\circ j=-tR_2$, $R_3\circ j=t^4R_7$, $R_4\circ j=t^2R_6$, $R_5\circ
j=R_5$, $D(x\circ j)=(Dx)\circ j$ (where $f\circ j$ means: substitute and replace $\delta$ by $-\delta$) and the
weighted homogeneity of $D$ and of all rows (weights $t:2$; $c,d,a,u,v:-1$; $\eta:-2$; $\delta:-3$;
$h_F,h_{FF},h_{FFF},h_{FFFF}:-2$; $\omega_F,\ell_{FF},m_{FFF}:0$; $\omega_G,\ell_{FG},m_{FFG}:1$; $\ell_{GG},m_{FGG}:2$;
$m_{GGG}:3$; $D$ lowers the weight by 1) are checked exactly by `pyenv/bin/python work/symmetries.py`.

### 3.2 Theorem B

*Item 1.* $R_0=\Xi_4-h_{FFF}$ and the coefficient $-\frac1{24}$ of $h_{FFFF}$ in $R_3$ are facts about the files
(`rows/README.md`; `work/h4col.py` prints the coefficients of the level-5 constants: the coefficient of $h_{FFFF}$ in
$R_{3+j}$ is $-\frac1{24}\binom4jt^{-j}$, and the coefficients of $m_{FFF},m_{FFG},m_{FGG},m_{GGG}$ in $R_1$, $R_2$ are
$-\frac\delta t(1,\,2a+b,\,a(a+2b),\,a^2b)$ and $-\frac\delta{t^2}(1,\,a+2b,\,b(2a+b),\,ab^2)$, which are the stated
polarizations of $\mathsf M$). $R_1,R_2$ are affine in $m$ and free of $h_{FFF},h_{FFFF}$, and $D$ involves only
$\kappa_{\rm low}$, so $(R_1,R_2,DR_1,DR_2)^\top=Am+r$. `pyenv/bin/python work/fibre.py`, part (2), computes and
factors, symbolically:
$$\det A=-\delta^8t^{-2}\,Da\,Db,\qquad
\det A_{(123),(123)}=\delta^5t^{-2}\,Db,\qquad \det A_{(124),(123)}=-\delta^5t^{-3}\,Da,\qquad
\det A_{(12),(12)}=\delta^3t^{-2}.$$
(The reason: the $m$-parts of $R_1,R_2$ are $\mathsf M_{aab},\mathsf M_{abb}$, and
$D\mathsf M_{aab}=\frac{2\,Da}{b-a}(\mathsf M_{abb}-\mathsf M_{aab})+\frac{Db}{b-a}(\mathsf M_{aab}-\mathsf M_{aaa})$,
symmetrically for $\mathsf M_{abb}$; and $\mathsf M_{aaa},\mathsf M_{aab},\mathsf M_{abb},\mathsf M_{bbb}$ are a basis of
the linear forms in $m$ when $a\neq b$.) So for $P\in U^\circ$ the six equations $R_0=R_1=R_2=DR_1=DR_2=R_3=0$ have
exactly one solution in $(h_{FFF};m;h_{FFFF})$, namely $\Pi(P)$; with Theorem A.1 this is item 1.

*Item 2.* Let $\mathcal B=U\times\{\kappa_{\rm low}:\delta\ne0\}$ (smooth, irreducible, dimension 15) and
$\mathcal W=\{(x,m)\in\mathcal B\times\mathbb C^4: A(x)m+r(x)=0\}$. By Theorem A.1 and since $h_{FFF}$, $h_{FFFF}$ are
determined by $(x,m)$ through $R_0=0$, $R_3=0$, the projection $\mathcal Z\to\mathcal W$ is an isomorphism.

(a) Every irreducible component of $\mathcal W$ has dimension $\ge19-4=15$ (Krull).

(b) Over $\mathcal B_4=\{Da\,Db\ne0\}$, $\mathcal W$ is the graph of $m=-A^{-1}r$: irreducible of dimension 15, open in
$\mathcal W$.

(c) The rest of $\mathcal W$ has dimension $\le14$. Indeed $\mathcal B\setminus\mathcal B_4$ is the union of
$\mathcal B_3^a=\{Da=0\ne Db\}$, $\mathcal B_3^b=\{Db=0\neq Da\}$, $\mathcal B_2=\{Da=Db=0\}$. Each is irreducible:
$\{Da=0\}$ is the graph of $h_F=a^2+2\delta tc$, $\{Db=0\}$ the graph of $h_F=b^2-2\delta td$, and $\{Da=Db=0\}=\{Da=0=Dt\}$
the graph of $a=c+d-\frac12\delta t$, $h_F=a^2+2\delta tc$; their dimensions are $14,14,13$. On $\mathcal B_3^a$ the
matrix $A$ has rank exactly 3 (the minor $\delta^5t^{-2}Db\neq0$, $\det A=0$), so the fibres of $\mathcal W$ are empty
or affine lines, and they are nonempty only on the closed set $\{\operatorname{rank}[A|r]\le3\}$, which is a proper
subset of $\mathcal B_3^a$: at a rational point of $\mathcal B_3^a$ the rank of $[A|r]$ is 4 (`work/fibre.py`, part
(3), exact). So $\mathcal W|_{\mathcal B_3^a}$ has dimension $\le13+1$. The same for $\mathcal B_3^b$ (minor
$-\delta^5t^{-3}Da$; test point in part (3)). On $\mathcal B_2$, $\operatorname{rank}A\ge2$ everywhere. If
$\operatorname{rank}A=2$ on all of $\mathcal B_2$, the fibres are nonempty only on the closed set
$\{\operatorname{rank}[A|r]\le2\}$, proper by the test point of part (3) (rank $A=2$, rank $[A|r]=3$), so the dimension
is $\le12+2$; otherwise the rank is 3 on a dense open subset (dimension $\le13+1$) and 2 on a proper closed subset
(dimension $\le12+2$).

By (a) and (c) no component of $\mathcal W$ lies over $\mathcal B\setminus\mathcal B_4$, so every component meets the
irreducible open set of (b): $\mathcal W$, hence $\mathcal Z$, is irreducible of dimension 15.

*Rank and dominance.* At a rational point $x_0=(P_0,\kappa_0)\in\mathcal Z$ with $Da\,Db\neq0$ the Jacobian
$J_P=\partial(R_0,R_1,R_2,R_3,DR_1,DR_2)/\partial P$ has rank 6 (`work/fibre.py`, part (1), exact; two points per
run). Hence $\mathcal Z$ is smooth at $x_0$, the projection $\pi:\mathcal Z\to\mathbb C^{14}$ is a submersion at $x_0$
(for every $\delta\kappa$ there is $\delta P$ with $J_P\delta P=-J_\kappa\delta\kappa$), so $\pi$ is dominant; and the
fibre $Z(\kappa_0)$ has a one-dimensional Zariski tangent space at $P_0$. Since on $U^\circ$ the fibre of $\pi$ is the
fibre of $\Pi$ and $\Pi$ is obtained from the six equations by the implicit function theorem,
$\operatorname{rank}d\Pi(P_0)=\operatorname{rank}J_P=6$.

*Item 3.* Let $\mathcal Z^{(2)}=\{x\in\mathcal Z:\dim_x\pi^{-1}(\pi(x))\ge2\}$. It is closed (Chevalley's upper
semicontinuity of the fibre dimension) and does not contain $x_0$, so $\dim\mathcal Z^{(2)}\le14$. It is a union of
fibre components of dimension $\ge2$: if $x\in\mathcal Z^{(2)}$ and $C\ni x$ is a component of the fibre of dimension
$\ge2$, then $C\subset\mathcal Z^{(2)}$. Let $Y$ be an irreducible component of $\mathcal Z^{(2)}$ and $y\in Y$ a point
on no other component; the fibre component $C\ni y$ of dimension $\ge2$ is irreducible and contained in
$\mathcal Z^{(2)}$, hence in $Y$. So the fibres of $\pi|_Y$ have dimension $\ge2$ on a dense open subset of $Y$, and
$\dim\overline{\pi(Y)}\le\dim Y-2\le12$. Put $\mathcal E=\bigcup_Y\overline{\pi(Y)}$; then
$\mathcal E_0=\pi(\mathcal Z^{(2)})\subset\mathcal E$. Scaling maps $Z(\kappa)$ to $Z(\mu\cdot\kappa)$, so $\mathcal
E_0$ and $\mathcal E$ are stable. For $\kappa\notin\mathcal E_0$ every component of $Z(\kappa)$ has dimension $\le1$,
and $\ge1$ because $Z(\kappa)$ is cut out by six equations in the 7-dimensional $U$.

*Item 4.* The first half is clear. For the second: if $S\subset Z(\kappa)$ is irreducible of dimension $\ge2$ and $p$
is a smooth point of $S$, then $T_pS\subset\ker J_P(p)$, so $\operatorname{rank}J_P(p)\le5$; the equivalence with (T)
was proved in Section 2. $\square$

*The general form.* The proof of item 3 used only that $\mathcal Z$ is closed and irreducible of dimension $N+1$
($N=14$) and that the fibre through $x_0$ has a one-dimensional tangent space at $x_0$; and the Zariski closure of a
connected analytic curve in $Z(\kappa)$ is irreducible (Lemma 1(d) below, with the same proof), so it lies in one
component of $Z(\kappa)$. This is the general form stated after Theorem B.

### 3.3 Theorem C

**Lemma 1.** Let $J\subset\mathcal O(X)$ be an ideal with $DJ\subset J$. (a) $D\sqrt J\subset\sqrt J$. (b) Every
minimal prime of $J$ is $D$-stable. (c) If $\mathfrak p$ is a $D$-stable prime and $P$ is a holomorphic or
real-analytic solution of $P'=D(P)$ on a connected domain with $P(s_0)\in V(\mathfrak p)$, then $P$ takes values in
$V(\mathfrak p)$. (d) The Zariski closure of the image of a solution on a connected domain is irreducible and
$D$-invariant.

*Proof.* (a) Let $f^n\in J$. By induction on $k$, $f^{n-k}(Df)^{2k}\in J$: applying $D$ and multiplying by $Df$ gives
$(n-k)f^{n-k-1}(Df)^{2k+2}+2k\,f^{n-k}(Df)^{2k}D^2f\in J$, and the second term is in $J$. For $k=n$: $(Df)^{2n}\in J$.
(b) By (a) we may assume $J$ radical, $J=\mathfrak p_1\cap\dots\cap\mathfrak p_r$. Take
$g\in(\mathfrak p_2\cap\dots\cap\mathfrak p_r)\setminus\mathfrak p_1$. For $f\in\mathfrak p_1$: $fg\in J$, so
$g\,Df+f\,Dg\in J\subset\mathfrak p_1$, so $g\,Df\in\mathfrak p_1$, so $Df\in\mathfrak p_1$. (c) For $f\in\mathfrak
p$, $(f\circ P)^{(k)}(s_0)=(D^kf)(P(s_0))=0$ for all $k$, so $f\circ P\equiv0$. (d) $\{f: f\circ P\equiv0\}$ is a
prime ideal (analytic functions on a connected domain form a domain), $D$-stable because $(Df)\circ P=(f\circ P)'$.
$\square$

**Lemma 2 (flow box).** Let $S\subset X$ be closed with $D\,I(S)\subset I(S)$ and $p\in S$, $D(p)\ne0$. In
holomorphic coordinates $(x_1,y)$ near $p$ with $D=\partial_{x_1}$, $S=\{(x_1,y):y\in T\}$ for an analytic subset
$T$ of the slice $\{x_1=0\}$. In particular $\dim_pS=1+\dim_pT$; and if $\dim_pS=1$ then, near $p$, $S$ is the orbit
of $p$ (and is smooth at $p$).

*Proof.* By Lemma 1(c) (applied to the minimal primes of $I(S)$) the local flow preserves $S$. $\square$

*Proof of Theorem C.* The ideal $J=(D^kR_i)$ is $D$-stable; a $D$-invariant $S\subset Z$ has $J\subset I(S)$, so
$S\subset Z_\infty$; the irreducible components of $Z_\infty$ are $D$-invariant (Lemma 1(b)); a solution with values in
$Z$ has values in $Z_\infty$ (as $(D^kR_i)\circ P=(R_i\circ P)^{(k)}$); $D|_S=0$ iff $S\subset\operatorname{Stat}$.

(T)$\Rightarrow$(C1),(C2): by (T) the components of $Z_\infty$ of dimension $\ge2$ lie in $\operatorname{Stat}$;
components of dimension 0 are invariant points, hence stationary. So $Z_\infty\setminus\operatorname{Stat}$ is the
union of the $C_i\setminus\operatorname{Stat}$, $C_i$ the one-dimensional components not inside
$\operatorname{Stat}$. By Lemma 2 each $C_i$ is smooth at its nonstationary points and coincides there with the local
orbit, so distinct $C_i$ do not meet outside $\operatorname{Stat}$, and $C_i\setminus\operatorname{Stat}$ (a connected
Riemann surface with a nowhere vanishing vector field) is one complex orbit. A nonconstant solution has its
nonstationary points in $Z_\infty\setminus\operatorname{Stat}$, hence, being connected, lies in one $C_i$.
(C2)$\Rightarrow$(C1): if $p\in Z_\infty\setminus\operatorname{Stat}$, the local solution through $p$ has values in
$Z_\infty\subset Z$ (Lemma 1(c)) and is nonconstant, so $p\in\bigcup C_i$. (C1)$\Rightarrow$(T): $S\subset Z_\infty$
and $S\not\subset\operatorname{Stat}$ give $\dim S=\dim(S\setminus\operatorname{Stat})\le1$. (C1)$\iff$(C3): Lemma 2
applied to $Z_\infty$. (C3)$\Rightarrow$(C4): at $p=P_0(s_0)$ nonstationary, $P_\tau(s_0)\in Z_\infty$ lies on the
local orbit of $p$ for small $\tau$, so $P_\tau(s_0)=P_0(s_0+\sigma(\tau))$ with $\sigma=x_1(P_\tau(s_0))$ holomorphic,
and uniqueness of solutions gives the claim. (C4)$\Rightarrow$(T): if $S$ contradicts (T), take a nonstationary
smooth point $p\in S$, a nonconstant holomorphic curve $q(\tau)$ in the slice $T$ of Lemma 2 ($\dim_pT\ge1$) with
$q(0)=p$, and $P_\tau(s)=$ the solution through $q(\tau)$; it has values in $S\subset Z$ and is not of the form
$P_0(s+\sigma(\tau))$.

*Isolated $\Rightarrow$ algebraic.* Let $S$ be the closure of the image of $P$ (irreducible, $D$-invariant,
$S\subset Z_\infty$ by Lemma 1). If $Z_\infty$ is the orbit near $p=P(s_0)$ then $\dim_pS\le1$, so $\dim S=1$. If the
$d(D^kR_i)(p)$ span a space of dimension $\ge\dim X-1$, the Zariski tangent space of $Z_\infty$ at $p$ has dimension
$\le1$, so $\dim_pZ_\infty\le1$ and Lemma 2 applies. $\square$

### 3.4 Theorem E

*Item 1.* Where $W\neq0$, $(F,G,\chi)$ are local coordinates, with coordinate fields
$e_F=W^{-1}(\nabla G\times\mathbf B)$, $e_G=W^{-1}(\mathbf B\times\nabla F)$, $e_\chi=W^{-1}(\nabla F\times\nabla G)$
(the frame dual to $\nabla F,\nabla G,\nabla\chi=\mathbf B$), and $dF\wedge dG\wedge d\chi=W\,dV$. Since
$\mathbf B(F)=G$, $\mathbf B(G)=H$, $\mathbf B(\chi)=F$, we have $\mathbf B=G\,e_F+H\,e_G+F\,e_\chi$, and
$\operatorname{div}\mathbf B=0$ reads
$$G\,\partial_F(1/W)+\partial_G(H/W)+F\,\partial_\chi(1/W)=0 .\tag{$\star$}$$
The relation between $h$ and $w$ is $G\,\partial_F(1/w)+\partial_G(h/w)=0$. Subtracting, with
$1/W=1/w+\varepsilon_W$ and $H/W=h/w+h\,\varepsilon_W+\varepsilon_H/W$:
$$\partial_G(\varepsilon_H/W)=-(G\partial_F+h\partial_G+F\partial_\chi)\varepsilon_W-h_G\,\varepsilon_W ,$$
and $G\partial_F+h\partial_G+F\partial_\chi=\mathbf B-\varepsilon_H\partial_G$. This is (DI). (For formal expansions
along $\Gamma$ the same computation holds in formal power series in $\zeta,\bar\zeta$, since $W=w_0\neq0$ on $\Gamma$.)

*Item 2.* In the coordinates $(s,y)$, $\mathbf x=\gamma(s)+y_1e_1+y_2e_2$, the Euclidean metric is
$(1-\kappa\cdot y)^2ds^2+|dy|^2$, so $\mathbf B=(1-\kappa\cdot y)^{-2}\partial_s\chi\;\partial_s+\nabla_y\chi\cdot\nabla_y$.
Say that $f$ *has order $\ge k$* if $f_m=0$ for $m<k$. Since $\chi=s+\chi_2+\dots$, $\mathbf B$ preserves the order and
$(\mathbf Bf)_k=\partial_sf_k+\nabla_y\chi_2\cdot\nabla_yf_k=\mathcal B_1f_k$ for $f$ of order $\ge k$
($\chi_2=\mathrm{Re}(Q\bar\zeta^2)$). Write $\partial_G=\alpha\,\partial_s+\beta\cdot\nabla_y$. From $\partial_G\chi=0$,
$\partial_GF=0$, $\partial_GG=1$ and $F=1+F_1+\dots$, $G=G_1+\dots$ (level 2), $\alpha$ has order $\ge1$ and
$\beta=\beta_0+O(1)$, where the constant vector $\beta_0(s)$ is determined by $\beta_0\cdot\nabla_yF_1=0$,
$\beta_0\cdot\nabla_yG_1=1$ ($F_1,G_1$ are independent linear forms because $K\bar g-\bar Kg=\delta\ne0$). So
$\partial_G$ lowers the order by at most one and $(\partial_Gf)_{k-1}=\beta_0\cdot\nabla_yf_k=\partial_{G_1}f_k$ for $f$
of order $\ge k$.

Assume levels $<n$: $\varepsilon_H$ has order $\ge n-1$ and $\varepsilon_W$ has order $\ge n-2$. Take the part of
degree $n-2$ of (DI). Left side: $\frac1{w_0}\partial_{G_1}(\varepsilon_H)_{n-1}$. Right side:
$-\mathcal B_1(\varepsilon_W)_{n-2}$; the term $\varepsilon_H\partial_G\varepsilon_W$ has order $\ge(n-1)+(n-3)\ge
n-1$ and $h_G(F,G)\varepsilon_W$ has order $\ge1+(n-2)$, because $h_G(1,0)=0$. This is the first formula. A homogeneous
polynomial of degree $n-1$ in $(F_1,G_1)$ with prescribed $\partial_{G_1}$ is determined up to a multiple of
$F_1^{n-1}$; this gives the second formula, with $\mathcal L_n[\,\cdot\,]=w_0^{-1}\int_0^{G_1}\mathcal B_1[\,\cdot\,]dG_1$.
The coefficient of $F_1^{n-1}$ in $h(F,G)_{n-1}$ contains $h_{F^{n-1}}/(n-1)!$, and all other new Taylor coefficients
of $h$ of order $n-1$ are determined by those of $\log w$ of order $n-2$ through the relation between $h$ and $w$; so
$\lambda_n=0$ is the equation for $h_{F^{n-1}}$. If $(\varepsilon_H)_{n-2}=\lambda_{n-1}F_1^{n-2}\ne0$ while everything
else of levels $<n$ holds, the left side acquires the terms in which the order-preserving parts of $\partial_G$ and
of $1/W$ act on $\lambda_{n-1}F_1^{n-2}$ (the part $\alpha\partial_s$ of $\partial_G$ raises the degree, so no
derivative of $\lambda_{n-1}$ occurs), and the right side is unchanged.

*Item 3.* If $\varepsilon_W\equiv0$, (DI) gives $\partial_G(\varepsilon_H/w)=0$, so $\varepsilon_H=w(F,G)\,k(F,\chi)$.
$\square$

*Checks of Theorem E against the data.* (i) $n=5$ in the chart: Theorem A — the differences
$R_{3+j}-\binom4jt^{-j}R_3$ are combinations of $R_1,R_2,DR_1,DR_2$ and $R_0$, with no $DR_0$, as predicted (in the
chart levels $\le3$ and the $W$-conditions of level 4 hold identically and $\lambda_4\propto R_0$). (ii) $n=4$ on the
raw source rows: `pyenv/bin/python work/level4_source_check.py` verifies exactly, at random rational points with
$\mathcal C_3=0$, `w11` $=0$ and `(w11)'` $=0$ (solved for $Q_2,Q_3,Q_4$), that $K\,e_{12}-3\bar K\,e_{03}=0$, i.e.
that $(H-h)_3\propto F_1^3$ in its two coefficients given in `source_rows/`.

### 3.5 Theorem F

*$\mathcal K$.* $D(p)=0$ means: $a=c+d-\frac12\delta t$ ($Dt=0$); $u=-\sigma$, $v=\sigma$ ($Dc=Dd=0$);
$h_F=a^2+2\delta tc$ ($Da=0$); $\eta=0$ ($Du-Dv=2\eta-u^2+v^2$); $A=\sigma^2$, which determines $h_{FF}$ because $A$
contains $h_{FF}$ only in the term $\frac1{16}h_{FF}/(cdt)$; and $E=0$, which determines $\ell_{FF}$ because $E$
contains $\ell_{FF}$ only in the term $\frac1{16}\delta\,\ell_{FF}/(cdt)$. So $\operatorname{Stat}$, as a subset of
$\mathcal B$, is the graph of a regular map over $\{(t,c,d,\delta,\omega_F,\omega_G,\ell_{FG},\ell_{GG})\}$:
irreducible of dimension 8, and contained in $\mathcal B_2$. Over it, $DR_1=\nabla R_1\cdot D=0$ identically in $m$, so
the system $Am+r=0$ reduces to $R_1=R_2=0$, of rank 2: $\mathcal K$ is an affine-plane bundle over $\operatorname{Stat}$,
irreducible of dimension 10.

*Linearization.* If $D(p)=0$ then $d(Df)(p)=df(p)\circ\Lambda$ for every $f$, so $d(D^kf)(p)=df(p)\Lambda^k$. Hence
the Zariski tangent space of $V(D^kR_i)$ at $p$ is $\{v:\ dR_i(p)\Lambda^kv=0\ \forall i,k\}$, and that of
$V(D^k\Xi_4:k\ge1)$ is $\{v: d\Xi_4\Lambda^k(\Lambda v)=0\ \forall k\ge0\}$. If $\Lambda$ is invertible and
$\operatorname{rank}[d\Xi_4\Lambda^k]_{k\le6}=7$ both are $0$, and a point with zero tangent space is isolated. In the
total space the same holds with $\widetilde\Lambda=\begin{pmatrix}\partial_PD&\partial_\kappa D\\0&0\end{pmatrix}$ on
$\mathbb C^{21}$; if the tangent space $\{w: dR_i\widetilde\Lambda^kw=0\}$ has dimension 10, then, since it contains
$T\mathcal K$ and $\dim\mathcal K=10$, the scheme is smooth of dimension 10 at the point and equals $\mathcal K$ near
it.

*Computation.* `pyenv/bin/python work/killing.py [seed]` constructs a rational point of $\mathcal K$ exactly (random
$t,c,d,\delta,\omega_F,\omega_G,\ell_{FG},\ell_{GG},m_{FGG},m_{GGG}$; the rest solved), checks $D(p)=0$ and
$R_0(p)=\dots=R_7(p)=0$, and computes over $\mathbb Q$: $\det\Lambda\ne0$; the characteristic polynomial of $\Lambda$
(irreducible over $\mathbb Q$ for seed 1); $\operatorname{rank}[d\Xi_4\Lambda^k]_{k<7}=7$ (also $7$ for each single
row $R_i$); the rank $11$ of $[dR_i\widetilde\Lambda^k]_{k<21}$, i.e. tangent dimension $21-11=10$; and
$\dim(\ker dD\cap\ker dR)=10$. (Seeds 1 and 5 were run.) All these conditions are Zariski-open on the irreducible
$\mathcal K$, so they hold on a dense open subset; real Killing data ($t>0$, $d=\bar c$, $\delta\in i\mathbb R$, the
rest real) are Zariski-dense in $\mathcal K$, so the open set contains a dense open set of them. $\square$

In the language of modes: near a Killing solution the linearized solutions are $\sum_jc_je^{\lambda_js}e_j$ over the
eigenpairs of $\Lambda$; Theorem F.1 says that no eigenvector is annihilated by $d\Xi_4$.

### 3.6 Theorem D and Corollary D′

(i) $P(\Gamma_1)\subset Z(\kappa)$ is the fact of Part B, and $Z(\kappa)=V(R_0,R_1,R_2,R_3,DR_1,DR_2)$ is Theorem
A.1. Along $P$, $Da=a'$ and $Db=b'=\overline{a'}$ with $a=g/K$; where $a'\ne0$ the point $P(s)$ is in $U^\circ$ and
Theorem B.1 applies. If $P$ is not constant, $a'$ has only isolated zeros: otherwise $a'\equiv0$ (analyticity), so
$Da=Db=0$ along $P$, hence $\delta\,Dt=Db-Da=0$ and $t$ is constant; then $Da=h_F-a^2-2\delta tc=0$ makes $c$
constant, and $d=\bar c$; $Dc=Dd=0$ give $u=-\sigma$, $v=\sigma$, constant; and $Du=Dv=0$ give
$2\eta=u^2-v^2=0$. So $P$ would be constant. In particular the closure of a nonconstant real solution is never
contained in the polar locus $\{Da\cdot Db=0\}$, where the description by $\Pi$ fails. (ii) The closure $S$ of $P(\Gamma_1)$ is irreducible and lies in $Z(\kappa)$, of dimension $\le1$
if $\kappa\notin\mathcal E_0$; if $S$ is a point, $P$ is constant and $\mathbf u$ is Killing near $\Gamma_1$ by Part B.
(iii) was proved in Section 2. (iv) By Theorem F.2 a neighbourhood of a generic Killing datum in $U\times\mathbb
C^{14}$ meets $V(D^kR_i)$ only in $\mathcal K$; $(P(s_0),\kappa)$ belongs to $V(D^kR_i)$, so $D(P(s_0))=0$ and $P$ is
constant.

*Corollary D′.* By `work/symmetries.py`, $D$ commutes with $j$; so for real constants ($\delta\in i\mathbb R$) the
antiholomorphic involution $\iota(P)=\overline{j_\delta(P)}$ of $U$ preserves $D$, $Z_\infty$ and $\operatorname{Stat}$,
and the curves of real pairs lie in $\operatorname{Fix}(\iota)$. By (C2), $Z_\infty\setminus\operatorname{Stat}$ is a
smooth complex curve; its real part $\operatorname{Fix}(\iota)\cap(Z_\infty\setminus\operatorname{Stat})$ is a smooth
real curve with finitely many connected components (a real algebraic set), $D$ is tangent to it and nowhere zero, so
each component is one real orbit: these are the $P^{(j)}$. If two pairs have the same profile and
$P_1(x_1)=P_2(x_2)$, then $P_1(s_1+s)=P_2(s_2+s)$ near $0$; $(t,a,c)$ determine $K$ up to a constant phase
($K'/K=a-2c$, $|K|^2=1/t$), then $Q=cK/\bar K$, $g=aK$, and by Part B the multipoles $c_n$, $n\ge3$, are determined by
$K,g,Q$, their derivatives and the Taylor coefficients of $(h,w)$, and $\chi$ by $K$ and the $c_n$. So after a
rotation of the frame, i.e. a Euclidean motion, the two harmonic functions $\chi$ have the same Taylor expansion along
the axis near the two points, hence coincide ($\mathbf B$ is real-analytic, being harmonic), and
$\mathbf u=\nabla F\times\nabla G/W$ is determined by $\mathbf B$. $\square$

### 3.7 Theorem G

*Item 1.* If $D(p)=0$ then $d(Df)(p)=df(p)\Lambda$, so $d(D^kR_i)(p)=dR_i(p)\Lambda^k$, and the Zariski tangent space
of $V(D^kR_i:i\le7,k\ge0)$ at $p$ is the largest $\Lambda$-invariant subspace of $\bigcap_{i\le7}\ker dR_i(p)$.
Differentiating the four identities of Theorem A at $p$, where all $R_i$ and $DR_i$ vanish, gives
$dR_{3+j}=\binom4jt^{-j}dR_3+x_{j1}dR_1+x_{j2}dR_2+x_{j3}\,dR_1\Lambda+x_{j4}\,dR_2\Lambda-\tau_j\,dR_0$, so the rows
$R_4,\dots,R_7$ can be omitted: the tangent space is $T_p$. The solutions of $\delta P'=\Lambda\delta P$ are
$e^{s\Lambda}v$, and $dR_i(p)e^{s\Lambda}v\equiv0$ for all $i$ iff $dR_i(p)\Lambda^kv=0$ for all $i,k$, i.e. $v\in T_p$.
If $S\ni p$ is irreducible, $D$-invariant, $S\subset Z(\kappa)$, then $D^kR_i\in I(S)$, so $T_pS\subset T_p$, and
$\dim S\le\dim T_pS$; if $\dim T_p=2\le\dim S$ then $\dim T_pS=\dim S=2$, so $S$ is smooth at $p$ with $T_pS=T_p$.

*Item 2.* Let $s_\mu$ be the scaling ($x\mapsto\mu^{w_x}x$ on coordinates and constants, weights as in Section 3.1)
and $j$ the mirror map; `work/symmetries.py` verifies exactly that $D$ lowers weights by one, that the rows are
homogeneous of weights $-2,-5,-7,-2,-4,-6,-8,-10$, that $j$ commutes with $D$, and $R_0\circ j=R_0$,
$R_1\circ j=-tR_2$, $R_3\circ j=t^4R_7$, $R_4\circ j=t^2R_6$, $R_5\circ j=R_5$. Now $\theta=j\circ s_{-1}$: on the
chart it is the linear map of the statement, on the constants it changes the sign of those of odd weight except
$\delta$ (which is changed twice), i.e. of $\omega_G,\ell_{FG},m_{FFG},m_{GGG}$. So for symmetric constants $\theta$
fixes the constants, $\theta_*D=-D$ (because $(s_\mu)_*D_\kappa=\mu D_{s_\mu\kappa}$ and $j_*D_\kappa=D_{j\kappa}$), and
$R_0\circ\theta=R_0$, $R_1\circ\theta=tR_2$, $R_3\circ\theta=t^4R_7$, $R_4\circ\theta=t^2R_6$, $R_5\circ\theta=R_5$
(the signs are $(-1)^{\text{weight}}$ of the right-hand rows); as $\theta^2=1$, $\theta$ preserves $Z(\kappa)$. Since
$\theta$ is linear, $D\circ\theta=-\Theta D$ gives $\Lambda\Theta=-\Theta\Lambda$ at a fixed stationary point. $\Theta$
is $+1$ on $V_+=T\operatorname{Fix}(\theta)$ (dimension 3) and $-1$ on $V_-$ (dimension 4), and $\Lambda$ exchanges
$V_+$ and $V_-$; so $\Lambda:V_-\to V_+$ has a kernel, and the nonzero eigenvalues are the $\pm\sqrt{\mu_k}$, $\mu_k$
the eigenvalues of $\Lambda^2|_{V_+}$. Finally $dR_i(p)\Theta$ is a multiple of $dR_{i'}(p)$ ($i\mapsto i'$ the
permutation above), so $T_p$ is $\Theta$-stable.

*Item 3.* A point of $\operatorname{Fix}(\theta)$ with symmetric constants is real in the sense of Part B ($t>0$,
$d=\bar c$, $v=\bar u$, $\bar\eta=-\eta$, $\bar a=a+\delta t$, $\delta\in i\mathbb R$, real constants) iff $t>0$,
$c,u,\delta\in i\mathbb R$ and the constants are real. The scaling $s_\mu$ with $\mu=i$ maps the points of
$\operatorname{Fix}(\theta)$ with $t<0$ and *all coordinates and constants real* bijectively onto these real data
($t\mapsto-t$; $c,a,u\mapsto-ic,-ia,-iu$; $\delta\mapsto i\delta$; the constants of weight $\pm2$ change sign), and
multiplies the eigenvalues of $\Lambda$ by $1/i$. So take $t=-1$ and real numbers. The symmetric stationary points with zero torsion ($\sigma=\delta t+4c=0$) are
$p(c)=(-1,c,-c,2c,0,0,0)$ with $\delta=4c$; $D(p)=0$ and $R_0=R_1=R_3=0$ determine
$h_F,h_{FF},\ell_{FF},h_{FFF},m_{FFF},h_{FFFF}$ (each equation is affine in its unknown with a monomial coefficient),
leaving the parameters $(c,\omega_F,\ell_{GG},m_{FGG})$. Let $b_1=(1,0,0,-\delta/2,0,0,0)$, $b_2=(0,1,-1,0,0,0,0)$,
$b_3=(0,0,0,0,1,-1,0)$ (a basis of $V_+$), $e_+=b_1+xb_2+yb_3$, $w=\Lambda e_+$, and consider the seven equations
$$(\Lambda^2e_+-\mu e_+)_{t,c,u}=0,\qquad dR_0\,e_+=0,\quad dR_1\,e_+=0,\quad dR_3\,e_+=0,\quad dR_1\,w=0\tag{E}$$
in the seven unknowns $z=(c,\omega_F,\ell_{GG},m_{FGG},\mu,x,y)$. After multiplication by powers of $c$ they are
polynomials over $\mathbb Q$ of degrees $2,3,5,6,7,9,9$ with at most 47 terms.

*Claim: a solution of (E) with $c\ne0$, $\mu\ne0$ has $T_p\supset\operatorname{span}(e_+,w)=\operatorname{span}(e_1,e_2)$,
$e_{1,2}=e_+\pm w/\sqrt\mu$, $\Lambda e_{1,2}=\pm\sqrt\mu\,e_{1,2}$.* Indeed $\Lambda^2e_+\in V_+$ and a vector of $V_+$
is determined by its components $t,c,u$, so $\Lambda^2e_+=\mu e_+$. By parity (item 2), at $p$: $dR_0$ vanishes on
$V_-$; $dR_1-t\,dR_2$ vanishes on $V_+$ and $dR_1+t\,dR_2$ on $V_-$; $dR_3+t^4dR_7$ vanishes on $V_-$. Hence
$dR_0w=0$, $dR_2e_+=t^{-1}dR_1e_+=0$, $dR_2w=-t^{-1}dR_1w=0$, and, by the formula for $dR_7$ of item 1,
$dR_3w=-t^4dR_7w=-dR_3w-t^4\big(x_{41}dR_1w+x_{42}dR_2w+\mu\,x_{43}dR_1e_++\mu\,x_{44}dR_2e_+-\tau_4dR_0w\big)=-dR_3w$,
so $dR_3w=0$. Thus $dR_i$, $i\le3$, vanish on the $\Lambda$-invariant plane $\operatorname{span}(e_+,w)$.

*The certificate.* `pyenv/bin/python work/resonant_exact.py axi` (8 s):

- builds (E) exactly (python-flint, symbolic in all seven unknowns); checks that $D(p)\equiv0$ and
  $R_0(p)\equiv\dots\equiv R_7(p)\equiv0$ identically in $(c,\omega_F,\ell_{GG},m_{FGG})$, and checks the parity
  identities used in the claim as exact identities ($\Lambda V_\pm\subset V_\mp$, $dR_0V_-=0$,
  $(dR_1-t\,dR_2)V_+=0$, $(dR_1+t\,dR_2)V_-=0$, $(dR_3+t^4dR_7)V_-=0$, $(dR_3-t^4dR_7)V_+=0$);
- refines a floating-point solution by Newton's method to 60 digits, $z_0$, and runs the Krawczyk test in interval
  arithmetic (`mpmath.iv`, 60 digits, exact rational coefficients, exact Jacobian polynomials) on the box
  $X=z_0+[-10^{-30},10^{-30}]^7$: with $Y\approx F'(z_0)^{-1}$,
  $K(X)=z_0-YF(z_0)+(I-YF'(X))(X-z_0)\subset\operatorname{int}X$ (the output shows $|K(X)-z_0|<10^{-43}$
  componentwise). By the theorem of Krawczyk and Moore, (E) has exactly one solution $z^*$ in $X$, and it is real:
  $$c=-0.18182166692841752700660534121920\ldots,\quad \mu=0.26276050250614302039222948277604\ldots,$$
  $\omega_F=4.290364395126\ldots$, $\ell_{GG}=3.885960254000\ldots$, $m_{FGG}=-19.387693718774\ldots$,
  $x=-0.056653430018\ldots$, $y=1.088575433438\ldots$; in particular $c\ne0$, $\delta=4c\neq0$, $\mu>0$;
- evaluates in interval arithmetic over $X$ a $5\times5$ minor of the $28\times7$ matrix with rows
  $dR_i\Lambda^k$ ($i\le3$, $k\le6$): the interval is $[-790.445\ldots,-790.445\ldots]\not\ni0$. So this matrix has
  rank $\ge5$ at $z^*$ and $\dim T_{p^*}\le2$; with the claim, $\dim T_{p^*}=2$.

An independent check with other code (`pyenv/bin/python work/resonant_check_laurent.py axi`, plain Python on
`rows/laurent.py` only, exact fractions): at the 40-digit values of $z^*$ rounded to rationals, $D(p)=0$ and
$R_0(p)=\dots=R_7(p)=0$ hold exactly, and $\Lambda^2e_+-\mu e_+$, $dR_ie_+$, $dR_i\Lambda e_+$ for all eight rows are
$<10^{-39}$ (relative), i.e. of the size of the rounding.

The scaling with $\mu=i$ turns the datum into the real form stated in the theorem, with exponents
$\pm\sqrt\mu/i=\mp i\,0.512601699672\ldots$. The helical example is the same computation with $\delta=1$ fixed and
$c$ free (`pyenv/bin/python work/resonant_exact.py`: Krawczyk test passed, $c=0.190278238934\ldots$,
$\mu=0.588363773866\ldots$, torsion $\ne0$); there the Jacobian of (E) with respect to $z$ is invertible on the box
(a consequence of the Krawczyk test), so by the implicit function theorem the solutions form a smooth curve as
$\delta$ varies ($t=-1$ fixed by scaling). The starting values come from a floating-point search
(`work/resonant_search.py`, `work/resonant_search_axi.py`).

*Further points of the curve* (`work/resonant_family.py`, outputs `work/out/resonant_family_down.txt`,
`resonant_family_up.txt`): the same certificate (Krawczyk test, $5\times5$ minor, $\Omega$, and the $\rho_j(R_i)$ of
item 5) passes at $t=-1$, $\delta=(19/20)^k$, $k=0,\dots,10$ ($\delta$ from $1$ down to $0.5987$) and
$\delta=(21/20)^k$, $k\le4$ (up to $1.2155$), each started from the previous solution: at all fifteen points
$\dim T_p=2$, $\Omega\ne0$ and all eight $\rho_j(R_i)\neq0$. Along these points $\sigma=\delta t+4c$ changes sign
between $k=6$ and $k=7$ of the first list ($\delta=0.7351$ and $0.6983$), where the values of
$(c,\omega_F,\ell_{GG},m_{FGG},\mu)$ interpolate those of the axisymmetric datum transformed by the scaling with
$\mu=-1$ ($c\mapsto-c$, $\delta\mapsto-\delta$): the axisymmetric datum is the zero-torsion point of this one curve
(numerically; I certified the points, not the arcs between them). Two caveats, both numerical observations:
between $k=4$ and $k=5$ of the first list $\det(\Lambda-2\lambda_1)$ changes sign ($2\lambda_1$ crosses the eigenvalue
$\lambda_2\approx1.14$), so the curve contains a point with a $1{:}2$ resonance where item 5 does not apply as stated
(the variant of the argument there: let $\Lambda f=2\lambda_1f$; $f\notin T_p$, so $dR_if\ne0$ for some $i$. If
$D''[e_1,e_1]\notin\operatorname{Im}(\Lambda-2\lambda_1)$, the part of frequency $2\lambda_1$ of $P_{2j_0}$ contains a term
$\beta\,s\,e^{2\lambda_1s}f$ with $\beta\ne0$ when $z_1\neq0$, which the rows do not allow, so $z_1=0$ again; if it is in
the image, the four equations $\rho_1(R_i)=0$ are replaced by four affine equations in one unknown, the coefficient
of $f$; I did not locate this point nor evaluate these numbers); and the continuation stopped at $\delta=(21/20)^5$ (Newton's method
lost the branch with this step size; I did not examine why).

*Item 4.* Let $S$ be a $D$-invariant surface, smooth at $p$ with $T_pS=T_p$. Write $S$ near $p$ as the image of
$P(x,y)=p+xe_1+ye_2+\sum_{i+j=2}q_{ij}x^iy^j+O(3)$ (formal series suffice), and $D|_S=X\partial_x+Y\partial_y$ in these
coordinates; comparing the linear terms of $D(P(x,y))=X\,P_x+Y\,P_y$ gives $X=\lambda_1x+O(2)$, $Y=\lambda_2y+O(2)$,
and the terms of degree two give, for the coefficient of $x^iy^j$ ($i+j=2$),
$$\big(\Lambda-(i\lambda_1+j\lambda_2)\big)q_{ij}=-\tfrac1{i!\,j!}D''(p)[e_1^{\,i},e_2^{\,j}]+X_{ij}e_1+Y_{ij}e_2 ,$$
which is the stated condition. At $p^*$: $\lambda_1+\lambda_2=0$, and $T_p\subset\operatorname{Im}\Lambda$ because
$e_i=\Lambda e_i/\lambda_i$; so the condition for $x^1y^1$ is $B:=D''(p^*)[e_1,e_2]\in\operatorname{Im}\Lambda$. Here
$B=D''[e_+,e_+]-\mu^{-1}D''[w,w]$, and $B\in V_-$ (differentiate $D\circ\theta=-\Theta D$ twice:
$D''(p)[\Theta v,\Theta v']=-\Theta D''(p)[v,v']$). Since $\Lambda V_-\subset V_+$,
$\operatorname{Im}\Lambda\cap V_-=\Lambda V_+$. So $B\in\operatorname{Im}\Lambda$ iff
$\Omega:=\det(\Lambda b_1,\Lambda b_2,\Lambda b_3,B)=0$, the determinant taken in the coordinates $(c,a,u,\eta)$ of
$V_-$. The script evaluates $\Omega$ in interval arithmetic over the box $X$:
$\Omega\in[-0.0471921745408982\ldots]\not\ni0$ (helical example: $\Omega=0.194757758\ldots$). By item 1 an
irreducible $D$-invariant $S\subset Z(\kappa^*)$ with $\dim S\ge2$ through $p^*$ would be such a surface.

*Item 5.* Write $x=(P,\kappa)$, $x_0=(p,\kappa)$, and let $\mathcal Z_\infty=V(D^kR_i)\subset U\times\mathbb C^{14}$
(a closed analytic set, invariant under the flow $\varphi_s$ of $D$ at fixed constants; $R_i\circ\varphi_s=0$ on it).
$\mathcal Z_\infty\cap\operatorname{Stat}=\mathcal K$. Suppose the germ of $\mathcal Z_\infty$ at $x_0$ is not
contained in $\operatorname{Stat}$. By the curve selection lemma there is an analytic arc
$x(\varepsilon)=(P^0(\varepsilon),\kappa(\varepsilon))$ in $\mathcal Z_\infty$ with $x(0)=x_0$ and
$D(P^0(\varepsilon))\ne0$ for $\varepsilon\ne0$. Since $p$ is stationary, the solutions
$P_\varepsilon(s)=\varphi_s(P^0(\varepsilon))$ (constants $\kappa(\varepsilon)$) exist on any given disc $|s|<r$ for
small $\varepsilon$; expand $P_\varepsilon(s)=p+\sum_{j\ge1}\varepsilon^jP_j(s)$,
$\kappa(\varepsilon)=\kappa+\sum_{j\ge1}\varepsilon^j\kappa_j$. The coefficients satisfy
$$P_j'=\Lambda P_j+g_j(s),\qquad dR_i(p)P_j+r_{ij}(s)=0\quad(i\le3),\tag{$*_j$}$$
where $g_j$ and $r_{ij}$ are the coefficients of $\varepsilon^j$ in $D$ and $R_i$ with the terms linear in $P_j$
removed: sums of multilinear expressions (derivatives of $D$, $R_i$ at $x_0$) in $\kappa_1,\dots,\kappa_j$ and
$P_1,\dots,P_{j-1}$, of total order $j$. So every $P_j$ is an exponential polynomial
$\sum_\nu e^{\nu s}\pi_{j,\nu}(s)$ ($\pi_{j,\nu}$ polynomial vectors), and $(*_j)$ holds for each frequency $\nu$
separately.

(a) *If $g_j$ and the $r_{ij}$ are constant in $s$, then $P_j(s)=k_j+z_{1j}e^{\lambda_1s}e_1+z_{2j}e^{\lambda_2s}e_2$
with a constant vector $k_j$.* Indeed the part $y$ of $P_j$ with frequencies $\nu\ne0$ satisfies $y'=\Lambda y$ and
$dR_i(p)y\equiv0$, so $y(0)\in T_p$ (item 1) and $y=z_1e^{\lambda_1s}e_1+z_2e^{\lambda_2s}e_2$. The part
$\pi(s)=\sum_{n\le m}a_ns^n$ with frequency $0$ satisfies $\pi'=\Lambda\pi+g_j$ and $dR_i(p)\pi=$ const; if $m\ge1$,
the coefficients of $s^m$ give $\Lambda a_m=0$ and $dR_i(p)a_m=0$, so $a_m\in T_p\cap\ker\Lambda=0$. So $m=0$.

(b) Let $j_0$ be the first index with $(z_{1j_0},z_{2j_0})\ne(0,0)$, if there is one; by (a) and induction
$P_j=k_j$ is constant for $j<j_0$ and $P_{j_0}=k_{j_0}+z_1e^{\lambda_1s}e_1+z_2e^{\lambda_2s}e_2$. Say $z_1\neq0$.
For $j_0<j<2j_0$ every term of $g_j$, $r_{ij}$ contains at most one factor $P_l$ with $l\ge j_0$ (two would give order
$\ge2j_0$), so, by induction on $j$, $g_j$, $r_{ij}$ and then $P_j$ have frequencies in $\{0,\lambda_1,\lambda_2\}$
only (possibly with polynomial coefficients; the part of $P_j$ with any other frequency $\nu$ solves the homogeneous
equations in $(*_j)$, hence has initial value in $T_p$ and frequencies $\lambda_1,\lambda_2$, so it is zero). At
order $2j_0$ a term with frequency $2\lambda_1$ must contain two factors of order $\ge j_0$ with frequency $\lambda_1$,
hence it is the term with exactly the two factors $P_{j_0},P_{j_0}$: the part of $g_{2j_0}$ with frequency $2\lambda_1$
is $\tfrac12z_1^2D''(p)[e_1,e_1]e^{2\lambda_1s}$, and that of $r_{i,2j_0}$ is $\tfrac12z_1^2R_i''(p)[e_1,e_1]e^{2\lambda_1s}$.
The part $e^{2\lambda_1s}\pi(s)$ of $P_{2j_0}$ then satisfies $\pi'=(\Lambda-2\lambda_1)\pi+\tfrac12z_1^2D''(p)[e_1,e_1]$;
as $2\lambda_1$ is not an eigenvalue, $\pi$ is the constant $z_1^2q_1$ (top coefficient as in (a)). The frequency
$2\lambda_1$ part of the second equation of $(*_{2j_0})$ is therefore $z_1^2\rho_1(R_i)=0$ for all $i$, a contradiction.
In the same way $z_2\ne0$ contradicts $\rho_2(R_{i'})\neq0$.

(c) So there is no $j_0$: all $P_j$ are constant, $P_\varepsilon(s)$ does not depend on $s$, and
$D(P^0(\varepsilon))=0$, a contradiction. Hence $\mathcal Z_\infty\cap N\subset\operatorname{Stat}$ for a neighbourhood
$N$, i.e. $\mathcal Z_\infty\cap N=\mathcal K\cap N$. Finally $p$ is an isolated point of
$\operatorname{Stat}\cap Z(\kappa)$, because the tangent space of this scheme at $p$ is
$\ker\Lambda\cap\bigcap_i\ker dR_i(p)\subset T_p\cap\ker\Lambda=0$.

(The proof uses nothing special about two modes. It gives the following *second-order rigidity criterion* at any
$(p,\kappa)\in\mathcal K$: if $T_p=\bigoplus_{j\le r}\mathbb Ce_j$ with $\Lambda e_j=\lambda_je_j$, the $\lambda_j$
nonzero and pairwise distinct, no $2\lambda_j$ an eigenvalue of $\Lambda$, and for every $j$ some $\rho_j(R_i)\ne0$,
then $\mathcal Z_\infty=\mathcal K$ near $(p,\kappa)$. In (b) one takes $j$ with $z_j\ne0$ such that $\lambda_j$ is an
extreme point of the convex hull of $\{\lambda_k:z_k\neq0\}$; then $2\lambda_j=\lambda_k+\lambda_l$ with
$z_kz_l\ne0$ only for $k=l=j$. For $r=0$ it is Theorem F.2 as a statement about sets; $r=1$ is the case of Killing
data with one surviving mode, for which I have only numerical examples: Remark (d) below.)

*Item 6* is the following proposition.

**Proposition (one surviving mode: a dichotomy).** Let $(p,\kappa)\in\mathcal K$ with $T_p=\mathbb Ce$,
$\Lambda e=\lambda e$, $\lambda\ne0$, and suppose that no $k\lambda$, $k\ge2$, is an eigenvalue of $\Lambda$. Let
$P(\tau)=p+\tau e+\sum_{k\ge2}p_k\tau^k$ be the invariant curve of $D$ through $p$ tangent to $e$:
$D(P(\tau))=\lambda\tau P'(\tau)$, i.e. $(k\lambda-\Lambda)p_k=d_k:=[\tau^k]\,D\big(p+\sum_{j<k}p_j\tau^j\big)$, and let
$r_{i,k}=[\tau^k]\,R_i(P(\tau))$ ($r_{i,1}=0$, $r_{i,2}=\rho(R_i)$). Then either

- all $r_{i,k}$ vanish: then the curve lies in $Z(\kappa)$, and $s\mapsto P(e^{\lambda s})$ is a nonconstant solution of the
  fifth-order system, with the same constants, tending to $p$; or
- some $r_{i,k}\ne0$: then $\mathcal Z_\infty=\mathcal K$ near $(p,\kappa)$ — all solutions of the fifth-order system
  near $p$, for all constants near $\kappa$, are constant.

So near such a datum nonconstant solutions cannot be produced by changing the constants: they exist nearby only if
the one curve that $D$ itself singles out consists of solutions. *Proof.* The series converges (no resonances
$k\lambda=\lambda_j$, and $|k\lambda-\lambda_j|\ge ck$: the classical majorant argument for the invariant curve
tangent to an eigenvector), which gives the first case. For the second let $k_0$ be the least $k$ with some
$r_{i,k}\neq0$, and take an arc as in the proof of item 5, with first oscillating term
$P_{j_0}=k_{j_0}+ze^{\lambda s}e$, $z\ne0$. Claim: for $n\ge1$, the part of frequency $n\lambda$ of $P_l$ vanishes for
$l<nj_0$ and equals $z^np_ne^{n\lambda s}$ for $l=nj_0$ ($p_1=e$), and $P_l$ has no frequencies other than $0$ and the
$n\lambda$. Induction on $l$: a term of $g_l$ or $r_{il}$ is multilinear in factors $P_{l_1},\dots,P_{l_m}$ and
$\kappa$'s with $\sum l_\nu\le l$; it has a part of frequency $n\lambda$ only through parts of frequencies $n_\nu\lambda$
of the factors with $\sum n_\nu=n$, which requires $l_\nu\ge n_\nu j_0$, so $l\ge nj_0$, with equality only if there
are no $\kappa$'s, no factor contributes a part of frequency $0$, and every factor contributes its top part
$z^{n_\nu}p_{n_\nu}e^{n_\nu\lambda s}$ (which has no polynomial coefficient). Hence the part of
frequency $n\lambda$ of $g_{nj_0}$ is $z^nd_ne^{n\lambda s}$, that of $P_{nj_0}$ is $z^n(n\lambda-\Lambda)^{-1}d_ne^{n\lambda
s}=z^np_ne^{n\lambda s}$ for $n\ge2$ ($n\lambda$ is not an eigenvalue), and parts of $P_l$ with a frequency that does not
occur in the forcing solve the homogeneous equations, hence lie in $T_p$ and have frequency $\lambda$. The part of
frequency $k_0\lambda$ of the row equation of order $k_0j_0$ is then $z^{k_0}r_{i,k_0}=0$ for all $i$: a contradiction.
So there is no $j_0$, and the proof ends as in item 5 (c). $\square$

*The certificate for item 5* (last part of `work/resonant_exact.py`, interval arithmetic over the box $X$, with
$\lambda_1=\sqrt\mu$, $e_{1,2}=e_+\pm w/\sqrt\mu$, $q_j$ by Cramer's rule): $\det(\Lambda\mp2\lambda_1)=\pm0.788243\ldots\ne0$ and
$$\rho_1(R_0),\dots,\rho_1(R_3)=-1.20706834\ldots,\ -2.61669938\ldots,\ 2.67549389\ldots,\ -0.49901709\ldots,$$
$$\rho_2(R_0),\dots,\rho_2(R_3)=-1.20706834\ldots,\ -2.67549389\ldots,\ 2.61669938\ldots,\ -0.72597354\ldots$$
at the axisymmetric datum (in the picture $t=-1$; the endpoints of each interval agree to the 15 digits printed), and
$\rho_1(R_i)=3.3067\ldots,-4.5678\ldots,-0.4034\ldots,1.7910\ldots$, $\det(\Lambda-2\lambda_1)=-18.88\ldots$ at the
helical one. (As the symmetry requires, $\rho_2(R_0)=\rho_1(R_0)$ and $\rho_2(R_1)=t\rho_1(R_2)$,
$\rho_2(R_2)=t^{-1}\rho_1(R_1)$.) The independent script `work/resonant_check_laurent.py` recomputes the $\rho_j(R_i)$
in 50-digit floating point from `rows/laurent.py` and agrees to the 15 digits printed; it also evaluates
$R_i(p+\varepsilon e_1+\varepsilon^2q_1)/\varepsilon^2$ exactly at rational $\varepsilon=10^{-4},10^{-6}$ (no derivatives of the rows),
which tends to $\rho_1(R_i)$ as it must. Note that items 4 and 5 use
different second-order numbers: $\Omega$ is the coefficient at frequency $0$ (which for free constants could be
absorbed by changing $\kappa$), the $\rho_j$ are the coefficients at frequencies $\pm2\lambda_1$ (which cannot). $\square$

*Remarks.* (a) Count: the symmetric Killing data form a 6-dimensional family ($t,c,\delta,\omega_F,\ell_{GG},m_{FGG}$);
a surviving pair costs the four conditions $dR_0e_+=dR_1e_+=dR_3e_+=dR_1w=0$, so the doubly resonant ones form a
family of dimension 2 (1 modulo scaling), as the helical certificate confirms locally. In the whole Killing family
(dimension 10) a surviving mode costs 4 conditions and two modes cost 8, so a 2-dimensional set of doubly resonant
Killing data is expected there too (not investigated). (b) Numerically (60 digits, part 5 of the script, not
certified): at $p^*$ the Jacobian of $(R_0,R_1,R_2,R_3,DR_1,DR_2)$ has rank 4 (by parity it cannot exceed 4 at such a
point), its kernel is 3-dimensional, and the two quadratic forms $\ell_a\cdot F''(p^*)[v,v]$ on the kernel ($\ell_a$ a
basis of the left kernel) span a pencil containing nondegenerate conics; so the tangent cone of $Z(\kappa^*)$ at $p^*$
consists of at most four lines, and the fibre $Z(\kappa^*)$ is a curve near $p^*$ although its tangent space there is
3-dimensional. So also for the fibre itself the conclusion comes from the second order. (c) For the physics: the
solutions $\mathrm{Re}(ze^{i\omega s}e_1)$ are non-axisymmetric perturbations of an axisymmetric datum that satisfy
the conditions of the expansion through fifth order, with unchanged profile constants, to first order in the
amplitude (compare the perturbative study of weakly non-axisymmetric quasi-axisymmetric vacuum fields by Plunk and
Helander, J. Plasma Phys. 84 (2018); I did not compare the two settings); here $\omega$ times the radius of the axis
is $0.5126\ldots$, not an integer, so this particular solution does not close up around the axis. Theorem G is a
statement about the fifth-order system of Part A; that the datum $(p^*,\kappa^*)$ is the fifth-order jet of an
actual axisymmetric vacuum field I did not prove, but the count fits: an axisymmetric pair is
$\chi=\varphi+\chi_p(R,z)$ with $\chi_p$ axisymmetric harmonic, $\mathbf u=\partial_\varphi$, the axis a circle through
a critical point of $\chi_p$; with $\chi_p$ odd in $z$, and after normalizing the radius of the axis and $F=1$ on it,
the jets of $\chi_p$ of orders $2,\dots,5$ at the critical point have one free coefficient each, four in all, which
is the number of parameters $(c,\omega_F,\ell_{GG},m_{FGG})$ of the symmetric zero-torsion Killing data at $t=-1$; and
every such jet is the jet of a harmonic polynomial. By Theorem G.5 the conclusion for such fields would be: near
this axisymmetric field there is no non-axisymmetric solution of the conditions through fifth order, for any nearby
profile, although there are such solutions to first order in the amplitude. (d) *One surviving mode* (floating
point, not certified; `work/onemode.py` and `work/onemode_real.py`, 4 min each, outputs in `work/out/onemode.txt`,
`onemode_real.txt`). Killing data with $\dim T_p=1$ and a nonzero exponent exist. With general (non-symmetric)
constants the scripts solve $\Lambda e=\lambda e$, $dR_ie=0$ ($i\le3$) on the Killing family. The second script does
it at real data in the sense of Part B, with $\lambda$ real and $e$ tangent to the real locus, and finds two
solutions, for instance: $t=1$, $c=\bar d=-0.26999-0.10321i$, $\delta=-0.52920i$ (curvature $1$, torsion $0.4710$),
$\omega_F=3.2371$, $\omega_G=-1.5611$, $\ell_{FG}=-1.1870$, $\ell_{GG}=-7.8508$, $m_{FGG}=247.59$, $m_{GGG}=829.44$,
$\lambda=-1.80628$. There the matrix $[dR_i\Lambda^k]$ has one singular value $<10^{-14}$ and the others $\ge0.07$,
$\det(\Lambda-2\lambda)=4005.2\ne0$, and
$$\rho(R_0)=7.2562,\quad\rho(R_1)=-1.5602+15.8505i,\quad\rho(R_2)=1.5602+15.8505i,\quad\rho(R_3)=1.2827+2.7639i$$
(confirmed by $R_i(p+\varepsilon e+\varepsilon^2q)/\varepsilon^2$; $\rho(R_2)=-\overline{\rho(R_1)}$, consistent with the
reality structure and $R_1\circ j=-tR_2$). With the seed 2 the second script finds two more real data
(torsion $-0.1945$, $\lambda=-1.30026$, $\rho(R_0)=2.1336$; torsion $0.8925$, $\lambda=2.73350$, $\rho(R_0)=-1.9669$;
output in `work/out/onemode_real_seed2.txt`), again with $\dim T_p=1$, $\det(\Lambda-2\lambda)\ne0$ and all four
$\rho(R_i)\ne0$. The first script finds two solutions with real coordinates in the complex chart, with the same
outcome ($\lambda=3.45096$: $\rho(R_0),\dots,\rho(R_3)=-16.146,\ 29.367,\ 83.258,\ -2.147$). So, numerically, the
second alternative of Theorem G.6 holds at these data, already by the coefficients of order two: the linear
mechanism of Theorem F.2 fails there (this happens on a set of codimension 4 in $\mathcal K$, by count: a real
6-parameter family of real helical Killing data), and the second order restores the conclusion.

---

## 4. Why it holds: what is conceptual and what is not

**The picture.** A pair is a harmonic $\chi$ such that $H$ and $W$ are functions of $(F,G)$; conversely, if $\chi$
is harmonic, $W\neq0$, $H=h(F,G)$ and $W=w(F,G)$, then $\mathbf u=\nabla F\times\nabla G/W$ is divergence-free,
$\mathbf u\cdot\mathbf B=1$, and $[\mathbf u,\mathbf B]=0$ (it kills $F$ and $G$, so it is $\lambda\mathbf u$, and
$\lambda=\mathbf u(F)=0$ because $\mathcal L_{\mathbf u}\mathbf B^\flat=d(\mathbf u\cdot\mathbf B)=0$). In the
coordinates $(F,G,\chi)$ the non-metric structure is completely explicit:
$\mathbf B=G\partial_F+h\,\partial_G+F\partial_\chi$, $\mathbf B^\flat=d\chi$, $dV=dF\,dG\,d\chi/w$,
$\mathbf u=\partial_\chi$. So the profile $(h,w)$ is the complete invariant of the triple $(\mathbf B,\mathbf
B^\flat,dV)$ under diffeomorphisms, the hidden symmetry is the translation in $\chi$, which slides along the axis at
unit speed ($\mathbf u=\mathbf B$ on $\Gamma$), and what varies along the axis is only the *Euclidean metric seen from
this fixed structure*: the curve $P(s)$. A pair with profile $(h,w)$ is a flat metric $g$ on the model with
$g(\mathbf B,\cdot)=d\chi$ and volume $dV$ (equivalently a conformal structure on each equipotential surface
$\{\chi=\text{const}\}$, whose area form is prescribed); it is Killing iff $g$ does not depend on $\chi$. In this
language the constants of level $n$ are functions of the Euclidean jet at an axis point that must not change along
the axis, (T) says that non-Killing flat metrics on a given model are isolated modulo the translation, already at
fifth order, and Theorem C says that this isolation is what makes the invariants algebraically dependent.

**Why fifth order, and why "dimension two or more".** By Theorem E every level $n\ge4$ contributes the $W$-conditions
and exactly one scalar; in the chart, level 4 leaves one function $\Xi_4$ and level 5 leaves five, $M_\bullet$ and
$\Xi_5$. The chart has dimension 7, so:

- at level 4 the fibre $\{\Xi_4=h_{FFF}\}$ is a hypersurface; excluding invariant surfaces in it needs five
  independent derivative conditions $D^k\Xi_4=0$ for *every* value of the constants;
- at level 5 the number of constants, $1+5=6$, reaches $\dim U-1$: the fibres of $\Pi$ are curves (Theorem B), so a
  family of dimension $\ge2$ can live only in a jumped fibre, and *no* derivative condition is needed off a set of
  constants of codimension $\ge2$;
- by the same count, curves cannot be excluded at this order: $Z(\kappa)$ *is* a curve, and whether $D$ is tangent to
  one of its components is a condition of higher order. This is why (T) stops at "two or more" and why the closures
  of dimension 1 need other means.

**What is not conceptual, and why.** After Theorems A, B, C, E the remaining content of (T) is the second half of
Theorem B.4: *a jumped fibre of the profile map contains no invariant surface on which $D\ne0$.* I do not see a
principle that gives this. Two things can be said precisely about what a principle would have to get past.

1. *A uniform first-order argument cannot work.* Every argument I know that proves a statement of the type of (T)
   without looking at coefficients is of first order: a rank count (Theorem B: the fibre is a curve where the
   Jacobian has rank 6), an observability or infinitesimal-rigidity statement (Theorem F: the linearized system has
   no solutions; "isolated $\Rightarrow$ algebraic" in Theorem C with the differentials $d(D^kR_i)$), a transversality
   statement. Applied to all of $Z_\infty$ they would prove (T₁). By Theorem G.3, (T₁) is *false* at explicit real
   axisymmetric data: there the linearized fifth-order system has a two-parameter family of oscillating solutions, all
   differentials $d(D^kR_i)(p^*)$ vanish on a common plane, and the first-order data are exactly those of a smooth
   invariant surface through $p^*$. That there is no such surface (Theorem G.4), and that in fact no nonconstant
   solution comes near $p^*$ for any constants near $\kappa^*$ (Theorem G.5), are statements about numbers
   ($\Omega$, $\rho_j(R_i)$) built from second derivatives of $D$ and of the rows. In algebraic terms: the invariant
   scheme $V(D^kR_i)$ is not reduced at $p^*$ — the differential ideal generated by the rows is not radical there —
   and an argument that controls only the differentials of the $D^kR_i$ does not see the truth.
2. *What this means for (T), and what it does not.* The resonant Killing data are stationary points, and (T) is
   about nonconstant solutions. Theorem G.5 shows that near the certified data there are none; so there the
   conclusion of (T) holds for a reason of second order, by an argument that is uniform (the expansion in the
   amplitudes of the surviving modes, sorted by frequency) but ends in the nonvanishing of specific numbers. On the
   family of doubly resonant Killing data (dimension 2 in the symmetric family, expected dimension 2 in the whole
   Killing family) these numbers are values of polynomials on an exceptional locus; I see no structure that makes
   them nonzero a priori (the resonance of $\lambda_1+\lambda_2=0$ with the zero mode is forced by the symmetry, so the
   obstruction $\Omega$ *can* occur; that it *does* is the number), and where they vanish the next order decides. What
   Theorem G does not show is that a proof of (T) must contain such checks: a proof could avoid the stationary points
   altogether, by proving the first-order statement (T₁′) at nonstationary points only, or isolation (Theorem C) by
   other means. I could not test (T₁′): I do not know a nonconstant solution of the fifth-order system.
3. *The jumped fibres.* Whether $\mathcal E_0\neq\emptyset$, i.e. whether $Z(\kappa)$ has a component of dimension
   $\ge2$ for some $\kappa$, I could not decide. For a general map $\mathbb C^7\to\mathbb C^6$ depending on finitely
   many parameters such fibres do not occur (a 2-dimensional fibre component lies in the Thom–Boardman strata
   $\Sigma^{2,2,\dots,2}$ of every length, whose codimensions grow without bound), so there is no reason from counting
   to expect them; but $\Pi$ is special (for instance at *every* symmetric Killing point the $6\times7$ Jacobian has
   rank $\le5$ by parity, and at the resonant ones rank 4), and at $p^*$ the fibre is a curve only because of a
   second-order nondegeneracy (Remark (b) in 3.7). Deciding $\mathcal E_0$ is a parametric dimension computation for
   six polynomials of degrees 10–18 in seven variables with fourteen parameters; a single instance at numerical
   constants (Singular, modulo a prime) did not finish in 5 minutes (`work/zdim.py`).

So my answer to "conceptual or computational" is: the *form* of (T) and its truth for general constants are
conceptual (Theorems A, B, C, E: the divergence identity, the count $6=7-1$, and "isolated $\Rightarrow$ algebraic").
For the truth of (T) at *all* constants I found no conceptual reason, and I cannot prove that there is none. What
any proof has to deal with is (a): the fibres $V(R_0,R_1,R_2,R_3,DR_1,DR_2)$ of dimension $\ge2$, if there are any
(open); there $D$ must be shown not to be tangent to a surface. What a soft proof cannot do is (b): argue uniformly
at first order over the invariant locus, because the invariant scheme is not reduced at the resonant Killing data
(Theorem G), where the second order decides through explicit nonzero numbers. Whether the scheme is reduced along
nonconstant solutions — (T₁′), which would give (T) by a first-order argument away from the stationary points — is
open.

**Numerical observation (not a proof, not used).** At random rational constants the sets $\{D^kR_0=0,\ 1\le k\le
m\}$ found by Newton's method had full-rank Jacobians for $m\le6$ and $D^7R_0\ne0$ on them (`work/probe3.py`), i.e.
they drop by one dimension per equation, as expected.

---

## 5. What stays open

1. **(T) on $\mathcal E_0$**, by an argument: no invariant surface in a jumped fibre of $\Pi$. Not proved here; (T)
   itself is proved elsewhere.
2. **Is $\mathcal E_0$ empty?** I proved $\dim\overline{\mathcal E_0}\le12$ and did not determine whether
   $\mathcal E_0$ is empty. If it is, then (T) follows from Theorems A and B alone, in the stronger and cleaner form
   **(T⁰): for $\delta\ne0$, $Z(\kappa)$ is empty or a curve.** I have no evidence against (T⁰) (at the resonant
   datum of Theorem G the fibre is still a curve near $p^*$, numerically), and no proof. For a given $\kappa$,
   "$\kappa\notin\mathcal E_0$" is one Gröbner computation ($\dim V(R_0,R_1,R_2,R_3,DR_1,DR_2)\le1$ in seven
   variables, degrees 10–18, up to 3600 terms at numerical constants); with Singular modulo 32003 it did not finish
   in 5 minutes at random constants nor in 2.5 minutes at $\delta=1$, all other constants $0$ (`work/zdim.py`), and
   I did not pursue it: it would need an elimination adapted to the structure (for instance $R_0$ is, up to a unit,
   monic of degree 2 in $\eta$, and $R_3$, $DR_1$, $DR_2$ monic of degree 3), not more time.
2a. **The resonant Killing data.** Theorem G certifies two points (and Section 3.7 lists further certified points
   on the curve through them). Open: the whole locus where $\dim T_p\ge2$ (in the symmetric family and in the full
   Killing family); whether the second-order numbers $\rho_j(R_i)$ and $\Omega$ can vanish on it, and what happens
   then (third order); and the same question at Killing data with $\dim T_p\ge2$ that are not symmetric. A uniform
   statement "near every Killing datum all solutions of the fifth-order system are constant" (Theorem F.2 without
   "generic") is open; Theorem G.5 proves it at the certified resonant data, and Theorem G.6 reduces it, at Killing
   data with one surviving mode, to the question whether the invariant curve of $D$ along the mode lies in $Z$.
2b. **(T₁′): first-order (T) along nonconstant solutions.** I do not know a single nonconstant solution of the
   fifth-order system, so I could not test whether the tangent space of $Z_\infty$ can be two-dimensional at a
   nonstationary point. (By Theorems F.2 and G.5 there are none near generic Killing data and near the certified
   resonant ones, for any constants.) (T₁′) implies (T) and is not excluded by anything here. It holds trivially
   at the points where the $6\times7$ Jacobian of Theorem B.4 has rank 6 (there already $T_pZ(\kappa)$ is a line), so
   it is a statement about the nonstationary points of $Z_\infty$ in the critical locus of the profile map $\Pi$.
3. **The polar locus.** The description by $\Pi$ needs $Da\cdot Db\ne0$; invariant subvarieties inside $\{Da=0\}$ or
   $\{Db=0\}$ are covered by Theorems A, B, C but not by the "six constant functions" form. They do not matter for
   (T)'s job: a nonconstant real solution leaves the polar locus (Section 3.6 (i)).
4. **Theorem E in the chart at all orders.** Theorem E is proved for the raw conditions; that the chart rows of level
   $n$ are, up to units and the elimination of $c_n$, these raw conditions is Part B; I verified the resulting
   identities only for $n=5$ (and the raw $n=4$ instance).
5. **Level 4 alone.** Whether the analogue of (T) for the single row $R_0$ holds (by count, Theorem B has no
   fourth-order version: the fibre of $\Xi_4$ is a hypersurface), and where Theorem F.1 fails.
6. The geometric dictionary of Section 4 (flat metrics on the model) is exact for pairs; I did not prove that points
   of $Z_\infty$ correspond bijectively to fifth-order jets of such metrics (this is the reduction of Part B, whose
   level-5 source rows I do not have).

## 6. Ideas not pursued, and what I would try next

- **Compute the jump locus.** $\mathcal Z^{(2)}\subset\{\operatorname{rank}J_P\le5\}$. Next step: the ideal of
  $6\times6$ minors of $J_P$ restricted to $\mathcal Z\cong\mathcal B$ (15 variables after eliminating the six
  constants rationally), first modulo a prime and at random $\kappa_{\rm low}$, to get $\dim$ of the critical set and
  of $\mathcal Z^{(2)}$; then intersect with the four tangency conditions $DR_0=DR_3=D^2R_1=D^2R_2=0$. A proof of (T)
  along these lines would be: $\dim\big(\mathcal Z^{(2)}\cap\{\text{tangency to second order}\}\setminus\mathcal
  K\big)\le2$ in the total space (by the scaling action this bounds every fibre by 1).
- **Use the six functions instead of the rows.** On $U^\circ$ a solution in $Z$ is a curve on which $\Xi_4$,
  $M_\bullet$, $\Xi_5$ are constant, and $DM$ lies in a 2-plane ($A\,DM=-(0,0,D^2R_1,D^2R_2)^\top$): tangency of $D$
  to the fibre is four equations, not six. The tangency variety $\{D\Xi_4=D\Xi_5=0,\ D^2R_1=D^2R_2=0\}$ has expected
  dimension 3 in $U$; non-Killing solutions are the one-dimensional fibres of $\Pi$ restricted to it.
- **Level 6.** By Theorem E level 6 adds six constants (five from $\log w$, one scalar); then the profile map has
  $12>7$ components and is generically injective, so at a regular point a solution is constant. A statement "every
  solution through a point where the level-6 profile map has rank 7 is Killing" would need only the rank count, and
  might be the cleanest route to the Killing conclusion for general constants.
- **Killing data with one surviving mode** (four conditions; a 6-dimensional family is expected): there
  $\dim T_p=1$ and (T) says nothing. By the Proposition of Section 3.7, nonconstant solutions exist near such a datum
  (for whatever nearby constants) if and only if the invariant curve of $D$ along the mode lies in $Z$, i.e. all
  coefficients $r_{i,k}$ vanish. This is where closures of dimension one would come from near the Killing family, if
  they exist: by count each order $k$ costs four conditions on a 6-parameter family. At the six examples of
  Remark (d) in 3.7 (floating point; four of them real data) already the $r_{i,2}=\rho(R_i)$ are nonzero.
  At the first complex-chart example ($\lambda=3.45096$) and at a seventh datum of the same kind ($\lambda=2.12800$,
  seed 2) the coefficients $r_{i,k}$, $k=2,\dots,5$, are all nonzero
  (`work/onemode_curve.py [seed]`, part 1; Taylor coefficients by sampling on a small circle; outputs
  `work/out/onemode_curve.txt`, `onemode_curve_seed2.txt`). By count the four $r_{i,2}$ vanish together on a
  2-dimensional subfamily, where order three decides. I tried to reach a point of it by continuation (the four
  coefficients scaled by $s$, $s$ from $1$ to $0$, with $c,d,\delta,\omega_G$ freed; $t=1$ and $\ell_{FG}$ fixed)
  and found none. From the first example the path with real unknowns turns back at $s\approx0.48$; from the seventh
  datum it stops near $s=0.995$. My first runs with complex unknowns and curved paths for $s$
  (`work/onemode_curve_c.py`) stalled at $63\%$, $93\%$ and $94\%$ of the path, for a reason of my own making: the
  equations were divided by the current norms $|dR_i|$, which makes the system real-analytic but not holomorphic, so
  these paths meet folds just as the real one does, and they say nothing. With the corrected script (constant
  normalization; outputs `work/out/onemode_curve_c_v3_phase0.9.txt`, `..._v3_phase0.4.txt`) the path
  $s(\tau)=(1-\tau)e^{0.9\pi i\tau}$ runs with full steps to $|s|=0.05$ and then, with shrinking steps, to
  $|s|=0.0056$ (where the run reached its time limit), through complex one-mode Killing data at which the four $r_{i,2}$ are $s$ times their initial values;
  but the data do not settle as $s\to0$:
  $$\omega_G=0.674-2.957i,\ \ 0.875-3.005i,\ \ 1.365-3.215i,\ \ 2.002-3.566i,\ \ 3.066-4.370i,\ \ 3.669-4.858i$$
  at $|s|=0.1,\ 0.05,\ 0.025,\ 0.0156,\ 0.0086,\ 0.0063$: $|\omega_G|$ doubles between $|s|=0.05$ and $0.006$, the
  slope of $\log|\omega_G|$ against $\log|s|$ is about $-0.44$ at the end, and on the points with $|s|\le0.05$ fits
  with negative powers of $s$ ($s^{-1/2}$, $s^{-1}$) are better than polynomial ones, without deciding the exponent
  (`work/onemode_curve_fit.py`). The other freed unknowns keep moving too (at $|s|=0.0063$: $c=0.0683-0.0561i$,
  $d=-0.1122+0.0751i$, $\delta=0.3249+0.2801i$, $\lambda=1.7026+0.2958i$), the steps that Newton's method accepts
  shrink below $10^{-4}$ near $|s|=0.006$, and Newton's method started towards $s=0$ itself does not converge. This
  is what a branch running to infinity as $s\to0$ looks like ($r_{i,2}\to0$ only as $\omega_G\to\infty$), but the
  data do not establish it. The second path ($e^{0.4\pi i\tau}$) fails at $|s|=0.07$, with steps shrinking to zero
  (a singularity of the branch close to that path; not examined). So I have no datum with $r_{i,2}=0$, and no
  evidence for the first alternative of Theorem G.6 anywhere. (Numerical observations, floating point, two paths
  from one datum; the numbers are read off `work/out/onemode_curve_c_v3_phase0.9.txt`, the fits are in
  `work/out/onemode_curve_fit.txt`. A second run of the same path, `work/out/onemode_curve_c_v4_phase0.9.txt`,
  got to $|s|=0.0052$, $\omega_G=4.087-5.179i$, before its time limit: the same trend.)
- **The resonant family as a guide to the case analysis.** If the known proof of (T) has cases that correspond to
  the resonant Killing data, Theorem G predicts what they must contain (a second-order nonvanishing); conversely the
  locus $\{\dim T_p\ge2\}$ and the zero sets of $\Omega$ and of the $\rho_j(R_i)$ on it are computable (seven
  polynomial equations of degree $\le10$ in seven unknowns in the symmetric case) and would tell where order three is
  needed. The same expansion (amplitudes of the surviving modes, sorted by frequency) applies at Killing data with
  one surviving mode and at $1{:}2$ resonances; a complete "local hidden-symmetry theorem at fifth order" — near
  *every* Killing datum all solutions are constant — would be the result of carrying it through all strata of the
  Killing family, each stratum ending in the nonvanishing of finitely many explicit coefficients.
- **Infinitesimal rigidity in terms of the fields, and its failure.** For a pair, a deformation with the same
  profile is, to first order, a vector field $\xi$ with $\operatorname{div}\xi=0$ and
  $(\mathcal L_\xi g)(\mathbf B,\cdot)=0$ ($g$ the Euclidean metric); equivalently
  $$[\xi,\mathbf B]=\nabla(\xi\cdot\mathbf B),\qquad\operatorname{div}\xi=0$$
  (then $\xi\cdot\mathbf B$ is harmonic and $\xi(F)=2\,\mathbf B(\xi\cdot\mathbf B)$). Killing fields of $\mathbb R^3$
  are solutions, and so is $\mathbf u$ (the solution with $\xi\cdot\mathbf B=1$; conversely a solution with
  $\xi\cdot\mathbf B$ a nonzero constant is a multiple of a hidden symmetry). The natural conjecture "every solution
  is a Killing field plus a multiple of $\mathbf u$" would be the all-order, first-order form of rigidity; it should
  do (T)'s job for the pair in question, but I did not prove the dictionary between formal solutions $\xi$ along the
  axis and tangent vectors of the invariant locus. Theorem G shows that the corresponding statement for the
  fifth-order system is false at an axisymmetric datum, so if the conjecture is true, it is because of the
  conditions of order $\ge6$; I did not pursue it. (The system is not elliptic: its characteristic covectors are
  those orthogonal to $\mathbf B$.)
- **The analogy with Bonnet's problem** (surfaces with prescribed metric and mean curvature): the equipotential
  surfaces of a pair carry a prescribed area form ($\sqrt F\,dF\,dG/w$) and a prescribed mean curvature (a fixed
  multiple of $G/F^{3/2}$) in the coordinates $(F,G)$. Bonnet
  families exist, so no soft principle forces isolation in problems of this type; I did not look for an analogue of
  Cartan's classification.

## 7. Code and commands

All commands are run from this directory. Exact arithmetic over $\mathbb Q$ (python-flint `fmpq_mpoly`,
`fmpq_mat`, or `fractions.Fraction`) for Theorems A–F and for the equations of Theorem G; interval arithmetic for the
certificates of Theorem G; floating point only where stated (independent cross-checks and the exploratory scripts).

| command | what it checks | time |
|---|---|---|
| `pyenv/bin/python work/syzygy_explicit.py` | Theorem A: the four identities, all 14 constants symbolic; prints the coefficients | 15 s |
| `python3 work/syzygy_pointwise_laurent.py` | Theorem A again, independently (only `rows/laurent.py`), at random rational points | 5 s |
| `pyenv/bin/python work/syzygy_proof.py` | the same identities in the form $\det A\cdot T_j=\dots$, factorization of $\det A$ | 15 s |
| `pyenv/bin/python work/fibre.py [seed]` | Theorem B: rank 6 at a general point of $\mathcal Z$; minors of $A$; inconsistency on the polar strata; rank 6 at a Killing point | 1 min |
| `pyenv/bin/python work/h4col.py` | coefficients of the level-5 constants in the rows | 10 s |
| `pyenv/bin/python work/killing.py [seed]` | Theorem F at a random rational Killing datum | 30 s |
| `pyenv/bin/python work/symmetries.py` | scaling weights; mirror map $j$ | 10 s |
| `pyenv/bin/python work/level4_source_check.py` | Theorem E, $n=4$, on the raw source rows | 20 s |
| `pyenv/bin/python work/syzygy_test.py` | pointwise form of Theorem A used to find it | 5 s |
| `pyenv/bin/python work/resonant_exact.py axi` | Theorem G at the axisymmetric datum: exact equations (E) and parity identities; Krawczyk test (interval arithmetic); $5\times5$ minor $\ne0$; $\Omega\ne0$; $\det(\Lambda\mp2\lambda_1)\ne0$ and $\rho_j(R_i)\ne0$; numerics on the fibre | 10 s |
| `pyenv/bin/python work/resonant_exact.py` | the same at the helical datum ($t=-1$, $\delta=1$) | 10 s |
| `pyenv/bin/python work/resonant_check_laurent.py axi` (or `hel`) | independent check of the two data with `rows/laurent.py` only: exact fractions at the rounded solution; the $\rho_j(R_i)$ in 50-digit floating point (`mpmath`), and again as $R_i(p+\varepsilon e_1+\varepsilon^2q_1)/\varepsilon^2$ | 5 s |
| `pyenv/bin/python work/resonant_family.py 19/20 10` (and `21/20 10`) | the same certificate at further points of the helical resonant curve ($t=-1$, $\delta$ multiplied by the factor at each step) | 2–3 min each |

Outputs of the last runs are in `work/out/` (`resonant_axi.txt`, `resonant_helical.txt`, and one file per script).
The times in the table are upper bounds measured here (most scripts take 2–15 s).

`work/fl.py` is the exact toolkit (Laurent polynomials as numerator over a monomial in $t,c,d$; the derivation $D$).
Exploratory, not used in Sections 1–3: `work/resonant.py`, `work/resonant_search.py`, `work/resonant_search_axi.py`
(floating-point search for the starting values of the certificate; the axisymmetric search takes about 10 minutes),
`work/onemode.py`, `work/onemode_real.py` (Remark (d) of Section 3.7, floating point), `work/onemode_curve.py`,
`work/onemode_curve_c.py [seed] [ntries] [nsteps] [phase]` (the continuation experiment of Section 6, floating
point; 15 to 60 minutes per run; the files `work/out/onemode_curve_c*.txt` without `v3` or `v4` in the name are from
the first, non-holomorphic version), `work/onemode_curve_fit.py` (reads the output of the corrected run and prints
the fits quoted in Section 6),
`work/zdim.py` (the Gröbner attempt of Section 5), `work/degs.py`, `work/initforms.py` (degrees and leading forms of
the six generators), `work/base.py`, `work/probe*.py`, `work/rank5.py`, `work/dep.py` (floating point or listings).
Interval arithmetic: `mpmath.iv` (outward rounding), precision 60 digits.
