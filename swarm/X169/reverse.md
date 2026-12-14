# The reverse stress match fails the mixed second harmonic

**CLAIM for review, with exact rational certificates.** This closes
the remaining order in [cubic.md](cubic.md) and [wave.md](wave.md)
for the unordered pair $\{1,3\}$. It is a scalar radial argument.
The conditions arise when the inner line is $D_3$, outer $D_1$,
and the normalized stress comparison of cubic §1 is valid.
Both the signed cubic stress and the positive mixed quadratic
test are necessary. The latter must allow the possibility that
a $D_2$ mode contributes at the same scale.

## 1. Statement and the alternatives to test

Use the notation of cubic §§1–3 and the slope assumptions of
[pair.md](pair.md), nondecreasing $0\le\lambda\le.63$.
Shift $x=\log r$ so that $x_W=0,\ x_V=L$. Write $h,g$ for the
real regular nonzero displacements of modes 1 and 3, and
$$
         W=h'+3h,\qquad e=g'-3g,\qquad V=g'+15g .
$$
Thus $W(0)=V(L)=0$. The constant factor in $r^{-2}$ from the
origin of $x$ can be removed from all the second-order equations
by scaling the second unknowns. Use $r=e^x$ in the comparison.
Suppose that the signed stress comparison holds,
$\mathcal S(0)=\mathcal S(L)$ in cubic (3). As already proved
there $L>4$, $V(0)\ne0$ and there is another zero $Z$ of $V$
strictly in $(0,L)$, with $L-Z>4$.

A mixed test for $(p,3)$, $p=1,2$, means the regular solution
of [mixed (2)](mixed.md) with both strength values zero at
$0,L$, for the indicated nonzero first modes. For $p=2$ the
mode must have a regular Robin zero at each endpoint. Then the
following two alternatives are both impossible:

* the mixed test for $(1,3)$,
* existence of this nonzero $D_2$ first mode and the mixed test
  for $(2,3)$.

In particular cancellation at $D_1+D_3$ by a square of $D_2$
does not rescue the stress match. If such a square enters, the
second test in the list has only the indicated mixed source.

To see how to apply this in [wave §5](wave.md), the positive
indices $D_1,D_2,D_3$ have coordinates $(1,0),(1/2,1/2),(0,1)$
in the basis $D_1,D_3$. Divide as there by the two amplitude
powers. At the half-integer point the only possible contribution
is its own homogeneous first mode, by the no-cancellation rule
of wave §3. If absent, $D_1+D_3$ has just the first mixed source.
If present, $D_2+D_3$ has just the second. These statements
follow also by induction on the sum of the two coordinates,
which is the time index in this quadrant. All coefficients at
time two used here lie off both target lines, and positive
first-mode products give the same strengths in true angles.
The first modes can have arbitrary complex amplitudes.
Divide by their nonzero product and take real parts, giving
the stated real mixed problem. Under the branch assumptions of
polygon.md the identical reasoning uses the positive edge of
the polygon and the orders $k_1,k_3$. A $D_2$ mode can enter
there only at $2k_2=k_1+k_3$. If absent at that order, use the
first test. This application does not assume that expansions in
the parameter imply the normalized waveform condition of wave.md.

## 2. What equality of the two stresses implies

Use $y=(d,W)^t$, $d=h'-h$, and the notation of cubic (2),(3).
Let $w=\exp(-\int_0^x\nu)$. From cubic (2),(4),
$$
                 0<w(L)B(L)<\tfrac12 A(0) .                       \tag{1}
$$
For the upper bound, the maximum of $|W+d|,|d|$ is at most
$e^x |d(0)|$ for $x\ge0$ by the two equations at the end of
[radial §2](radial.md) (the signed diagonal plus absolute
off-diagonal is at most one). Thus
$\mathcal J(x)\le\mathcal J(0)+.3e^{2x}m_0(0)d(0)^2$.
Integrating the equation for $\eta$ in cubic (2) using
$\eta(0)=0,\ \nu\ge2.97$ gives
$$
 w(L)B(L)\le
 \frac{5\mathcal J(0)}{2.97}+
 \left(\frac{1.5}{.97}+14e^{-.97L}\right)m_0(0)d(0)^2 .
$$
Here $|W(W+5d)|\le14e^{2x}d(0)^2$. The desired comparison uses
$L>4$ and $\mathcal J(0)>1.8m_0(0)d(0)^2$.
Positivity is cubic §5.

From $\nu-(\log\mathcal L)'=1+\mu-J'/J$ and $\mu\le0$,
using $1/(2+.63)\le J/(\rho r^2)\le1/2$ by integration
of the slope bounds, stress equality yields
$$
                 |V(0)|\le32 e^{-\int_0^L(1+\lambda)} |g(L)| .     \tag{2}
$$
Indeed the constant needed is at most $48\cdot.5\cdot1.315$.

For $m>0$ use the norm $(g'^2+mg^2)^{1/2}$ here. Its upper
logarithmic growth rate is bounded by
$$
          \frac{-\lambda+
            \sqrt{\lambda^2+(9+m-15\lambda)^2/m}}2
$$
by the differential equation. The following upper bounds hold
when $\lambda$ lies between the indicated lower endpoint and
$.63$, by squaring and checking both endpoints.

| lower endpoint | $m$ | growth at most |
|---:|---:|---:|
| .34 | 3.9 | 1.82 |
| .43 | 2.55 | 1.40 |
| .57 | .45 | .45 |
| .606 | .45 | .104 |

As $\lambda$ increases, the switches in $m$ only decrease
the norm. At $L$ the norm bounds $15|g(L)|$.
We obtain two cases.

**Low case, $\lambda(0)\le.606$.** The regular solution has
$-.3\le g'/g\le3$ up to zero by the forward Riccati barriers
of cubic §3. Thus the largest initial norm above is at most
$.25|V(0)|$. The last interval $[Z,L]$ has slope above $.606$
and length greater than four. The net growth after subtracting
$1+\lambda$ there is below $-1.5$. Where $\lambda\ge.43$
the net growth is nonpositive, and where $\lambda\ge.57$ it
is at most $-1.12$. By the $V$ zero at $Z$ the last four units
before $Z$ have slope above $.57$, by cubic §3. In particular
if $\lambda(0)<.43$ then $Z>4$. If the portion below $.43$
in $[0,L]$ has length at most 16, (2) would give
$$
     1\le\frac{32}{15}\cdot.25
                  \exp(.48\cdot16-1.12\cdot4-1.5\cdot4)<1 .
$$
If there is no such portion just use the final four units.
Therefore $L>24$ and
$$
                        .34<\lambda\le.43\quad(0\le x\le16).       \tag{3}
$$
Here the lower bound at zero follows from $W(0)=0$ as in
wide §3. No regular $D_2$ Robin zero is possible there by the
same forward barrier.

**High case, $\lambda(0)>.606$.** Use just the last norm in
the table. We obtain
$$
 |V(0)|\le(32/15)e^{-1.5L}(g'(0)^2+.45g(0)^2)^{1/2}.
$$
Since $L>4$ and the norm is at most $|V(0)|+16|g(0)|$, this
implies $|V(0)|<.09|g(0)|$, $|V(0)/e(0)|<.01$. Moreover
$$
     \lambda\ge.606\text{ on }[-2.4,0],\qquad
     \lambda\ge.57\text{ on }[-3.9,0].                            \tag{4}
$$
Indeed repeat the backward logarithmic derivative comparison of
cubic §3 starting with the upper value $-14.91$ instead of $-15$.
In the constant-$.63$ comparison the initial arctangent is still
above $1.52$ and the frequency below $.593$. The upper solution
is below $-.3$ at 2.4 and below $.4$ at 3.9. It stays above $-15$,
so the comparison at a possible contact is valid even if the
initial actual value is slightly below $-15$ (the backward
derivative is positive there). The forward barriers for earlier
slopes give (4).


## 3. A trace relation for the mixed system

Use $d,W$ now for the first state of mode $p$, $p=1$ or $2$,
and $e,V$ for that of mode three. Normalize $d(0)=1,W(0)=0$.
Let
$$
 k=p+3,\quad C=k(k+4)/4,\quad B=C^2-k^2,\quad
 M=\begin{pmatrix}-C&1\\-B&C-\lambda\end{pmatrix},\quad
 Y=(de,dV,We,WV)^t .
$$
Here $B$ is a positive number, not the scalar in (1).
Write $S(\lambda)$ for the $2\times4$ matrix of
[T and U in mixed (2)](mixed.md), so the raw mixed state $b$
satisfies $b'=Mb+e^{-2x}S Y$ and its second component
vanishes at $0,L$. Define
$$
 D_i=\begin{pmatrix}-i&-\lambda\\i(i+1)&i-\lambda\end{pmatrix},
 \qquad K=D_p\otimes I+I\otimes D_3-2I .
$$
For an assigned constant $\lambda_*$ choose the constant
$2\times4$ matrix $P$ solving $S+MP-PK=0$ at that value.
The same expression at variable slope is $(\lambda-\lambda_*)Q$
for a constant $Q$. Thus
$$
     b_*:=b-e^{-2x}P Y,\qquad
     b_*'=M b_*+e^{-2x}(\lambda-\lambda_*)QY .                     \tag{5}
$$
All the particular matrices are computed by rational linear
algebra in [rev_bounds.py](rev_bounds.py) and [rev23.py](rev23.py).
The exact verifier [rev_cert.py](rev_cert.py) also compares
both forcing matrices symbolically to the original gradient
products of [mixed.py](mixed.py).

Let $z$ be the ratio of the first to the second component of
the regular homogeneous solution of $M$ used in mixed §2.
Use also the backward solution $\alpha(L)=0$ of the second
Riccati equation
$$
 z'=1-(2C-\lambda)z+Bz^2,\qquad
 \alpha'=-B+(2C-\lambda)\alpha-\alpha^2 .
$$
Throughout,
$$
     (C+k)^{-1}\le z\le z_*,\quad 0\le\alpha\le a_*,\qquad
      (z_*,a_*)=(.091,4.4),(.066,6.7)
$$
respectively by comparison at the endpoints, using the regular
limit for $z$ and the upper barrier for the displacement
logarithmic derivative as in wide §3.
Set $Z_*=b_{*,1}-z b_{*,2}$ and
$\Psi=b_{*,2}-\alpha b_{*,1}$. Use rows $P_i,Q_i$ of the matrices.
These two scalar equations give
$$
 \begin{split}
 Z_*(0)&=\int_{-\infty}^0
     e^{\int_0^x(C-2-Bz)}
       (\lambda-\lambda_*)(Q_1-zQ_2)Y\,dx,\\
 \Psi(0)&=(1-\alpha(0)z(0))[-P_2Y(0)]-\alpha(0)Z_*(0),\\
 \Psi(0)&=-e^{-\int_0^L(C+2-\lambda-\alpha)}P_2Y(L)\\
        &\hspace{5mm}-\int_0^L
           e^{-\int_0^x(C+2-\lambda-\alpha)}
              (\lambda-\lambda_*)(Q_2-\alpha Q_1)Y\,dx.            \tag{6}
 \end{split}
$$
The first follows from $Z_*'=(-C+Bz)Z_*+$ the projected forcing,
using regularity at the centre. The other two use vanishing
of the second component of $b$ at both endpoints and
$\Psi'=(C-\lambda-\alpha)\Psi+$ the other projected forcing.

## 4. Low case

It suffices to test $p=1$. Normalize $V(0)=1$ and put
$\lambda_*=.385$. On $x\le16$ the real $V$ is positive and
$r=-e/V$ lies in $[0,.10]$. Indeed $g'/g$ stays between
$1.37$ and 3 by the Riccati equation and $\lambda\le.43$
(the value at $1.37$ points upward). Also
$$
        r'=\lambda-(6-\lambda)r+12r^2,\qquad V'/V=3-\lambda-12r .
$$
In fact $\lambda>.34$ on $[-2.5,16]$. Before zero, use the
backward derivative of $h'/h$ from $-3$ with comparison
slope $.43$. The frequency is below $.494$ and the initial
arctangent above $1.38$, so at 2.5 the upper solution is
below $-.17$. The forward barrier of wide §3 gives the claim
and the comparison has no intervening pole. It follows that
$r\ge.056$ after $-2$ and $r\ge.066$ after $-1$. First compare
to $r'=.34-5.66r$ starting at $-2.5$ with zero, then to
$r'=.34-4.988r$ from $-2$ using the improved bound.
In particular $V'/V\ge1.37$ on the left and $V'/V\le1.87$
on $[0,16]$. Also $z\le.089$ through 16 by comparison at
slope $.43$. On $[0,16]$ we have $\alpha\ge4$, since the
backward derivative is at least $4\cdot.34$ on $[0,4]$
and the remaining length is more than eight.

The following rational tests are in [rev_bounds.py](rev_bounds.py)
with [exact log](rev_bounds.txt). The first two entries
of $P_2$ are respectively $>4.67$ and $<-.085$. In
$(Q_1-zQ_2)Y/V$ the coefficients of $d,W$ are both positive,
at most $1.30,1.08$ on the left. In $(Q_2-\alpha Q_1)Y/V$
their absolute values are at most $2.32,.60$ on $[0,16]$.
Separate affinity in $z$ or $\alpha$ and $r$ proves these
by the four corners. Entries of $P_2$ and $Q_2-\alpha Q_1$
on the full range of $\alpha$ are bounded by 10 directly
from the same matrices.

We bound $Z_*(0)$ in (6) using $s=-x$. For $s\le2.5$,
$d>0,W\le0$ by the same backward comparison (the logarithmic
derivative stays between $-3$ and $-.17$).
Writing $w_1=-W$, the backward system is
$d_s=d-\lambda w_1,\ (w_1)_s=2d-(1-\lambda)w_1$.
Thus $d\le e^s$, $w_1\le1.28 e^s$. The two terms in the
row above have opposite signs, so the absolute row applied
to $Y$ is at most $1.39e^s V$. For all $s$ the backward
norm $(d^2+.1 w_1^2)^{1/2}$ grows at rate at most $1.1$
by differentiating (check $\lambda=0,.43$). Thus
$|d|\le e^{1.1s}$ and $|w_1|\le1.2e^{1.1s}$ by the second
equation. Since $C-2-Bz\ge1.728$ and $V\le e^{-1.37s}$,
$$
 |Z_*(0)|\le \frac{.045\cdot1.39}{2.098}
       +\frac{.385\cdot2.60}{1.998}e^{-1.998\cdot2.5}<.034 .
$$
The middle line of (6) therefore gives
$$
           \Psi(0)>(1-4.4\cdot.089)(4.67\cdot.066+.085)
                              -4.4\cdot.034>.089 .
$$
But the last line through $x=16$ is bounded in absolute value
by
$$
    .045(2.32+2\cdot.60)/(8+2-.43-4.4-1-1.87)<.070 ,
$$
using $|d|\le e^x,\ |W|\le2e^x$ from §2. The rest, including
the terminal term, costs less than $.001$. Indeed the first
norm of the table gives $|e|+|V|\le4e^{1.82x}$ throughout,
and the remaining exponential decay rate is at least
$8+2-.63-4.4-1-1.82=2.15$. This contradicts (6).


## 5. High case, either mixed test

Now use (4), $e(0)=1$, and $\lambda_*=.618$.
We prove the bounds
$$
                 -Z_*(0)\le.15,\ .015                              \tag{7}
$$
respectively for $p=1,2$ by the exact certificates below.
The initial $-P_2Y(0)$ is less than $-3.05,-.83$ respectively,
by $|V(0)|<.01$ and the rational tests of rev_cert.py. Thus
the middle line of (6) gives
$$
 \Psi(0)\le
 \begin{cases}
    -(1-4.4\cdot.091)3.05+4.4\cdot.15<-1.16,&p=1,\\
    -(1-6.7\cdot.066).83+6.7\cdot.015<-.36,&p=2 .
 \end{cases}
$$

On $0\le x\le L$ the slope is now between $.606,.63$.
The last norm of the table is initially below $.85$ since
$g(0)=(V(0)-1)/18$, $g'(0)=1+3g(0)$.
Consequently $|g'|\le.85e^{.104x}$ and
$|g|\le(.057+.85x)e^{.104x}$ by integration. Thus
$$
           |e|+|V|\le(2.74+15.3 x)e^{.104x}.
$$
For $p=1$, $|d|+|W|\le3.8$ by the energy $\mathcal E$
in cubic §3, using (6) of that file and completion of
squares. For $p=2$ the same sum is at most 11. Indeed the
displacement $H$ has $H(0)=-1/10,H'(0)=.8$, and
$H^2+H'^2/(8\lambda-4)$ is nonincreasing since $8\lambda-4$
is positive and nondecreasing.

In the last line of (6) the absolute entries of
$Q_2-\alpha Q_1$ are at most $3.1,2$ respectively for the
two $p$, and the absolute entries of $P_2$ at most $4,2$,
by rev_cert.py. Thus the integral costs at most
$$
  .012\cdot 3.1\cdot3.8
       (2.74/4.86+15.3/4.86^2)<.18,\qquad
  .012\cdot 2\cdot11
       (2.74/5.8+15.3/5.8^2)<.25
$$
respectively, using $C+2-.63-a_*-.104>4.86,5.8$ in the two
cases. Each terminal term costs less than $.001$ since $L>4$.
This is incompatible with the middle line.

## 6. Rational certificate for the past bound (7)

Use $s=-x$ and state $X=(d,W,g,g')^t$ at $-s$. On the tail
$s\ge3.9$ multiply the first two entries by
$\exp(-r(s-3.9))$, last two by $\exp(r(s-3.9))$, with
$r=.21$ for $p=1$ and zero otherwise. Before the tail set
$r=0$. Thus in backward time $X_s=A X$ where
$$
 A=\operatorname{diag}\left(-D_p-r I,\
                 \begin{pmatrix}0&-1\\15\lambda-9&\lambda\end{pmatrix}
                         +r I\right) .
$$
The products in $Y$ are unaffected. Define a symmetric matrix
$F_0$ by the quadratic form
$$
 X^t F_0 X=-(\lambda-\lambda_*)(Q_1-z Q_2)Y,\qquad
                         \omega=C-2-Bz .
$$
To upper bound the first integral of (6) with sign reversed,
it suffices to find a continuous piecewise smooth symmetric
$H(s)$ with, on the actual states,
$$
     X^t(F_0+H'+HA+A^tH-\omega H)X\le0 .                          \tag{8}
$$
Indeed integrate the derivative of
$e^{-\int_0^s\omega}X^t H X$. The limit vanishes at infinity
by regularity at the centre, bounded $H$, the stated exponents
and $\omega>0$. The upper bound is $X(0)^t H(0) X(0)$.

Here are the full inputs and checks for (8). The decimal
matrices in [rev_sdp.txt](rev_sdp.txt) and
[rev_sdp23.txt](rev_sdp23.txt) are taken as exact rationals,
rows of upper triangles in ordinary row order. Each file
has ten matrices indexed $0,\ldots,9$. On the successive
intervals of lengths $1.2,1.2,1.5$ use the four rows
$3j,\ldots,3j+3$ ($j=0,1,2$) as the cubic Bernstein
coefficients in normalized time. Use the last matrix as
constant on the tail. The derivative coefficients elevated
back to degree three are
$$
     ((3-i)(H_{i+1}-H_i)+i(H_i-H_{i-1}))/\text{length}
$$
locally, with zero-prefactor terms omitted. Use the slope
intervals of (4) and the global $z$ interval of §3. All
Bernstein coefficients of the matrix in (8) are strictly
negative definite at all four corners. They are separately
affine in $z,\lambda$, so this suffices.

On the constant tail, for $p=1$ subdivide the slope range
at $.3,.45,.57,.60,.606$. On those intervals up through
$.606$ the lower bounds for $g'/g$ are respectively
$1.95,1.28,.4,0,-.3$, with upper bound 3. These follow
by the same Riccati comparison as before, using monotonicity
from the centre and $9-v^2-\lambda(v+15)\ge0$ at each
lower bound $v$. For $p=2$ subdivide also at $.50$, using
the lower bound 1 for $[.45,.50]$. In the matrix test at
each applicable corner add a nonnegative multiple of the
form
$$
                  (X_4-v X_3)(3X_3-X_4)
$$
before checking negative definiteness. For $p=2$ up through
$.50$ also add a nonnegative multiple of
$(-8X_1^2-2X_1X_2)/10$. This is nonnegative since
$H_2'/H_2\in[0,2]$ by comparison with
$v'=4-v^2-\lambda(v+8)$, so $d/W\in[-1/4,0]$.
Both forms remain valid at all points of each such interval.
Thus testing (8) with these multipliers at the corners suffices,
by interpolation with the nonnegative forms. The last log
row gives the multipliers in interval order, then increasing
slope endpoint then increasing $z$ endpoint, with the $g$
form before the extra form when both occur.

[The verifier](rev_cert.py) checks strict definiteness by
all leading principal minors after an extra $10^{-6}$ margin.
For the initial bound it also checks convexity in $V(0)$
by the last two principal coordinates of $H(0)$ and both
endpoint values at $\pm.01$. This proves (7).
[Exact verification log](rev_cert.txt), reproduced by
``SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X169 swarm/X169/rev_cert.py``.
Run rev_bounds.py by the same command for §4. These checks use
no numerical solver. The matrices were found by float64 SDP
with [rev_sdp.py](rev_sdp.py) and [rev_sdp23.py](rev_sdp23.py),
each with argument 3. To verify, use the archived decimal
inputs since a fresh optimization can give different values.


## 7. Consequence for arbitrary waveforms

**CLAIM.** Under the hypotheses of [fourth.md](fourth.md)
with the rate in (1) improved to $O(\sigma^{1/3})$, every pair
forces actual rotation, preserving both tori. There is no
assumption on the waveform after normalization.

Indeed, by fourth §§4–6 only the reverse ordering considered
here remains. With $\eta=\sigma^{1/3}$ both $s_1,s_3$ are
comparable to $\eta$ and the signed stress comparison is required.
Pass to convergent subsequences in fourth §2. If the first
$D_2$ mode vanishes after division by $\eta$, the coefficient
at $D_1+D_3$ divided by $\eta^2$ gives the first mixed test.
If it survives, it has two Robin zeros because it is off both
lines. Now use $D_2+D_3$ divided by $\eta^2$ for the second
mixed test. In both cases the time-two coefficient is off
both lines. Its limiting equation has only the stated
quadratic forcing, since in the latter case there is just
one pair of positive indices adding to $(-5,2)$.
Bending divided by $\eta^2$ vanishes. These are the two
impossible alternatives of §1.


Additional arithmetic verification is in [bounds_check.py](bounds_check.py)
with [Arb log](bounds_check.txt). In particular the upper estimate
for the low-case future integral through 16 uses the local upper
slope **.43** from (3). Using the global .63 instead would give
a bound below .076, still sufficient for the contradiction.

