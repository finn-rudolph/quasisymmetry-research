# Finite Fourier data and the first defect harmonic

**X152. CLAIM, exact coefficient checks, internal.** This strengthens
[Theorem A](axis.md). The period and disk hypotheses and all normalizations
are as there. The axial data are real. In this note $z=k^2$, $T=\tau-I_2$,
$P=k'/k$, $n=w/g\ne0$. Coordinate $l$ is arclength. Frequencies in
$u=e^{i l/g}$ use the whole period of the closed axis.

**Theorem B.** Suppose $z$ is a **nonconstant** trigonometric polynomial of
degree $m$ and $z\tau$ is a trigonometric polynomial of degree at most $m$.
Such an axis is impossible for the closed-line angular equations through
level six. No stellarator symmetry, pressure-gradient sign or prescribed
defect is needed. In particular constant torsion is covered.

**Corollary.** Suppose that in a parallel normal frame on the universal
cover the complex curvature is $e^{i\alpha l}\sum_{j=a}^b c_j u^j$ with
nonzero extreme coefficients. Then $a=b$. Indeed if $a<b$, $z$ has
degree $b-a$ and $z\tau$ is the imaginary part of the conjugate complex
curvature times its derivative, of degree at most $b-a$. A single mode
has constant curvature and torsion and a closed axis of this kind is a
circle. The periodic Riccati equation for $\sigma$ is autonomous there
and forces constant tilt. In particular [the formal symmetry induction
of S6](../../rounds/R22/strategy/strategy.tex#L841) then kills all
nontrivial defect jets and makes all field jets rotational. That last
step alone does not settle smooth flat departures.

### Strategy and a local result

We prove a restriction at **one place**, allowing more general data. The
derivation uses the mechanism of [X87](../X87/bounded.md), now with the
transported oscillators. They do affect the boundary equations and add
a new permitted ratio. In the proof, a Puiseux germ is expanded at
$u=\infty$. All exponents are rational. The same calculation uses formal
series if the equations hold formally. The particular value of $m$ in
the local statement can be any positive rational.

**Lemma B1.** Suppose the equations through level five hold on a germ,
$z\sim z_0 u^m$, $m>0$, and $z,T,\sigma$ are Puiseux in $u$, with
$T=O(1)$. Use the oscillators from real amplitudes at real $l$. Put
$v=u^m$. Then $\sigma\to J$, $J^2=-1$. Define the signed $\Omega$ by
$2J\Omega=i m/g$ and put $R=\Omega/n$. Necessarily
$$
 R\in\{1,3/4,1/2\},\qquad
 z=z_0 v+O(1),\qquad T=T_0+O(1/v),\qquad
 \beta_1^{\rm osc}=0 .
$$
At $R=1$ the index-three part of $\beta_3^{\rm osc}$ also vanishes and
$T_0=0$. At $R=3/4$ the index-three part is necessary. The lemma uses
neither the absence of poles elsewhere nor closure in space.

**Deduction of Theorem B.** By [Section 2 of the first proof](axis.md#2-a-pole-test-that-does-not-assume-the-tilt),
the tilt is algebraic over $u$. Indeed $T$ is rational and $Q_2$ is
cubic in $\sigma$ with nonzero cubic coefficient. Continue the axial
identities to a place over $u=\infty$. The transported factors are
algebraic since $w$ is rational. The assumptions on degrees give $T=O(1)$,
so the lemma removes all Fourier powers of $z$ strictly between $0$ and
$m$. Reality removes their negatives. The same holds for $z\tau$ by
multiplying the two expansions in the lemma. With a time shift
$$
   z=A+B\cos(ml/g),\qquad
   \tau=\tau_0+\frac{a+b\sin(ml/g)}{z}
$$
with $A>B>0$ and all constants real. At the two simple zeros of $z$
in the $v$-sphere, $\sin(ml/g)$ has opposite nonzero purely imaginary
values. The residues with respect to $l$ of the second summand must
be $\pm i/2$ at both, by the same Section 2. Consequently $b=0$ and
$a\ne0$, which puts the problem under Theorem A.

## Proof of Lemma B1

### Weights and the two differential substitutions

Use $\epsilon=1/z$. The derivative $D=\partial_l$ preserves all bounds
$O(\epsilon^\delta)$ since $D v=2J\Omega v$. At first this is just a
complex logarithmic derivative. Equation (2) in [axis.md](axis.md)
forces $\sigma$ to be bounded (otherwise its quadratic term dominates),
with limit $J=\pm i$. Also $P\to J n R$.

Put $\rho=|n/(2\Omega)|=1/(2|R|)$. For a nonzero oscillator of angular
index $j$, both components grow as $v^{j\rho}$ with nonzero leading
coefficients. Their ratio (sine divided by cosine) tends to
$-J\operatorname{sign}(R)$. This uses reality of the two amplitudes
on the real axis. The forcing in $Q_2$ precludes $\rho>1$ when the
first oscillator is nonzero. Indeed the particular part is $O(z)$
and its competitor has a leading factor proportional to
$R-1-\operatorname{sign}(R)$, nonzero if $|R|<1/2$.

Use the following variables for **scaled** oscillator components. The
last column is the exponent $d$ multiplying each original pair by
$\epsilon^d$.

| radial degree | angular index | scaled pair | $d$ |
|---|---|---|---|
| 1 | 1 | $a,b$ | 1 |
| 2 | 2 | $c,d_2$ | 1 |
| 3 | 1 | $a_3,b_3$ | 2 |
| 3 | 3 | $c_3,d_3$ | 2 |

The scaled derivative is the usual rotation at $j n$ minus $2dP$
times the pair. We already know $a,b$ are bounded. In the polynomial
calculation $d_2$ is named `d` and $\epsilon$ is `H`.

For each degree $s=2,3,4$ multiply its rows by $\epsilon^{s-1}$ and take
the constant and linear coefficients in $\epsilon$, treating all scaled
variables and the jets of $P,T$ as independent for this step.
[The script](infinity.py) checks the absence of negative powers.
The result for $\epsilon Q_2$ is
$$
                \frac23(P'-f_0)+\epsilon B+O(\epsilon^2),
$$
where $f_0$ has no derivatives of $P$ and $B$ contains derivatives of
$P$ at most through $P''$. Thus
$$
       P'=f_0+\epsilon f_1+O(\epsilon^2),\qquad
       f_1=-\tfrac32 B(P'=f_0,\ P''=D_0 f_0).
$$
Here $D_0$ is the constant part of the derivation after substituting
$P'=f_0$. The other derivation rules are Riccati, the oscillator rules,
$D\epsilon=-2P\epsilon$ and formal differentiation of the $T$ jets.
The remainder estimate follows first to order zero and then to order
one, since all derivatives of bounded Puiseux inputs are bounded. This
justifies differentiating the substitution to obtain every $P^{(j)}$
modulo $\epsilon^2$.

On using the substitution the leading coefficients of all scaled rows
vanish identically. For $C_{32}$ the new term from the second oscillator
is exactly $-d_2\epsilon/2$ in $\epsilon^2 C_{32}$. The calculation
with $d_2=c=0$ and the direct contribution first give $d_2=O(1)$,
and therefore $c=O(1)$. Similarly the new term in $\epsilon^3 C_{42}$
is $\epsilon (b_3-9d_3)/5$. With the preceding bounds, first the
higher index and then the lower one must be bounded after scaling,
since they have different growth exponents. This proves the validity
of all four scaled pairs as bounded variables, without imposing a
bound on a pair before using the equation that supplies it.

Divide the remaining rows by one further $\epsilon$. Denote their
leading polynomials by $B_{Q3},B_{32},B_{Q4},B_{42},B_{43}$. They
must vanish modulo $O(\epsilon)$. The script constructs these
polynomials by a first variation of the leading coefficient plus the
linear coefficient with the order-zero substitution. Only $Q_2$ is
used to eliminate derivatives here.

### Stationary values

Set $\sigma=J$, $P=J n R$ and every positive derivative of $T$ to
zero, keeping the possibly complex $T_0$. All limits of scaled pairs
vanish except when their weights match $j\rho=d$. For a matching
pair write its limit as $(J n^s F,\operatorname{sign}(R)n^s F)$ with
$s=1$ in the first degree and $s=3$ in the others. The unknown $F$
may be complex. The limit of $P'=0$ gives
$$
 b_{20}=b_{02}+R-\tfrac12+J b_{11}
              +(R-1-\operatorname{sign}R)F_1/3 ,
$$
where $F_1=0$ unless it is the first pair that matches.
If $F_1=0$, reality implies $b_{11}=0$.

Form the two lower identities
$$
 U=(B_{Q3}+6nB_{32})/(12n^2),\qquad
 V=(B_{Q3}-2nB_{32})/(4n^2).
$$
The coefficient of $c_{30}$ in $U$ is one and it is absent from $V$.
Substitute for $c_{30}$ and reduce the next two identities modulo $V$,
without dividing by any possibly zero profile value. The respective
residues of $B_{Q4}/n^4,B_{42}/n^3$ are as follows. For the first
row $L=4(2R-1)(R-1)^2/5$.

| $R$ | pair that may match | $B_{Q4}/n^4$ | $B_{42}/n^3$ |
|---|---|---|---|
| no match | none | $-(2R+3)L$ | $L$ |
| $1/2$ | first | $6F/5$ | $-3F/10$ |
| $-1/2$ | first | $(-38F+36)/5$ | $(-7F-36)/10$ |
| $1$ | second | $0$ | $0$ |
| $-1$ | second | $48/5$ | $-48/5$ |
| $3/4$ | third, index 3 | $9(72F-1)/80$ | $-(72F-1)/40$ |
| $-3/4$ | third, index 3 | $-3(24F-245)/80$ | $(72F-245)/40$ |
| $1/4$ | third, index 1 | $(88F+63)/80$ | $(8F-9)/40$ |
| $-1/4$ | third, index 1 | $-3(8F-125)/80$ | $-(8F+75)/40$ |

This leaves $1,3/4,1/2$. In the last case $\beta_1^{\rm osc}$ vanishes
since the leading amplitude must be zero. At $R=3/4$ we need $F=1/72$
in the last scaled pair. At $R=1$ one has
$n^2 F=b_{02}+p_\psi(0)/2$ in the second pair.

### No intermediate frequency

For any survivor write $\mathcal Z(v)=z/(z_0 v)\to1$. Riccati gives
$\sigma=J+O(1/v)$: a first correction $v^{-\delta}$
with $0<\delta<1$ would need $2R\delta=2$ by linearization, impossible.
At $R=1$, the coefficient of $v^{-1}$ is resonant and requires
$T_0=0$ since the forcing is $-2T_0/(z_0 v)$.

Consider the least positive exponent $\delta<1$ in $\mathcal Z,T$ or the
nonconstant parts of the scaled pairs, if any. Put $E=v^{-\delta}$
and $\ell=2R\delta$. Use
$$
 \mathcal Z=1+ZE+\cdots,\quad P=Jn(R-\ell ZE/2)+\cdots,\quad
 T=T_0+WE+\cdots,\quad T^{(j)}=(-Jn\ell)^j W E+\cdots\quad(j\ge1)
$$
where the $Z$ on the right is the scalar correction coefficient.
The coefficient of $E$ in any product is found modulo $E^2$.
The leading part of a matching oscillator acquires the factor
$1-dZE$. Its opposite-frequency part has relative exponent $2d\ge2$.

Potential direct inputs at this order are the scaled first pair
$(JnX,nX)E$ at $\ell=1$ for $R=1$ and $\ell=1/2$ for $R=3/4$,
and the scaled index-three pair $(Jn^3Y,n^3Y)E$ at $\ell=1$ for
$R=1$. Indeed the exponents are $d-j\rho$ for a nonmatching pair,
with all negative ones already excluded. No other positive input
lies below 1. The linearized speed equation gives
$$
              \ell(\ell-3)Z/2+(R-2)X=0 .
$$
Without direct input, $Z=0$, since $0<\ell<2R\le2$. Then the
coefficient in $B_{32}$ is $n^2 W$ times, at $R=1,3/4,1/2$ respectively,
$$
       \ell(\ell+1)/4,\qquad (2\ell^2+\ell+1)/8,\qquad \ell^2/4 .
$$
All are nonzero.

With direct input use the constant values $U=V=0$ as above.
At $R=1,\ell=1$ the speed equation sets $Z=-X$. The coefficients
in $B_{Q3}+4nB_{32}$ and $B_{42}$ are $-3n^2 X/2$ and $-9n^3Y/5$.
At $R=3/4,\ell=1/2$ use $Z=-2X$. The coefficient in $B_{42}$ is
$-3n^3 X/20$. This sets the direct inputs to zero, reducing to the
preceding nonzero spin factors. There is no such least exponent.
This proves Lemma B1 and the theorem.

## Exact checks

Run from the root

```sh
SW_THREADS=1 swarm/sw run X152 swarm/X152/infinity.py
```

[Code](infinity.py) and [transcript](infinity.txt). The input is the
unrestricted $P,T$ jet calculation verified against Q5 by
[check.py](check.py) with `--compare`. The leading-weight argument
requires only levels through five. The final obstruction on the two
remaining frequencies uses [the level-six calculation](axis.md#5-small-characteristic-zero-certificate).
A finite Fourier assumption on $z$ or analogous input is substantive.
The one-place lemma by itself is not a classification of algebraic or
transcendental axial orbits.

