# The unbounded angular coordinates at large energy

X140, R21. CLAIM pending review. We finish the three-dimensional case of
[energy.md](energy.md). Here $X,Y$ both have positive degree $t$ in
$1/e$. Passing to complex coordinates is useful because $X^2+Y^2=R$
is bounded. All inputs below are the scaled necessary equations (41).
The use of three possible leading shapes follows the idea of X62, but
the forcing terms and the comparison after those shapes are different.

## 1. Complex equations

By conjugating the place if necessary choose $Z=iY\sim X$. From now on
in this file set
$$
 r=R=1-v/4,\qquad F=vZ/2,\qquad N=X-e l v/2,\quad
 T=i s,\quad H=i h,\quad A=i A_*,\quad C=C_*.
$$
In particular $F$ here is **not** the squared field strength, and $H$
is not the invariant $H_*$ in (41). Put
$$
 J=2+HT,\qquad K=H_*-A=J-A+e l v^2(X-e l)/(4r).
$$
Use a dot for $\partial/(-vN/2)$, which differentiates $r$ to one.
This derivative preserves degree bounds, acting on a coefficient at the
leading degree by ordinary $d/dr$ at fixed $m$. Indeed
$$
 \dot e=e^2l/N,\qquad \dot m=(4i e^2 Z/v^2-2e\alpha/v)/N .
$$
In particular the action on coefficients is independent of the choice
between $m$ and $\zeta=m-i e^2/v$ as the other coordinate. The exact equations
needed are
$$
 \begin{aligned}
 T&=rH+F,\quad X^2-Z^2=r,\quad Z=2F/v,\\
 \dot F&=-H-e l[vH/2+F(v/(4r)-2)]/N,\\
 \dot T&=[-2A/v+e l(3T-6Z)+6i b e^3 X/v]/N,\qquad
 \dot H=(\dot T-\dot F-H)/r,\\
 R_A&=-e^2 b\alpha v Z+i e^3[v(c-dm-gm^2/2)-br/2]-i e^7 g/(2v),\\
 \dot A&=4e l A/N-2R_A/(vN),\qquad
 \dot C=e l C/N+3b e^2 n'/(2vN),\\
 \dot{(K/v)}&=2e l K/(vN)+4(Z-X)A/(v^2 N)+2R_A/(v^2 N)
                                  +2e B_*/N-2C/N .
 \end{aligned}                                                       \tag{46}
$$
For the last line, subtract the equation for $A$ from that for $H_*$
given by $C$ in (41), then differentiate $K/v$. In this chart
$$
 \begin{aligned}
 B_*&=-P(m)+(d+gm)e^4/(2v^2)
       +b[-13m/8+2mr/v+2m D_x/v-2i e^2 D_z/v^2+3\alpha e X/v],\\
 D_x&=(H-2Z)Z-v/4+e l v X/(2r),\qquad
 D_z=(H-2Z)X+ e l v Z/(2r).
 \end{aligned}
$$

## 2. Only three possible leading shapes

Write $F\sim f(r)e^{-t}$ with dependence on $m$ suppressed, and use
subscripts for coefficients at **degrees** in $1/e$. The first two lines
of (46) give $\deg H,\deg T\le t$. Next $\deg A,\deg K\le2t$ and
$\deg C\le3t$. At those degrees (primes denote $d/dr$ on coefficients)
$$
 H_t=-f',\quad T_t=f-rf',\quad A_{2t}=r f f'',\quad
 K_{2t}=-f^2(r f'/f)',\qquad
 A_{2t}'=C_{3t}'=0,\qquad (K_{2t}/v)'=-v C_{3t}/f .
$$
Here $n'=O(1+e F)$ and $B_*=O(F^2)$. Thus $f$ is affine or a constant
times $\sqrt r$ by the algebraic leading-power argument in §2 of
[constant_energy.md](constant_energy.md) for $r f f''$ constant. In
both cases $K_{2t}$ is constant. A nonzero value would give a double
pole at $v=0$ on the left, impossible on the right even if $f$ vanishes
there. Thus $K_{2t}=C_{3t}=0$ and
$$
                  f=c_* r^\lambda,\qquad
       \lambda\in\{0,1,1/2\},\quad c_*\ne0.                       \tag{47}
$$
The constant $c_*$ is allowed to be algebraic in $m$.

## 3. Square-root shape

Suppose $\lambda=1/2$. Put
$$
 U=F(H+F/(2r)),\qquad V=A+F^2/(4r).
$$
Both have degree below $2t$. Set
$j=\max(\deg U,\deg V,\deg C-t,0,t-1)<2t$,
$\nu=1$ if $j=0$ and zero otherwise, and $\kappa=c_*$ if $j=t-1$
and zero otherwise. All ties are included. With $Q=C_{j+t}$, (46) gives
$$
 \begin{aligned}
       Q'&=0,\qquad V_j'=-U_j/(2r),\\
       U_j'&=-V_j/r-\nu v^2/(32r)+\kappa l\sqrt r(r^{-2}-7/r),\\
 \left[\frac{2\nu-V_j}{v}+\kappa l\left(\frac1{2\sqrt r}
                  +\frac{4\sqrt r}{v}\right)\right]'
       &=\nu/8-v Q/(c_*\sqrt r).
 \end{aligned}                                                       \tag{48}
$$
For the expansion use $X=Z+r/(2Z)+O(Z^{-3})$,
$Z/N=1-r/(2Z^2)+e l v/(2Z)+$ terms of strictly lower degree than the
larger correction. Indeed
$$
 \dot F=F/(2r)-U/F+e l(2F-vU/(2F))/N.
$$
In $\dot V$ the terms $-e l F^2/(rN)$ and $e l F^2/(rN)$ cancel.
In $\dot U=(T/r)\dot F+F\dot H-F^2/(2r^2)$ the norm correction is
$F^2(Z/N-1)/(4r^2)$. The net coefficient of $e l F$ is
$v^2/(16r^2)+(v/4-6)/r=r^{-2}-7/r$.
Finally $K=2+rU^2/F^2-V+e l v^2(X-e l)/(4r)$, and at degree $j$
the term with $Z-X$ in (46) contributes $\nu/8$. The term with $B_*$
contributes $-4\kappa l(\sqrt r/v)'$. These give (48).

It follows that
$$
  2r^2 V_j''+2r V_j'-V_j=\nu v^2/32-\kappa l(r^{-1/2}-7r^{1/2}).
$$
The homogeneous exponents $\pm1/\sqrt2$ exclude a nonzero algebraic
kernel at zero. Hence
$$
 V_j=\nu(-1/2-r+r^2/14)+2\kappa l(r^{-1/2}-7 r^{1/2}).
$$
In the last equation of (48) separate the rational and odd-in-$\sqrt r$
parts. A double pole at $r=1$ on the left has to vanish in each part
separately. The numerators over $v$ there have values $24\nu/7$ and
$16\kappa l$ at $\sqrt r=1$. Thus $\nu=\kappa=0$, using $l=bm\ne0$.
Then $U_j,V_j,Q$ vanish as well, contradicting the choice of $j$.

## 4. The affine shapes

Let $\lambda=0$ or $1$. Here $\deg J,\deg A<2t$. There is a useful
regular expansion for arbitrary $t>0$. It removes terms proportional
to $F$, and in one case all terms constant in $F$, before taking a
leading coefficient. This avoids assuming that powers of $e$ and $1/F$
are ordered in any particular way.

### Trial values

Take $\zeta=m-i e^2/v$. In particular $\dot\zeta=O(1/F)$ for fixed $e$,
since $Z/N\to1$. Solve $H(rH+F)=J-2$ on the branch
$$
 H=-\lambda F/r+(1-2\lambda)(J-2)/F+O((J-2)^2/F^3).               \tag{49}
$$
The square root determining $X$ has the branch $X\sim Z$. Use
$$
 \begin{aligned}
 A^{\rm tr}&=a_\lambda e b\zeta F+A^0,\qquad
 J^{\rm tr}=j_\lambda e b\zeta F-i b e^3 F/(2r)+J^0,\\
 (a_0,j_0)&=(-8,-10-2/r),\qquad (a_1,j_1)=(0,6-10/r).
 \end{aligned}                                                       \tag{50}
$$
For $\lambda=1$ use $A^0=J^0=0$. For $\lambda=0$ take
$$
 \begin{aligned}
 A^0={}& e^2[-6\alpha b r-2\alpha b+96b^2\zeta^2 r-48b^2\zeta^2]
                   -12i b^2 e^4\zeta,\\
 4r J^0={}&e^2[-16\alpha b r^2-16\alpha b r+
                       b^2\zeta^2(208r^2-32r+16)]
                +i b^2 e^4\zeta(-56r+8)-b^2 e^6.
 \end{aligned}                                                       \tag{51}
$$
The reason for these trial values is the following residual calculation.
The verification uses only expansion of explicit expressions. For
$A,J,K/v$, subtract from the right sides of (46) the derivatives of
the trial values, using $\dot J=H\dot T+T\dot H$ as the second right
side. For the third use $K^{\rm tr}=J^{\rm tr}-A^{\rm tr}+
e l v^2(X-e l)/(4r)$ and omit $-2C/N$ on the right. All motions in these
three differences use the trial values, including in $\dot F$.
Call these differences $S_A,S_J,S_K$. At fixed $e$ they have no
powers above $F^1$ by (46),(49),(50). At $e=0$ the trial $A,J$ vanish,
$\dot F=-H$ and all three differences vanish identically. The series
therefore have a factor $e$. Their coefficients are regular in $e$ near
zero, by (49) and $1/N\sim1/Z$.

For both shapes every coefficient of $F^1$ vanishes. For shape zero
the coefficient of $F^0$ also vanishes identically. For shape one it
starts with $e^2 D_1$, with $D_1$ the following vector (in $A,J,K$ order).
Here and in the next display one can replace $\zeta$ by $m$ in leading
coefficients.
$$
 D_1=\left(
 2\alpha b,\quad
 \frac{2b[3\alpha r^2-5\alpha r+b m^2(26r^2-8r-50)]}{r^2},\quad
 \frac{b[-2\alpha r+b m^2(8r-17)]}{r^2}
 \right).
$$
For both cases let $I_\lambda$ be the coefficient of $e/F$ divided
by $r^\lambda$. With $P=P(m)$ these are
$$
 \begin{aligned}
 I_0={}&\left(16l,\quad
       \frac{4l(3r^2+4r-3)}r,\quad
       \frac{8P(r-1)+l(29r-13)}2\right),\\
 I_1={}&\left(0,\quad
       -\frac{4l(3r^3-10r^2+9r+6)}{r^2},\quad
       \frac{(r-1)(8Pr+19lr+6l)}{2r^2}\right).
 \end{aligned}                                                       \tag{52}
$$

**Details for checking the calculation.** For the $F$ and $F^0$ terms
before (51), retain
$$
 H=-\lambda F/r+(1-2\lambda)(J^{\rm tr}/F)+O(F^{-1}),\quad
 X=Z+O(F^{-1}),\quad 1/N=(1+e l v/(2Z))/Z+O(F^{-3}).
$$
In $\dot H$ use
$r\dot H=\dot T+e l[vH/2+F(v/(4r)-2)]/N$ before truncating. For
$\dot F$ keep through $F^0$, and for $\dot e,\dot\zeta,\dot T,\dot H$
through $F^{-1}$. In $B_*$ only terms of order $F$ or above are needed
for these coefficients. Inserting (51) changes the $F^0$ coefficients
by subtracting
$$
         (A^0_r,\ J^0_r+A^0/r,\ [(J^0-A^0)/v]_r)
$$
at fixed $\zeta,e$, cancelling them. The shift $\zeta-m$ and the
additions of order $e^2$ and higher play no role in the coefficient of
$e/F$. To obtain it use $X=Z+r/(2Z)+O(Z^{-3})$ and keep the term $-2$
in $J-2$ in (49). In the product $H\dot T+T\dot H$ keep the derivatives
through $F^{-2}$ at order $e$. The exact scripts and outputs are listed
at the end.

### Leading residual system

Set $\widetilde A=A-A^{\rm tr}$ and $\widetilde J=J-J^{\rm tr}$. Put
$$
 j_0^*=-t-1,\qquad j_1^*=\max(-t-1,-2),\qquad
 j=\max(\deg\widetilde A,\deg\widetilde J,\deg C-t,j_\lambda^*)<2t.
$$
Write $a_*,q_*,c_0$ for the coefficients of $\widetilde A,\widetilde J,C$
at degrees $j,j,j+t$. By (46), $c_0$ is constant in $r$ because
$j+t\ge-1$ and $e^2 n'/N$ has degree at most $\max(-2-t,-3)$.
Let $\sigma=2\lambda-1$. At degree $j$ the three equations are
$$
       a_*'=s_A,\qquad q_*'=\sigma a_*/r+s_J,\qquad
                    [(q_*-a_*)/v]'=s_K,                             \tag{53}
$$
where
$$
  (s_A,s_J,s_K)= (0,0,-v c_0/(c_* r^\lambda))
       +{\bf1}_{j=-t-1}\,I_\lambda/c_*
       +{\bf1}_{\lambda=1,\ j=-2}\,D_1 .
$$
To justify the linearization, (49) gives
$H-H^{\rm tr}=O(\widetilde J/F)$, so the change of $\dot F$ multiplied by
a trial derivative in $F$ costs $O(e\widetilde J/F)$ or less. In $\dot A$
the change is $4e l\widetilde A/N$. In $\dot J$ the leading change is
$-2(H+T/r)\widetilde A/(vN)$, with coefficient tending to $\sigma/r$.
Terms from varying $H,T$ elsewhere are lower because $A,J=o(F^2)$.
In $K-K^{\rm tr}$ the difference is exactly $\widetilde J-\widetilde A$.
On the right of its equation the coefficients of these differences tend to
zero, including in $2e B_*/N$ where the dependence on $H$ is linear with
coefficient $O(e)$ after division by $N$. These estimates prove (53)
irrespective of intervening fractional powers.

### Compatibility and contradiction

For any right side in (53), use the third equation to write
$$
 q_* = a_*+\frac v4[v s_K+s_A-s_J-\sigma a_*/r].
$$
Differentiate this expression, replacing $a_*'$ by $s_A$, and equate
to the second right side. This determines $a_*$ uniquely, since its
coefficient in the difference is $\sigma(1-r)/r^2$. Take the derivative
of the resulting value of $a_*$ and subtract $s_A$. Call this linear
expression $\mathcal O$. It must vanish. The substitutions give
$$
 \begin{array}{c|cc}
  &\mathcal O(0,0,-v/r^\lambda)&\mathcal O(I_\lambda)\\ \hline
  0&-48r(3r-2)&-2r[24P(3r-2)+l(261r-98)]\\
  1&16(4r-1)&2[P(32r-8)+l(64r-13-12/r^2)] .
 \end{array}
$$
For $\lambda=1$ also $\mathcal O(D_1)=8b[-\alpha+4bm^2-8bm^2/r^2]$.

If $j>j_\lambda^*$ this forces $c_0=0$ and then $a_*=q_*=0$,
contradicting the choice of $j$. For $\lambda=0$ at equality the two
entries are linearly independent over the constants in $r$, since
$l\ne0$. For $\lambda=1$ at equality either single extra term has a
nonzero $r^{-2}$ coefficient. A tie occurs only at $t=1$. In that case
multiply the compatibility equation by $c_*$. Its $r^{-2}$ coefficient
forces $c_*=-3/(8bm)$. Modulo multiples of $4r-1$ the constant and
linear coefficients require $6 b m +8 b c_*(-\alpha+4bm^2)=0$, hence
$\alpha=2b m^2$, impossible since $m$ is independent. This excludes both
affine shapes and finishes the large-energy proof.

### Exact calculations in §4

Run each script by
`SW_THREADS=1 SW_TIMEOUT=45 swarm/sw run X140 swarm/X140/<script>.py`.
These checks are internal. The calculations of coefficients are finite
rational operations with $i^2=-1$.

* [affine.py](affine.py) and [affine_check.py](affine_check.py)
  ([expansion](affine.txt), [compatibility](affine_check.txt)) use the
  original $m$ and equal formal weights for $e,1/F$ for **coefficient
  extraction only**. In particular the terms marked 1 are (52).
  The cubic-order correction in (50) is immaterial for those terms.
* [affine_full.py](affine_full.py) uses $m$ in the script for $\zeta$
  and keeps the full dependence on $e$ in the $F,F^0$ coefficients.
  It verifies the vanishing of the former. Before (51) the latter
  involve only $e^2,e^4,e^6$, as in [its output](affine_full.txt).
* [affine_solve.py](affine_solve.py) computes (51), verifies all three
  cancellations at $F^0$, and computes the compatibility expressions above
  ([output](affine_solve.txt)).

## 5. Direct checks from (30),(31)

As a separate internal calculation, [high_audit.py](high_audit.py) works
directly in arclength with the rational coordinate $U_0=(X+Z)/2$,
$$
 X=U_0+r/(4U_0),\qquad Z=U_0-r/(4U_0),\qquad m=\zeta+i e^2/v.
$$
It constructs the motions from the **original** $x',y',m',S',a'$ equations
and checks them by back-substitution. It evaluates $C_{\rm calc}=e\mathcal B$
directly by (31), without using the $C$ line in (41). If
$R_1=D(A-A^{\rm tr})$ and $R_2=D(J-J^{\rm tr})$ at the trial point,
the three residuals in §4 multiplied by $Dr$ must be
$$
      R_1,\quad R_2,\quad (R_2-R_1)/v-v C_{\rm calc}/e .
$$
This follows since the extra term in $K-J+A$ is independent of $A,J$
at fixed $r,e,\zeta,F$. Thus we can check the trial cancellations without
expanding (46). As $Dr=-vN/(2e)$, the coefficients needed in these three
expressions go down to $U_0^0$. The script keeps the trial root (49)
through $U_0^{-3}$ and checks the quadratic back through $U_0^{-2}$.
The resulting root error $O(U_0^{-4})$ cannot enter the constant
coefficient. Indeed $C_{\rm calc},R_1,R_2$ before trial substitution have
total growth at most cubic when $U_0,H,A$ grow linearly. A root error in
one factor is multiplied by at most two powers. The comparison checks the
vanishing of the $F$ term, the entire $F^0$ term for shape zero and the
needed coefficients of $F^0$ for shape one, and the $e/F$ terms on both
shapes ([output](high_audit.txt)).

[square_audit.py](square_audit.py) uses the same raw arclength equations
to check (48) separately. It multiplies the derivative comparisons by $N$,
so $N\dot Q=-2e DQ/v$ for any expression $Q$.
For the last equation it compares $N\dot{(K/v)}+2 C_{\rm calc}$ to
$$
             N\left[1/8-4e l F(1/(2rv)+4/v^2)\right].
$$
It subtracts the corresponding leading formulas in §3 for $\dot U,\dot V$,
and checks that **each** remaining Laurent monomial has degree strictly
less than $j+t$ whenever $\max(0,t-1)\le j<2t$. Its variables U, Psmall,
Vsecond have weights $t,j-t,j$ respectively ([output](square_audit.txt)).
Replay with `SW_THREADS=1 SW_TIMEOUT=120 swarm/sw run X140 swarm/X140/high_audit.py`
and `SW_THREADS=1 SW_TIMEOUT=90 swarm/sw run X140 swarm/X140/square_audit.py`.
