# Affine motions preserving magnetic time

**Theorem G. CLAIM.** Under the filling hypotheses of [Theorem E](lines.md), any nonzero local affine field $K=Mx+a$ with $[K,B]=u B$ for **constant** $u$ gives the same conclusion for two angular QS tori of independent helicities. Unless $B=c\nabla\phi$ in a rigid frame, $K$ itself is a rotation commuting with $B$. The same statement needs only one angular torus if $K$ is outside [the uniaxial case](axial-scale.md).

## 1. A useful fact on resonance

In **any** analytic filling with all magnetic lines closed and nonconstant pressure, a nonconstant angular QS torus is transverse. Indeed on the connected regular part, both the primitive period $T$ in magnetic time and the action $\int_0^T F\,dt$ are constant on each torus by [the period and action argument](axial-scale.md). Here $F=|B|^2$. Thus $\bar F$, the mean along a primitive trajectory, is constant on each torus. Resonance would give $F=\bar F$ there.

## 2. Splitting the acceleration

Use [Theorem E](lines.md) to reduce to all lines closed, nonconstant pressure, values of $B$ spanning space, and $K$ transverse somewhere to each selected torus. Then $u=0$ by [axial-scale (2)](axial-scale.md) and tangency at one point of a torus. The calculation of $K\log T=-u$ uses only affinity. Write
$$
      D=B\cdot\nabla,\qquad g=\nabla Q=D B,\qquad Q=p+F/2,\qquad
      N=\nabla^2 Q,\qquad M=S+W,\quad S^T=S,\quad W^T=-W .
$$
Commutation gives $K g=M g$. For the flow $\varphi_t$ of $K$, $d(Q\circ\varphi_t)=H_t\,dQ$, with $H_t=e^{t M^T}e^{t M}$. Therefore $N$ commutes with every $H_t$, hence with $S$ and $[S,W]$ by two differentiations at zero.

Assume $M$ outside the uniaxial case of [Theorem F](axial-scale.md), which treats that entire case. There is a fixed orthonormal basis making $N$ diagonal everywhere. This is immediate when $S$ has distinct eigenvalues. Otherwise $S$ has a double eigenvalue and $W$ mixes its plane and the remaining line. The mixed block of $[S,W]$ is a fixed nonzero vector in the plane. Commutation forces this vector to be an eigenvector of the plane block of $N$, with eigenvalue equal to that on the line. This proves the assertion. In this basis $S$ remains diagonal.

Now $g_i$ depends only on $x_i$. This holds on the projected coordinate interval, since a local analytic function of one variable continues uniquely along a chain of overlapping real intervals. One can connect any two points in the domain by a path and use a chain of boxes along it. Each new function agrees on the entire overlap with the interval already obtained, by the one-variable identity theorem. We have
$$
                       K_i g_i'(x_i)=\sum_j M_{ij}g_j(x_j).
$$
For $i\ne j$ with $M_{ij}\ne0$, differentiating in $x_j$ forces $g_i'=g_j'$ constant. If all off-diagonal entries in row $i$ are zero and $M_{ii}\ne0$, the displayed equation forces $g_i$ linear about a fixed center. If that whole row is zero and $a_i\ne0$, $g_i$ is constant. A constant $g_i$ is impossible by boundedness and full velocity span. Every affine $g_i$ must therefore be a harmonic oscillator acceleration with strictly negative slope.

There is at most one remaining coordinate, called $z$. Indeed if $S$ has distinct eigenvalues, at most one is zero. In the double-eigenvalue case at least two rows have a mixed term. If none remain, $Q$ is quadratic and [two §6](two.md) applies. Otherwise, after shifting two centers,
$$
        D^2 x=-\omega_1^2 x,\quad D^2 y=-\omega_2^2 y,\quad
        D^2 z=g_3(z),\qquad \omega_i>0,\quad K_z=0 .             \tag{1}
$$
The horizontal part of $K$ is linear without translation by $K g=M g$. Its symmetric part is nonzero, or we are in Theorem E. The horizontal matrix is invertible. Otherwise there is a nonzero left null vector. In rank one the kernel is a line, and a horizontal solution with nonzero motion transverse to it would cross the kernel. For this, the horizontal matrix is diagonal if $\omega_1\ne\omega_2$, by $K g=M g$, and for equal frequencies every linear horizontal projection has the common frequency. On the kernel $K=0$, so the whole magnetic trajectory would stay in it by commutation, a contradiction. Full span provides the required transverse motion.

## 3. Limited vertical speed spectrum forced by a single torus

Take a point of tangency of $K$ to the selected angular torus. It propagates around the magnetic trajectory by commutation. As in [axial-scale §4](axial-scale.md) we have on this line for a constant $l$
$$
                       l\, D F=K F=2 B^T S B .                   \tag{2}
$$
The right side cannot vanish identically on this line. If the two frequencies are distinct, the two nonzero diagonal rates multiply squared velocities with different harmonics. At least one horizontal oscillation is nonzero since the trajectory cannot be vertical. If the frequencies coincide, identically zero would confine the horizontal velocity to one null line of a nonzero quadratic form. This follows by time analyticity, also for the union of two lines. Then the centered horizontal curve would run through the origin, a zero of $K$, again impossible.

Consequently $l\ne0$ and $F$ is a constant plus harmonics from $\{2\omega_1,2\omega_2\}$ on this line. The same holds on all lines of the selected torus by transversality and angular QS. The squared vertical speed $w^2=(D z)^2$ therefore has the same frequency bound there. The bound continues to the entire solid, since the finite constant-coefficient differential equation
$$
                 D\prod_{\nu\in\{2\omega_1,2\omega_2\}} (D^2+\nu^2) w^2=0
$$
is preserved by the $K$ motion, which fixes $z$ and commutes with $B$. Local images of the torus cover an open set. Use analyticity.

## 4. Scalar oscillations with at most two squared-speed harmonics

We give details to avoid assuming a symmetric or monotone potential. Consider a family of nonconstant height oscillations from (1), with $w^2$ subject to the frequency bound in §3. Choose time zero at an upper stop. Let $P$ denote the primitive period of the height motion. The stops at $0,P/2$ are simple zeros of $w$ by uniqueness in the scalar equation. The solution is even about either stop by time reversal, and is strictly monotone between them. The period is locally fixed since it is continuous by the simple stops and each $w^2$ has a nonzero harmonic from the fixed finite list. Write $n=2\pi/P$.

The function $w^2$ is a constant plus at most two cosines with frequencies positive integer multiples of $n$. Vanishing at both stops makes the sum of coefficients with odd indices zero. Both cannot be odd since the mean is positive, so all present indices are even. Thus $w(t+P/2)=-w(t)$ by time analyticity and the direction reversal. The midpoint height $z_*$ between the two stops satisfies $z(t+P/2)=2z_*-z(t)$ and is reached at $P/4$ by time reversal. Then $g_3(z_*)=0$. It is locally fixed across the family since the analytic function $g_3$ has isolated zeros.

With one harmonic, $w^2$ is a fixed shape times a scalar by vanishing at zero. With two, write
$$
 w^2=a(1-\cos(2jnt))+b(1-\cos(2knt)),\qquad j\ne k .
$$
At $t=P/4$ one has
$$
                      (w^2)''=2 g_3'(z_*) w^2 .
$$
This fixes the ratio of $a,b$. The values and second derivatives of the two basis functions there give independent pairs. If one index is even, its value is zero and its second derivative is nonzero. If both are odd, the two values are equal and the second derivatives different. Both cannot be even since $w^2>0$ there. Work on an open family with maximal support to keep the indices fixed.

The amplitude varies on any such open family. Indeed the conserved scalar energy $w^2/2-\int^{z}g_3(\zeta)\,d\zeta$ has nonzero differential at a stop and the speed at $z_*$ determines this energy. Integrating the now fixed velocity shape with variable scalar factor shows that $z-z_*$ and $D^2 z$ have a common varying factor at a fixed time with $z\ne z_*$. Thus $g_3$ is linear on an interval and hence throughout. This proves that $Q$ is quadratic in the remaining case.

## 5. Conclusion

In [the quadratic classification](two.md) only the rotational oscillator (11) survives the angular condition. A commuting affine symmetry of that field must be a rotation. In its centered coordinates $K g=M g$ makes $M$ block diagonal in the horizontal and vertical directions, with zero translation. Writing $d=M_{33}$ and $s=x^2+y^2$, commutation in the height equation of (11) gives $K s=d(s-c_0)$ with $c_0>0$. Hence $d=0$ and the horizontal matrix is skew. This proves Theorem G.
