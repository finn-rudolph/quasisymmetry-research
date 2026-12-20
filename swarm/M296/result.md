# M296 result · constancy of $F,G$ on a period

**Answer to the brief's question: no, not by an identity of the kind asked for.** A period-integral (sign) identity, a
monotone quantity, a maximum principle or a periodic transport identity that forces $DF=DG=0$ from the rows cannot
exist at the order at which such identities are normally positive. Nor can the rows give a linear equation for
$F$ or $G$ of maximum-principle or transport type. The reason is structural and short (§1). It
holds in V and, with the same mechanism, in the definite case (§4). Two rows alone are not even rigid on a
period (§3, a new control). One positive by-product: in V the two-invariant target reduces to one scalar
inequality that needs no rows in one direction (§2).

All evidence here is internal (this lane's own scripts and proofs). Nothing is refereed.

Notation: gauge V, $K=k^2$, $X=-s$, $p=D\log k+X$, $Y=\tau-I+1/K$, $F=1/K+KX^2$, $G=p^2+Y^2$, $z=KX$. A *constant
state* is $p=X_0$, $Y=(1/K_0-K_0X_0^2)/2$ with all higher jets zero. Rows: X312's flat-metric recurrence
(`metric.rankone("V")`), $d_3=H_{31}=0$.

## 1. Why there is no sign, monotone, maximum or transport identity (V)

### 1.1 The constants make the constant-state map a submersion — exact

On constant states the six rows are polynomials $R_i^c(K_0,X_0;\text{constants})$. Their Jacobian in the six
constants $(P,A_1,H_{40},H_{23},H_{32},H_{50})$, rows ordered $20,32,30,43,42,40$, is lower triangular with diagonal
$$
 -2,\quad \tfrac12,\quad 12K_0,\quad 2K_0,\quad 6K_0,\quad 20K_0,\qquad \det=-2880K_0^4 ,
$$
for all $K_0>0$, $X_0$ and all values of the other constants.
[zeromode.py](zeromode.py) → [zeromode.txt](zeromode.txt), exact (flint + sympy).

Side fact: $R_{43}$ vanishes identically on even constant states ($X_0=j=H_{13}=H_{23}=H_{05}=0$), but not off them.
Its pivot is $2K_0H_{23}$.

### 1.2 Proposition — CLAIM (complete proof below, internally checked)

Let $(s_*,c_*)$ be a constant solution of the six rows with $H_{40}>0$, and let $\delta=(\delta K,\delta X)$ be a
nonconstant single-harmonic periodic solution of the six rows linearized there, constants fixed. All functions
below are $C^2$ functions of finite jets of $(K,X)$ and of the constants, defined near $(s_*,c_*)$. Identities are
identities on jets.

**(a) Sign and monotone identities.** If $\sum_{i,a}\mu_{i,a}D^aR_i=D\Phi+N$ with $N\ge0$, then $N$ and $dN$
vanish at the constant solution and the Hessian of $N$ there annihilates the jet of $\delta$ at every point:
$N''(j\delta(l),j\delta(l))=0$ for all $l$.

**(b) Transport identities.** If $D\Psi-c\,\Psi=\sum\mu_{i,a}D^aR_i$ and $\Psi=0$ on constant states, then
$d\Psi(j\delta)\equiv0$.

**(c) Maximum principles.** If $D^2\Phi=\alpha\,D\Phi+N+\sum\mu_{i,a}D^aR_i$ with $N\ge0$, then
$d\Phi(j\delta)\equiv0$ and again $N''(j\delta,j\delta)\equiv0$.

*Proof of (a).* On constant states every $D^aR_i$ with $a\ge1$ and $D\Phi$ vanish, so
$\sum_i\mu_{i,0}R_i^c=N^c\ge0$ as functions of $(K_0,X_0)$ and the constants. $N^c$ vanishes at $(s_*,c_*)$, a
minimum, so $dN^c=0$ there, that is $\sum_i\mu_{i,0}(s_*,c_*)\,dR_i^c=0$. By §1.1 the six differentials are
independent already in the constants (interior point: $H_{40}>0$). Hence $\mu_{i,0}(s_*,c_*)=0$ for every $i$.

Put $(K,X)_\epsilon=s_*+\epsilon\delta$ with the constants fixed. Then $R_i(\epsilon)=O(\epsilon^2)$ in every
$C^m$ norm. Integrate the identity over the period. For $a\ge1$ integrate by parts:
$\oint\mu_{i,a}D^aR_i=(-1)^a\oint(D^a\mu_{i,a})R_i=O(\epsilon)\cdot O(\epsilon^2)$, since $\mu_{i,a}$ is constant in
$l$ at $\epsilon=0$. For $a=0$, $\mu_{i,0}(\epsilon)=O(\epsilon)$ by the first step. So $\oint N(\epsilon)=O(\epsilon^3)$.
As $N\ge0$ vanishes at the constant jet, $dN=0$ there and
$N(\epsilon)=\tfrac12\epsilon^2N''(j\delta,j\delta)+O(\epsilon^3)$ with $N''\ge0$. Hence $\oint N''(j\delta,j\delta)=0$
and the integrand vanishes pointwise. ∎

*Proof of (b).* At first order in $\epsilon$ the right side vanishes ($\mu^0$ is constant in $l$, $R_i^1=0$) and
$\Psi^0=0$, so $D\Psi^1=c^0\Psi^1$ with $\Psi^1=d\Psi(j\delta)$ a periodic single harmonic and $c^0$ a real
constant. If $c^0\ne0$ a periodic solution is zero. If $c^0=0$ it is constant, hence zero. ∎

*Proof of (c).* As in (a), constant states give $N^c+\sum\mu_{i,0}R_i^c=0$, so $\mu_{i,0}(s_*,c_*)=0$, and
$N=dN=0$ at the constant jet. At first order $D^2\Phi^1=\alpha^0D\Phi^1$ for the single harmonic
$\Phi^1=d\Phi(j\delta)$ of frequency $\omega\ne0$. Since $-\omega^2\ne i\omega\alpha^0$ for real $\alpha^0$, $\Phi^1=0$.
At second order take the period mean. The left side and $\alpha^0D\Phi^2$ have mean zero, $\alpha^1D\Phi^1=0$,
the terms $\mu^0_{i,a}D^aR_i^2$ with $a\ge1$ have mean zero and those with $a=0$ vanish. What remains is
$\tfrac12\oint N''(j\delta,j\delta)=0$. ∎

**(d) Linear equations for a quantity.** Let $\Psi$ vanish at the constant solution and suppose
$\sum_{k=0}^m a_kD^k\Psi=\sum\mu_{i,a}D^aR_i+E$, where $E$ and $dE$ vanish at the constant jet (no sign is asked of
$E$). Let $\chi(\lambda)=\sum_ka_k^0\lambda^k$ with $a_k^0$ the values at the constant solution. If $\delta$ has
frequency $\omega$ and $\chi(i\omega)\ne0$, then $d\Psi(j\delta)\equiv0$.

*Proof of (d).* At first order the right side vanishes, as in (b), and $\Psi^0=0$. So
$\sum_ka_k^0D^k\Psi^1=0$ for the single harmonic $\Psi^1=d\Psi(j\delta)$, that is $\chi(i\omega)\Psi^1=0$. ∎

(b) is the case $\chi=\lambda-c$. The first half of (c) is $\chi=\lambda^2-\alpha\lambda$. A classical maximum
principle $D^2\Psi=\alpha D\Psi+\beta\Psi+\dots$ with $\beta\ge0$ has $\chi(i\omega)=-\omega^2-i\alpha\omega-\beta\ne0$.

The same proofs apply to any sub-collection of rows with its own first-order solutions.

Scope of (a) and (c): $N\ge0$ is used on all jets near the constant jet, including constant states that are not
solutions. An $N$ that is nonnegative only on jets of solutions is not covered. The usual reduction to the
covered case, adding multiples of the rows, needs the prolonged rows to be independent at the constant jet. They
are not: the linearizations of six rows in two unknowns have syzygies.

### 1.3 The first-order solutions exist — exact reduction, then 40 digits

X312 [vcircle §2](../X312/vcircle.md) (CLAIM) gives, for each $n\ge2$, constants with $H_{40}>0$ and a nonconstant
$n$-th harmonic solving the linearization of all six rows at the even circle $K=2$, $X=\tau=0$, $I=1/4$.
I re-derived this with separate linearization code (same row generator): [sixrow_lin.py](sixrow_lin.py) →
[sixrow_lin.txt](sixrow_lin.txt).

- Base solve, kernel $(b,c)=(8N(e-N-2),\,-(7N+e-4)/2)$ and the compatibility polynomial $Z(e,N)$ (leading
  $26336N^7$) agree with X312.
- $n=2$: $e=-0.676405\ldots$, $H_{40}=0.2282>0$, $P=-0.669$. $n=3$: $e=-7.88529\ldots$, $H_{40}=1.2003$.
  All six first-harmonic coefficients vanish to $4\cdot10^{-34}$.
- On these solutions $\delta K\ne0$, so $\delta F=-\delta K/K_0^2\ne0$ at first order.
- Second order ([second.py](second.py) → [second.txt](second.txt), 80-digit numerics): at the harmonic $2n$ the six
  rows give six equations for two unknowns. The augmented $6\times3$ matrix has rank 3 for $n=2,3$ (smallest
  row-scaled singular values $0.18$, $0.22$; relative least-squares defect of the right side $0.31$, $0.35$).
  Already rows $20,32,30$ are inconsistent. This agrees with vcircle §3.
- $n=4,5,6$, same scripts ([sixrow_lin_n456.txt](sixrow_lin_n456.txt), [second_n456.txt](second_n456.txt)):
  $e=-17.9805,\,-30.9614,\,-46.8273$ with $H_{40}=3.69,\,8.82,\,18.05>0$; first-harmonic coefficients vanish to
  $4\cdot10^{-31}$; obstructed at second order with defects $0.22,\,0.21,\,0.21$.

### 1.4 Consequences

- **No sign identity at second order.** $N$ cannot be $\alpha(DF)^2+\beta(DG)^2+\gamma(DK)^2+\dots$ with positive
  weights, nor any density whose Hessian at circles is definite on nonconstant jets. On the circles of §1.3,
  $N''(j\delta,j\delta)=2\alpha(D\delta F)^2+\dots>0$ contradicts (a).
- **No monotone quantity** and **no maximum principle** with such an $N$. A maximum principle is also impossible
  for any $\Phi$ that varies at first order along $\delta$, in particular for $F$, $G$, $K$.
- **No transport identity** for $DF$, $DG$ or $D^2(KX)$: each vanishes on constant states and has a nonzero
  first-harmonic variation along $\delta$, contradicting (b). So "affine $KX$" cannot be recovered by transport.
- **Any linear equation for $F$, $G$ or $K$ obtained from the rows must be resonant.** By (d), at the circle of
  §1.3 with harmonic $n$ its characteristic polynomial vanishes at $\lambda=i\omega_n$, $\omega_n^2=2n^2$ (for
  $K_0=2$), or else its remainder does not vanish to second order. An equation that is resonant there admits
  that oscillation and gives no rigidity at first order.
  - The brief's form of $R_{20}$ shows this concretely ([gop.py](gop.py) → [gop.txt](gop.txt), exact). At the
    even circle $K=2$, $I=1/4$ the operator on $G$ is $\tfrac43(D^2-\tfrac18)$, of maximum-principle type and never
    resonant. The remaining terms $\tfrac d3F+\tfrac23Kp'+\dots$ have a nonzero first harmonic. By (d) no
    combination of the six rows removes them to second order.
- What is left for an identity: $N$ must vanish to second order along $\delta$ at every circle of §1.3, so its
  positivity there starts at order four. The rows are obstructed there at second order, at the harmonic $2n$. So
  $N$ behaves like the square of that obstruction. Its positivity would restate the nonvanishing of X312's
  $Y_*(e,N)$ on $Z(e,N)=0$ for all $n$. That is a resultant certificate. It is not a sign.
- Scope: the proposition covers identities that are $C^1$ in the constants on an open set. An identity designed
  for one fixed set of constants escapes the first step. Then $\mu^0$ is only orthogonal to
  $\partial_{K_0}R^c,\partial_{X_0}R^c$, a four-dimensional space of possible zero-mode quadratic invariants. I
  did not evaluate them.

## 2. Structure found on the way — exact

[frames.py](frames.py) → [frames.txt](frames.txt), [rawcols.py](rawcols.py) → [rawcols.txt](rawcols.txt).

- **One scalar test replaces the two invariants (V, no rows used).** Put $\xi=z/F$, $\eta=1/F$. Then
  $$
   \frac{4G}{F^2}=(1+D\xi)^2+(D\eta)^2 .
  $$
  Hence on every smooth periodic datum $\langle4G/F^2\rangle=1+\langle(D\xi)^2+(D\eta)^2\rangle\ge1$, with equality
  iff $\xi,\eta$ are constant, that is iff $k,\tau$ are constant. **Statement 13 is equivalent to
  $\langle4G/F^2\rangle\le1$ on periodic solutions.** By §1 no identity gives this inequality at second order.
  - Reason: $\omega=\xi+i\eta$ is the first metric in the half-plane chart in which the shear is
    $\omega\mapsto\omega+l$. $2\sqrt G$ is the hyperbolic speed of $\omega+l$ and $F=1/\eta$.
  - General $(h,b)$: $4G=\Lambda+(F^2-4bh)-P$ with $\Lambda=-\det DM\ge0$ and $P=\operatorname{tr}(\operatorname{adj}(DM)\,(L^\top M+ML))$.
    In the definite case $P=(F^2-4n^2)\,D\varphi/n$, where $\varphi$ is the polar angle of $(M_{11}-M_{22},2M_{12})$. So
    $\oint 4G/(F^2-4n^2)=\oint1+\oint\Lambda/(F^2-4n^2)-2\pi W/n$ with $W$ the winding number of $M$ around the round
    point. The winding term is what lets 22's conics move.
- **Half-plane form of the tilt and curvature equations.** $w=X+i/K$, $\zeta=p+iY$:
  $\;Dw=w^2-2i\,\mathrm{Im}(w)\,\zeta$. $w^2\partial_w$ is the parabolic Killing field of the shear and
  $F=|w|^2/\mathrm{Im}\,w$ its norm ($\omega=1/\bar w$).
- **Frame adapted to $F$.** $\zeta=u\,(A+iB)$ with $u=-i(z+i)/(z-i)$, $B=DF/(2F)$, $A=(Dz+F)/2-zB$, $G=A^2+B^2$.
  $A+zB=KXp+Y$ is X157's $Z_0$.
- **$R_{20}$ is a transport equation for the solved displacement coefficient.** With $f=c_1$ the raw second curl
  coefficient ($d_3=0$),
  $$
   R_{20}=c_0+Df-(2p+X)f,\qquad
   f=4G'+2XG+2Kp+\tfrac2KY'+\tfrac4Kp\,\tau-aXP+jF+(2e-1)z-2I^2X ,
  $$
  $a=F-2/K$. Since $2p+X=D\log K+3X$, the transport rate is $3X$, which is zero at even circles. By (b) this
  transport cannot be closed on $DF$ or $DG$.
- **$R_{20}$ in the chart $\omega$** ([chart.py](chart.py) → [chart.txt](chart.txt), exact). Put $\Omega=\omega+l$, so
  $\Omega'=1+D\omega$, and $m=\eta|\omega|^2=K/F^2$. Then $3R_{20}$ is a rational function of the 3-jet of $\omega$ with
  denominator $2\eta^4|\omega|^8$, and the constants enter only through
  $$
   3R_{20}=\dots-2P+I\Bigl(4-\frac{2|\Omega'|^2}{m}\Bigr)-\frac{2I^2\,\mathrm{Im}(\bar\omega\Omega')}{m}
      -\frac{2j\,\mathrm{Re}(\bar\omega\Omega')}{m}-\frac{e\,(2\,\mathrm{Re}(\bar\omega^2\Omega')+|\omega|^2)}{m} .
  $$
  The five coefficients are checked symbolically in the transcript. The constant-free part is $|\omega|^6$ times a
  polynomial with 61 terms in the 3-jet of $(\xi,\eta)$, over the same denominator. I found no shorter form for it.
  The chart makes the constants transparent but does not produce a closed equation for $|\Omega'|^2$.

## 3. Two rows are not rigid on a period — numerical (Galerkin residual $10^{-10}$, rows pointwise $2\cdot10^{-8}$)

**New periodic control.** $R_{20}=R_{32}=0$ has a one-parameter family of periodic solutions with nonconstant
$F,G$, bifurcating from the even circle $K=2$, $X=0$, $I=1/4$.

- Constants: $e=-3$, $j=H_{13}=H_{04}=P_1=0$, $A_1=4785/16$, $H_{22}=-2475/64$; $P$ is solved with the orbit
  ($P=-5/4$ at the circle). Linear frequency$^2$ $=2N$, $N=4$.
- [tworow_hb.py](tworow_hb.py) → [tworow_hb.txt](tworow_hb.txt): harmonic balance, 16 harmonics, Newton. Galerkin
  residuals $\le3\cdot10^{-11}$, rows on a finer grid $\le2\cdot10^{-8}$, Fourier tails $\le5\cdot10^{-14}$.
  At the largest amplitude $K\in[1.8006,2.2015]$, $F\in[0.4542,0.5554]$, $G\in[0.0447,0.1004]$, period $2.25159$.
  - Truncation check: 24 harmonics ([tworow_hb_M24.txt](tworow_hb_M24.txt), `HB_M=24`) give the same period and $P$
    to all 12 printed digits at all nine amplitudes.
  - Scalar test of §2 on the family: $\langle4G/F^2\rangle-1$ grows from $6.7\cdot10^{-5}$ ($a_1=0.004$) to $0.163$
    ($a_1=0.2$), close to quadratically in the amplitude, and equals $\langle(D\xi)^2+(D\eta)^2\rangle$ to $10^{-14}$.
- [tworow.py](tworow.py) → [tworow.txt](tworow.txt): independent reversible shooting at $K(0)=2.008$. Period
  $2.221491896$ against $2.221491914$ from harmonic balance at $a_1=0.008$, $P$ equal to $4\cdot10^{-9}$.
  Shooting fails beyond this amplitude (the orbit is strongly unstable). Its "spectral check" line is round-off
  noise from the $2\cdot10^{-9}$ closure defect and is not evidence.
- $R_{30}$ fails on every member for every $H_{40}$: $(R_{30}-12KH_{40})/K$ is not constant (spread $0.22$ to
  $13$). $H_{40}$ is the only constant of $R_{30}$ not already fixed.
- Linear level, exact ([symbol_rank.txt](symbol_rank.txt)): the $2\times2$ symbol of rows $20,32$ has degree 7 in the
  exponent, so first-order exponential solutions always exist. At the even sample they include a periodic pair
  (exponent $\pm0.661\,i$); at the helical sample they do not.

So with 13's nonperiodic witness: **periodicity plus $R_{20},R_{32}$ is not enough. $R_{30}$ or a quartic row must
enter any periodic argument.** These are solutions of two rows only, like 13's witness. They are not disks.

## 4. Definite case — same mechanism (exact reduction, then 40 to 80 digits)

Rows: the accepted $Q_2,C_{32},Q_3,C_{42},C_{43},Q_4$ of X151 `speed.raw(4)`, all pairs zero (particular degrees),
$B_{03}=0$, $j_2$ free. Here $F=n(1/K+K(1+\sigma^2))$.

- **Submersion.** The six constant-state rows have Jacobian of rank 6 in the profile constants: generically
  ([def_lin.py](def_lin.py) → [def_lin.txt](def_lin.txt), exact at a rational point) and at the base below
  ([def_rank.txt](def_rank.txt), singular values $2553,\dots,2.40$). $C_{43}$ vanishes on even constant states.
- **First-order solutions at an elliptical circle.** Base $K_0=4$, $\sigma=0$, $n=1$, $Y_0=-15/8$, even constants,
  sample $(b_{20},b_{02},I_2)=(1/3,-1/2,2/5)$. The solve has the V pattern: $Q_2\to\mathrm{pp}$ and the kernel;
  $C_{32},Q_3\to(c_{30},c_{12},j_2,I_4)$; the five remaining equations are linear in $(e_{40},e_{22},e_{04},\mathrm{pp2})$
  with one compatibility polynomial, of degree 8 in $N=w^2$ after removing spurious factors. It has four positive
  roots, $N=0.7386,\,1.0968,\,1.5572,\,8.8383$. At each, all six rows vanish at first order to $10^{-32}$ with
  $\delta K,\delta F,\delta G\ne0$. [def_lin2.py](def_lin2.py) → [def_lin2.txt](def_lin2.txt).
- Hence §1.2 applies verbatim: no second-order sign, monotone or maximum identity and no transport identity for
  $DF,DG$ in the definite case either.
- **They are obstructed at second order**, at the second harmonic, at all four roots ([second.txt](second.txt):
  augmented rank 3; smallest row-scaled singular values $0.16,\,0.53,\,0.89,\,3.7\cdot10^{-4}$; relative
  least-squares defects $0.20,\,0.54,\,0.74,\,1.7\cdot10^{-3}$). So they are not a new P5 family. This is consistent
  with 20–22.
- **Second sample, same pattern.** Base $K_0=9/4$, $(b_{20},b_{02},I_2)=(1/5,1/4,-1/3)$
  ([def_lin2_s2.txt](def_lin2_s2.txt), [second_s2.txt](second_s2.txt)): the compatibility polynomial has the same
  factor degrees and again four positive roots, $N=1.3868,\,1.6214,\,2.7471,\,10.918$. All six rows vanish at
  first order to $2\cdot10^{-33}$ and all four are obstructed at second order (defects $0.77,\,0.93,\,0.83,\,2.3\cdot10^{-3}$).
- The largest root is weakly obstructed in both samples (defect about $2\cdot10^{-3}$, and the two unknown columns
  are nearly parallel there: second singular value $0.012$ and $0.043$). The value is resolved: a finite-difference
  step of $10^{-9}$ instead of $10^{-12}$ reproduces all eight defects to eight digits
  ([second_step.txt](second_step.txt)). I did not find out why it is small. The kernel ratio $B/c\approx-7$ is not
  extreme there.
- At a *round* circle ($K_0=1$, $\sigma=0$) $G_0=0$ and $F$ is at its minimum $2n$, so $\delta F=\delta G=0$ for
  every first-order perturbation. 22's conics bifurcate there. The obstruction above sits at elliptical circles.
- **27:** not reached. With an active pair the rows carry the clock and are not autonomous. The particular
  solutions above are its zero-amplitude limit, so an identity uniform down to zero amplitude would meet the same
  obstruction (heuristic).

## 5. What this says about the problem (heuristic unless marked)

- Rigidity of the six rows is that of an overdetermined system (six equations, two unknown functions, constants
  entering as a submersion). It is not the positivity of an energy.
- **Exact at two samples** ([symbol_rank.py](symbol_rank.py) → [symbol_rank.txt](symbol_rank.txt)): at an even circle
  and at a helical constant state with all odd constants on, both with $H_{40}>0$, the fifteen $2\times2$ minors of
  the linearized six-row operator have gcd 1 in $\mathbb Q[\lambda]$. So the linearized operator has a polynomial
  left inverse there: the linearized rows force $\delta=0$ on any interval, without periodicity. This is an open
  condition, so it holds for generic constants. Near a generic circle rigidity is linear algebra.
- On a thin set of constants (§1.3) the linearization has a periodic kernel and rigidity is a second-order
  obstruction at a nonzero harmonic.
- $F$ and $G$ are the right *end* variables (X312, ACCEPTED) but there is no identity that drives the flow to
  them. They vary at first order on first-order solutions of all six rows.
- A fresh periodic proof would have to contain X312's resonance certificates for every $n$ as special cases.

## 6. Consumers and cost

No statement module is shortened. 13 (136,217 s), 20 (73,773 s), 21, 22 and 27 keep their present proofs.
Periodic data are available only to the top theorem and 13; 20–22 are local statements and would not be served
by a periodic argument even if one existed. X312's local periodic rigidity (vcircle §4) remains the only periodic
shortcut, and it is local in the data.

## 7. Failed or unfinished, with scope

- Shooting continuation of the two-row family beyond $K(0)=2.008$: failed (instability). Harmonic balance replaced it.
- Regrouping $R_{20}$ in $F,G$ or in the frame adapted to $F$ closes nothing. §1 explains why.
- Not done: the zero-mode quadratic invariants for one fixed set of constants (§1.4, scope).
- The definite samples are two bases, each with one choice of $(b_{20},b_{02},I_2)$. Nothing is claimed for other
  values, and nothing for a round base ($K_0=1$) or a helical one ($\sigma\ne0$).
- The weak second-order obstruction at the largest definite root (§4) is unexplained.
- The chart form of $R_{20}$ (§2) did not give a closed equation for $|\Omega'|^2=4G/F^2$.
- No runs pending. No cluster requests.

## 8. Next steps I would take

1. If a periodic argument for 13 is still wanted, aim it at the single inequality $\langle4G/F^2\rangle\le1$ of §2
   and accept that it is a resonance count. Look for a uniform proof of $Y_*\ne0$ on $Z=0$ in the chart
   $(\xi,\eta)$ instead of resultants (open-ended).
2. Evaluate the four fixed-constant zero-mode quadratic forms on the solutions of §1.3 (1 h, workstation;
   `zeromode.py` already pickles the period means). A definite one would be a cheap extra local obstruction. It
   would not be an identity.
3. Use the left inverse of §5 as a cheap *local* statement: for constants off an explicit resultant locus, any
   solution of the six rows that is $C^m$-close to a constant state on an interval is constant (needs the
   nonlinear step, about half a day).
