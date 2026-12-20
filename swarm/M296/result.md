# M296 result · constancy of $F,G$ on a period

**Answer to the brief's question: no, not by an identity of the kind asked for.** A period-integral (sign) identity, a
monotone quantity or a periodic transport identity that forces $DF=DG=0$ from the rows cannot exist at the order
at which such identities are normally positive. The reason is structural and short (§1). It holds in V and, with
the same mechanism, in the definite case (§4). Two rows alone are not even rigid on a period (§3, new control).

All evidence here is internal (this lane's own scripts and proofs). Nothing is refereed.

Notation: gauge V, $K=k^2$, $X=-s$, $p=D\log k+X$, $Y=\tau-I+1/K$, $F=1/K+KX^2$, $G=p^2+Y^2$, $z=KX$. A *constant
state* is $p=X_0$, $Y=(1/K_0-K_0X_0^2)/2$ with all higher jets zero. Rows: X312's flat-metric recurrence
(`metric.rankone("V")`), $d_3=H_{31}=0$.

## 1. Why there is no sign, monotone or transport identity (V)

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
nonconstant periodic solution of the six rows linearized there, constants fixed.

**(a) Sign and monotone identities.** Suppose $\mu_{i,a}$ (finitely many), $\Phi$, $N$ are $C^2$ functions of finite
jets of $(K,X)$ and of the constants, defined near $(s_*,c_*)$, with
$$
 \sum_{i,a}\mu_{i,a}\,D^aR_i=D\Phi+N \quad\text{identically on jets},\qquad N\ge0 .
$$
Then $N$ and $dN$ vanish at the constant solution and the Hessian of $N$ there annihilates the jet of $\delta$ at
every point: $N''(j\delta(l),j\delta(l))=0$ for all $l$.

**(b) Transport identities.** Suppose $\Psi,c,\mu_{i,a}$ are $C^1$ with $D\Psi-c\,\Psi=\sum\mu_{i,a}D^aR_i$
identically, $\Psi=0$ on constant states, and $\delta$ is a single harmonic. Then $d\Psi(j\delta)\equiv0$.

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

*Proof of (b).* At first order in $\epsilon$ the right side vanishes ($\mu^0$ is constant, $R_i^1=0$) and
$\Psi^0=0$, so $D\Psi^1=c^0\Psi^1$ with $\Psi^1=d\Psi(j\delta)$ a periodic single harmonic and $c^0$ a real
constant. If $c^0\ne0$ a periodic solution is zero. If $c^0=0$ it is constant, hence zero. ∎

The same proof applies to any sub-collection of rows with its own first-order solutions.

### 1.3 The first-order solutions exist — exact reduction, then 40 digits

X312 [vcircle §2](../X312/vcircle.md) (CLAIM) gives, for each $n\ge2$, constants with $H_{40}>0$ and a nonconstant
$n$-th harmonic solving the linearization of all six rows at the even circle $K=2$, $X=\tau=0$, $I=1/4$.
I re-derived this with separate linearization code (same row generator): [sixrow_lin.py](sixrow_lin.py) →
[sixrow_lin.txt](sixrow_lin.txt).

- Base solve, kernel $(b,c)=(8N(e-N-2),\,-(7N+e-4)/2)$ and the compatibility polynomial $Z(e,N)$ (leading
  $26336N^7$) agree with X312.
- $n=2$: $e=-0.676405\ldots$, $H_{40}=0.2282>0$, $P=-0.669$. $n=3$: $e=-7.88529\ldots$, $H_{40}=1.2003$.
  All six first-harmonic coefficients vanish to $10^{-34}$.
- On these solutions $\delta K\ne0$, so $\delta F=-\delta K/K_0^2\ne0$ at first order.

### 1.4 Consequences

- **No sign identity at second order.** $N$ cannot be $\alpha(DF)^2+\beta(DG)^2+\gamma(DK)^2+\dots$ with positive
  weights, nor any density whose Hessian at circles is definite on nonconstant jets. On the circles of §1.3,
  $N''(j\delta,j\delta)=2\alpha(D\delta F)^2+\dots>0$ contradicts (a).
- **No monotone quantity** $D\Phi=N\ge0$ modulo the rows, for the same $N$.
- **No transport identity** for $DF$, $DG$ or $D^2(KX)$: each vanishes on constant states and has a nonzero
  first-harmonic variation along $\delta$, contradicting (b). So "affine $KX$" cannot be recovered by transport.
- What is left for an identity: $N$ must vanish to second order along $\delta$ at every circle of §1.3, so its
  positivity there starts at order four. At those circles the six rows are obstructed only at second order, at
  the harmonic $2n$ (vcircle §3). So $N$ behaves there like the square of that obstruction. Its positivity would
  restate the nonvanishing of X312's $Y_*(e,N)$ on $Z(e,N)=0$ for all $n$. That is a resultant certificate. It is not a sign.
- Scope: (a) covers identities that are $C^1$ in the constants on an open set. An identity designed for one fixed
  set of constants escapes the first step. Then $\mu^0$ is only orthogonal to $\partial_{K_0}R^c,\partial_{X_0}R^c$,
  a four-dimensional space of possible zero-mode quadratic invariants. I did not evaluate them. Pointwise
  maximum-principle arguments are also not covered: there $\mu_{i,a}^0$, $a\ge1$, need not vanish.

## 2. Structure found on the way — exact

[frames.py](frames.py) → [frames.txt](frames.txt), [rawcols.py](rawcols.py) → [rawcols.txt](rawcols.txt).

- **Half-plane form.** $w=X+i/K$, $\zeta=p+iY$: $\;Dw=w^2-2i\,\mathrm{Im}(w)\,\zeta$. $w^2\partial_w$ is the
  parabolic Killing field of the shear, $F=|w|^2/\mathrm{Im}\,w$ is its hyperbolic norm, $2\sqrt G$ is the speed of
  $w$ relative to its flow. Constant $F,G$ means motion along a horocycle at constant relative speed.
- **Frame adapted to $F$.** $\zeta=u\,(A+iB)$ with $u=-i(z+i)/(z-i)$, $B=DF/(2F)$, $A=(Dz+F)/2-zB$, $G=A^2+B^2$.
  $A+zB=KXp+Y$ is X157's $Z_0$. The strain of the symmetry field itself is
  $\Lambda=(Dz)^2-DK\,DF=4G-4FA+F^2$; rigidity is $\Lambda=0$.
- **$R_{20}$ is a transport equation for the solved displacement coefficient.** With $f=c_1$ the raw second curl
  coefficient ($d_3=0$),
  $$
   R_{20}=c_0+Df-(2p+X)f,\qquad
   f=4G'+2XG+2Kp+\tfrac2KY'+\tfrac4Kp\,\tau-aXP+jF+(2e-1)z-2I^2X ,
  $$
  $a=F-2/K$. Since $2p+X=D\log K+3X$, the transport rate is $3X$, which is zero at even circles. By (b) this
  transport cannot be closed on $DF$ or $DG$.

## 3. Two rows are not rigid on a period — numerical, to $10^{-9}$

**New periodic control.** $R_{20}=R_{32}=0$ has a one-parameter family of periodic solutions with nonconstant
$F,G$, bifurcating from the even circle $K=2$, $X=0$, $I=1/4$.

- Constants: $e=-3$, $j=H_{13}=H_{04}=P_1=0$, $A_1=4785/16$, $H_{22}=-2475/64$; $P$ is solved with the orbit
  ($P=-5/4$ at the circle). Linear frequency$^2$ $=2N$, $N=4$.
- [tworow_hb.py](tworow_hb.py) → [tworow_hb.txt](tworow_hb.txt): harmonic balance, 16 harmonics, Newton. Galerkin
  residuals $\le3\cdot10^{-11}$, rows on a finer grid $\le2\cdot10^{-8}$, Fourier tails $\le5\cdot10^{-14}$.
  At the largest amplitude $K\in[1.8006,2.2015]$, $F\in[0.4542,0.5554]$, $G\in[0.0447,0.1004]$, period $2.25159$.
- [tworow.py](tworow.py) → [tworow.txt](tworow.txt): independent reversible shooting at $K(0)=2.008$. Period
  $2.221491896$ against $2.221491914$ from harmonic balance at $a_1=0.008$, $P$ equal to $4\cdot10^{-9}$.
  Shooting fails beyond this amplitude (the orbit is strongly unstable). Its "spectral check" line is round-off
  noise from the $2\cdot10^{-9}$ closure defect and is not evidence.
- $R_{30}$ fails on every member for every $H_{40}$: $(R_{30}-12KH_{40})/K$ is not constant (spread $0.22$ to
  $13$). $H_{40}$ is the only constant of $R_{30}$ not already fixed.

So with 13's nonperiodic witness: **periodicity plus $R_{20},R_{32}$ is not enough. $R_{30}$ or a quartic row must
enter any periodic argument.** These are solutions of two rows only, like 13's witness. They are not disks.

## 4. Definite case — same mechanism (exact reduction, then 40 digits)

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
- Hence §1.2 applies verbatim: no second-order sign or monotone identity and no transport identity for $DF,DG$ in
  the definite case either.
- At a *round* circle ($K_0=1$, $\sigma=0$) $G_0=0$ and $F$ is at its minimum $2n$, so $\delta F=\delta G=0$ for
  every first-order perturbation. 22's conics bifurcate there. The obstruction above sits at elliptical circles.
- **27:** not reached. With an active pair the rows carry the clock and are not autonomous. The particular
  solutions above are its zero-amplitude limit, so an identity uniform down to zero amplitude would meet the same
  obstruction (heuristic).

## 5. What this says about the problem (heuristic unless marked)

- Rigidity of the six rows is that of an overdetermined system (six equations, two unknown functions, constants
  entering as a submersion). It is not the positivity of an energy. At generic constants the linearized rows are
  injective at every real frequency, so rigidity near a circle is linear algebra. At the special constants of
  §1.3 it is a higher-order obstruction at a nonzero harmonic.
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
- A first-order "first-variation" reading of the question was already known to fail (brief). The new part is the
  second-order statement, its transport analogue and the definite case.
- Not done: the zero-mode quadratic invariants for one fixed set of constants (§1.4, scope); the maximum-principle
  loophole; a complex-frequency rank statement for the linearized rows at generic constants.
- No runs pending. No cluster requests.

## 8. Next steps I would take

1. Evaluate the four fixed-constant zero-mode quadratic forms on the solutions of §1.3 (1 h, workstation,
   `zeromode.py` already computes the period means). A definite one would be a cheap extra local obstruction. It would not be an identity.
2. Second-order continuation in the definite case at the elliptical circles of §4, to see whether the six definite
   rows are obstructed at order two as in V (2–3 h). If not, there would be a new periodic P5 control off the conics.
3. If a periodic argument is still wanted for 13: accept that it is a resonance count, and look for a uniform
   proof of $Y_*\ne0$ on $Z=0$ through the half-plane form of §2 instead of resultants.
