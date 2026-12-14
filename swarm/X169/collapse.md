# Two resonant levels collapsing in the force-free spin regime

See [rank.md](rank.md) for the removal of the finite-spectrum and positive limiting ratio assumptions in jointly analytic branches.

**CLAIM for review.** Supplement to [limits.md](limits.md). Here only a
convergent smooth first variation of the scaled data is required, with
$\sigma/u\to b>0$, $\kappa/u\to c>0$. In particular this includes
the relative scaling in X144's transverse construction. If the first
variation has a **finite fast time spectrum**, no two resonant tori
can occur, even with no control on the size, shape, separation or
location of their Jordan section curves in a compact subdisk.
More precisely it suffices for the first variation of the oscillatory
strength to have finite time spectrum. The proof gives an obstruction
also for infinite spectra.

Combining this with limits.md gives the following branch theorem.
In the jointly analytic force-free spin class with nonzero finite
positive limiting ratio $\kappa/\sigma$ and finite first-variation
time spectrum, **any two** angular QS tori force actual rotation.
The finite-spectrum hypothesis is needed here only if both levels are
resonant and collapse away from the centre. It does not restrict the
higher coefficients.

## 1. Which derivatives must vanish

Work in the mean gauge (4) of [spin.md](spin.md) and **before**
the label centering of limits §2. Use $F=(h-1)/(2\kappa)$ in
this file. On a resonant curve $QF=0$ identically as a function
of time, with $Q=1-\Pi$ subtracting the fast mean. This choice of
$F$ has the same leading oscillatory coefficients as spin (1).
By limits §5 the nested curves collapse along a subsequence to a
common point $a\ne0$ in complex label notation $z=y_1+i y_2$.
Write $f=\lim QF/u$. At $a$ every real time projection of $f$
has zero value and gradient. Its Hessian vanishes too: a nonzero
harmonic Hessian is indefinite with strict eigenvalues. The
corresponding real projection of $QF/u$ would have indefinite
Hessian throughout the shrinking outer disk and could have neither
a maximum nor a minimum inside, impossible for a nonconstant function
zero on its boundary. The strict Hessian condition rules out a
constant function.

If $\Delta_y QF/u^2$ converges uniformly near $a$ to $G$, then
$$
                         G(a,t)=0\quad\text{for every }t .           \tag{1}
$$
Otherwise at a fixed time the Laplacian has a strict sign throughout
the outer disk, and zero boundary values preclude any interior zero.
This is where the second resonant torus is essential.

## 2. Exact limiting Laplacian

Put $T=\partial_t$, $D=y\cdot\nabla$, $D_s=Jy\cdot\nabla$.
Use independent variables $z,w$ for holomorphic and antiholomorphic
terms, with $w=\bar z$ on the real disk, and $e_\pm=(1,\pm i)$.
By spin (1) the first variation is
$$
    U=R(t)(y+u\eta+o(u)),\qquad Z=u\zeta+o(u),\quad
    \eta=\nabla\Phi=A(z,t)e_++L(w,t)e_- ,\quad
    E=\partial_z A,\quad H=\partial_w L,
$$
where $\Phi$ is harmonic in $y$ and the real data have
$H(\bar z,t)=\overline{E(z,t)}$ for real $t$. The time means of
$\eta,\zeta$ are zero. Write $Y=R(-t)U-y$, $V=Z+Jy\cdot Y$ and
$e=\Re(z e^{it})$. Then
$$
 f=T(\zeta+Jy\cdot\eta)+y\cdot\eta+b e .
$$
Let $X=Y/u^2$, $v=V/u^2$ in the following calculation. These need
not be bounded. Expanding the equations, retaining their exact
linear terms as in double §4, gives
$$
\begin{split}
 \operatorname{div}X&=d+o(1),\quad
 d=Q\big[4EH+c(2f-b e-T\zeta+D_s\zeta)\big],\\
 \nabla v+(T+2J)X&=p+o(1),\quad
 p=Q\big[-(\nabla\eta)^t(T+J)\eta+2c f Jy\big],\\
 QF/u^2&=T v+y\cdot X+(\sigma/u^2)e+
           Q\left[\tfrac12 |(T+J)\eta|^2+b(R(t)\eta)_1\right]+o(1).
\end{split}                                                        \tag{2}
$$
In the first row the scaled determinant contributes
$\det\nabla\eta=-4EH$ and $c(b e+T\zeta-D_s\zeta)$.
The division by $h$ contributes $-2c f$ in the oscillatory volume
and $-2c f Jy$ in the covector. Other products with purely
parameter terms are stationary or vanish by the leading bulk
equations. Equivalently use $Q\det=\Pi(\det/h)Qh$ and
$Q(h b_i)=\Pi b_i Qh$ on actual solutions. Errors in the first
two rows converge in $C^2$ and those in the strength in $C^2$
using smooth convergence of the first variations.
The last summand with $b$ is harmonic, as is the potentially
unbounded direct bending term.

By taking curl, $T\operatorname{curl}X=\operatorname{curl}p-2d+o(1)$.
Consequently the limit $G$ in (1) exists. It equals
$$
 T\operatorname{div}p+2\operatorname{curl}p+(D-T^2-2)d
      -D_s T^{-1}(\operatorname{curl}p-2d)
          +Q\Delta\left(\tfrac12 |(T+J)\eta|^2\right).             \tag{3}
$$
In this formula $T^{-1}$ means the centred primitive.
Here are the simplifications at $a$.

* The linear term $2c f Jy$ in $p$ drops out by the vanishing
  through the second derivatives. The coefficient of $c$ in
  $d$ is $f+D(D-1)\Phi=f+z^2 E+w^2 H$. Indeed use
  $\nabla(\zeta+Jy\cdot\eta)=-(T+2J)\eta$ and
  $D_s^2\Phi=-D^2\Phi$. Write $E_n,H_n$ for time coefficients.
  The vanishing of second derivatives of $f$, using the multiplier
  in spin (2), says at the point in question
  $$
    D E_n=(-n^2+2n-2)E_n,\qquad
    D H_n=(-n^2-2n-2)H_n .
  $$
  For instance take two holomorphic derivatives of the positive
  spatial part of the signal. The direct bending is linear in the
  labels and disappears. The operator $D-T^2-2+2D_s T^{-1}$
  in (3) therefore gives $2(z^2 E+w^2 H)$ from this part.
* For one product $E_n H_m$ with $n+m\ne0$, the quadratic
  divergence source has coefficient $4$. The quadratic $p$ is
  $-2E(T+i)L e_+-2H(T-i)A e_-$. Hence the multipliers for
  $\operatorname{div}p,\operatorname{curl}p$ are respectively
  $-4i(n+m)$ and $4(m-n+2)$. The last Laplacian in (3) contributes
  $-8(n-1)(m+1)$. In all the resulting operator is
  $$
       4\left(2(n+m)^2+4-2nm+4(m-n)
               +\frac{2(n z\partial_z+m w\partial_w)}{n+m}\right)
  $$
  on the product. Using the same two derivatives of $f$ reduces
  this to $16nm$ at $a$. All sums converge with their indicated
  derivatives by smoothness.

For a symbolic check see [collapse_check.py](collapse_check.py)
and the [exact log](collapse_check.txt), obtained by
`SW_MEM_GB=1 swarm/sw run X169 swarm/X169/collapse_check.py`.
Thus the necessary condition is
$$
  0=G(a,t)=Q\left[-16|T E(a,t)|^2+4c\Re(a^2 E(a,t))\right],
          \qquad E_1(a)=-b/(2a)\ne0 .                             \tag{4}
$$
The last equality is the first holomorphic derivative of the
first time harmonic of $f$ at $a$, as in double (1).

## 3. Consequence for finite spectra

The signal multiplier (2) of spin.md has no oscillatory zero except
translations with zero second spatial derivatives of the potential.
Thus a finite leading time spectrum of the signal gives finite
spectrum of $E$. Its mean is zero. If $E(a,\cdot)$ has both a highest
positive index $n$ and a lowest negative index $-m$, the coefficient
of $|T E|^2$ at $n+m$ is nonzero from those two terms alone.
It cannot be balanced by the linear term of (4). If only positive
indices occur, at the highest index the quadratic term is zero
and the linear one is nonzero, since $c>0$ and $a\ne0$.
This too is impossible. The two-loop exclusion follows.

For infinite spectra (4) alone is a speed law in the complex plane,
not a positivity contradiction. If the ratio $\kappa/u$ tends
to zero, the missing linear term also changes this argument.
