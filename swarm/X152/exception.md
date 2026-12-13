# Removing the exceptional ordinary poles of the tilt

**Lemma Q. CLAIM with internal checks.** Under the assumptions of
[Theorem N](ordinaryfirst.md) with a nonzero first oscillator, the
function $f$ of [Lemma M](firstplaces.md) is regular at every
ordinary place. We work with the full real two-phase data.

Suppose otherwise. By M, $d_0=33/16$ or $3$, and $B=c_{21}=0$.
By N there is no ordinary pole of curvature. [Lemma P](branch.md)
gives common $L$ at infinity and $g=t_0^2$ is real by $B=0$.
As in [O](regular.md), $t_0\kappa$ and $\kappa^2$ are common.
This gives common constant and first coefficients in the normalized
$U,V,X$ of N. The coordinates need not be reflection symmetric.

## The order $3/2$ check

At any first nonintegral order $s<2$ in $r$, Riccati gives $X_s=0$.
Use the minors pairing $Q$ with $C,M,N$ as in
[X151's Theorem J](../X151/spin.md). The leading changes through
the first oscillator vanish at $X=1$ for the growing phases,
identically in the other data as checked in [our J](global.md).
There is thus no change in these minors. The order $3/5$ was
excluded in J. The only remaining possibility is $s=3/2$,
$g=-1/4$. Here the leading equations give
$V_{3/2}=4U_{3/2}$.


The combination $\mathcal H=G+K$ is regular at all ordinary
places. It has common Laurent principal parts at zero and infinity
even allowing this half power. Indeed
$n^2r^2\mathcal H=g^2 V^2+g U^2+n^2r^2p^2$ has no order $3/2$
by the displayed relation. No new fractional power can arise
between $3/2$ and $5/2$, since in the $Q,C$ determinant
the quadratic factor is now $-3(s-3/2)^2$, and cross terms with
order one only start at $5/2$. Thus $\mathcal H$ is a Laurent
polynomial by compactness, and in particular cannot have an
order $5/2$ term after scaling.

At $5/2$ divide by the proposed nonzero $U_{3/2}$, equivalently
use $U_{3/2}=1$ in the variation. Only the order-one correction
can multiply it at this order. Opposite phases and the integer
order-two lift do not enter. In [hfree.py](hfree.py) the same
logarithmic jet recurrence as in N works in powers of $\sqrt r$.
Riccati and $Q,C$ give
$
 \begin{aligned}
 X_{5/2}&=-8,\\
 U_{5/2}&=24W/5+5L-32d_0/5+317/30,\\
 V_{5/2}&=24W/5+12L-12d_0/5-164/15 .
 \end{aligned}
$
Now $M$ gives $12W+10L-7d_0-2=0$. Hence
$
 [r^{5/2}]\,n^2r^2\mathcal H=V_{5/2}/8-U_{5/2}/2+1-L/2
                    =(37d_0-119)/20 .
$
This is nonzero for both exceptional profiles. Thus the half
power cannot occur. See [hfree.txt](hfree.txt).

## From common principal parts to rationality

Consequently
$$
 K=\frac{g U^2}{n^2 r^2},\qquad
 G=\frac{g^2 V^2}{n^2 r^2}+p^2
$$
have common Laurent principal parts at infinity and, by reality,
at zero. Both are regular at all ordinary places by M and N.
Hence both are Laurent polynomials of degree two in $\xi$.
We show that $x$ too is rational. The series for $U$ is fixed by
that of $K$, and $V_2$ by $G$ since $p$ tends to zero. At order
two the coefficients of $X_2$ in $Q,C$ with those fixed are
$$
 \tfrac23 g(1-8g-d_0),\qquad \tfrac14 g^2(7-38g-6d_0)
$$
by [hfree.py](hfree.py). They cannot both vanish unless
$d_0=9/5$. The same derivatives apply with a complex leading
coefficient of the first sine, since its opposite phase enters no
earlier than order two and can only affect an inhomogeneous term.
Thus $X_2$ is common. If two expansions of $X$ differed first at
order $s>2$, the identity for $G$ above gives a difference of $V$
only at order strictly above $s$. Riccati would then give $s=2$.
So $X$ is unique at infinity. As in N, separability proves
rationality. In particular $A=Kx/n$ is rational and real in the
sense of the involution. At zero and infinity
$$
                    A+\delta K/2=Kp/n
$$
has pole order at most one.

## Use the phase of the first oscillator

From here rotate $\xi$ so that $b=\lambda\theta$, $a=\lambda h$
for the first sine and cosine, where $\lambda\ne0$ is real and
$$
 \theta=(\xi+\xi^{-1})/2,\quad h=\delta\theta,\qquad
 \delta h=-\theta,\quad h^2=1-\theta^2.
$$
Each exceptional place has $a$ a nonzero imaginary multiple of
a fixed real number by M. Thus $h=h_0$ there is purely imaginary
and nonzero and $\theta=s$ is real with $|s|>1$. The other
point of the pair at $\theta=s$ occurs too by reality, with
$h=-h_0$. There are at most two possible values $s,-s$.
In calculations local to a pair put $t=\theta-s$ and
$u=n(l-l_0)$, so $d/du=\delta$.

### The case $d_0=33/16$

Here $A$ is regular at all ordinary places by M. The exceptional
pair must occur at zeros of $K$. At each such zero $A\to j$,
$j^2=-1$, and $(A-j)/K$ has a pole, so the zero is multiple.
This uses rationality, which makes the numerator vanish to
order at least one. Counting the four zeros of $K$ gives
$K=P t^2$ with $P$ real nonzero. The pole bounds at zero and
infinity give
$$
                  A=h(B_0-Pt)+E+M_0t
$$
with real constants. From $A(s)=j$ at $h=h_0$ we get
$E=0,\ B_0=j/h_0\ne0$.

Set $S=(A-j)/K=x/n-j/K$. The exact identity
$$
             \delta S-S^2-1=2j(p-jY)/(nK)                               \tag{6}
$$
has bounded right side by the $\beta_*=1$ test in M. The pole
of $S$ therefore has principal part $-1/u$. It follows that
$\delta A(0)=-P h_0^2$. But the displayed formula for $A$ gives
$\delta A(0)=-s B_0-P h_0^2+M_0 h_0$. Taking the real part
forces $s B_0=0$, impossible.

### The case $d_0=3$

The exceptional poles are now at $K_0=4I_2^2>0$. By M,
$p\sim x,\ Y\sim-jx,\ G\to0$, with $a=-4jn$ there.
In particular $q=j/h_0=-\lambda/(4n)$ is a common nonzero real
number. Riccati gives $x/n\sim-1/u$ and
$p-jY=G/(p+jY)=O(u^2)$ by rationality. Equation (6) now gives
$$
                   A-j+K\cot u=O(u^3).                                \tag{7}
$$
Indeed for a pole of residue $-1$ the constant, linear and
quadratic coefficients of $S$ are fixed by
$\delta S-S^2-1=O(u^2)$ and agree with those of $-\cot u$.

Suppose first there is a single pair. Then the real Laurent
polynomial $K$ and rational $A$ take the forms
$$
 K=K_0+C t+P t^2+D h t,\qquad
 A=h(B_0-P t-K_0/t)-D h^2+E+M_0 t .
$$
The first follows by imposing the same value $K_0$ at both
points. For the second, $A+K_0 h/t$ is regular there by (7)
and has no other ordinary pole by M. The quadratic part is
fixed by the bound on $A+\delta K/2$ at zero and infinity.
All coefficients are real.

Put $z=\tan(u/2)$. Then
$$
 t=2z(h_0-s z)/(1+z^2),\quad
 h=(h_0(1-z^2)-2s z)/(1+z^2),\quad t\cot u-h=s z .
$$
The left hand side of (7) is
$$
 B_0 h-j+C(h_0-s z)\cos u+P s t z+
 K_0 s z/t+E+M_0 t+D s h z.
$$
Since $h_0$ is purely imaginary, the coefficients at orders zero,
one and two give $E=0$, $2M_0+Ds=0$, $M_0+Ds=0$, hence
$D=M_0=0$. The other parts give
$$
 B_0+C=q-\frac{K_0 s}{2h_0^2},\qquad
 2B_0+C=\frac{K_0 s}{2h_0^2},\qquad
 2P s=2(B_0+C)-\frac{K_0 s}{2h_0^4}.
$$
Thus $C-2P s=K_0 s^3/(2h_0^4)\ne0$.

At every zero of $K$ the function $f$ is regular by M. Hence
$K$ divides $A^2+1$ there, with multiplicities. Modulo $K$ the
formula for $A$ gives $A=h(B_0+C)$, since $t$ is a unit at
each zero. Here $P\ne0$ since $K$ has a double pole at infinity
and $D=0$. Thus the quadratic $K$ in $\theta$ must divide
$1+(1-\theta^2)(B_0+C)^2$. This divisibility passes from
$\xi$ to $\theta$ because both functions are in $\theta$,
and the full fiber of each zero is included. The latter
polynomial is nonzero, hence proportional to $K$. It is even,
forcing $C-2P s=0$, a contradiction.

Finally suppose both pairs occur. The four values of $K$ and
the principal parts of $A$ give
$$
 K=K_0+P(\theta^2-s^2),\qquad
 A=h(B_0-P\theta-K_0/(\theta-s)-K_0/(\theta+s))+E+M_0\theta .
$$
The real constant parts of (7) at the two pairs give $E=M_0=0$.
At $\theta=s$ use the same expansion as above with
$C=2Ps$, $B_0$ replaced by $B_0-Ps-K_0/(2s)$ and an extra
term $K_0 h t/(4s^2)$ through order one. The constant and
linear coefficients give
$$
 B_0+P s-\frac{K_0}{2s}=q-\frac{K_0 s}{2h_0^2},\qquad
 -2s B_0+K_0+\frac{K_0 s^2}{2h_0^2}+\frac{K_0 h_0^2}{2s^2}=0 .
$$
They hold at $-s$ with the same $q,h_0^2$. Adding the first
equations and subtracting the second gives both $B_0=q$ and
$B_0=0$, impossible. This rules out every exceptional pair.

## Reproduction for this lemma and Lemma P

From the root

~~~sh
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/hfree.py
~~~
