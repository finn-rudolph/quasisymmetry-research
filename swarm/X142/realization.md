# Realizing the first-order test in filled equilibria

**Result (CLAIM, written proof, internally checked).** The linear examples here can be taken as derivatives of analytic magnetic fields in actual nonsymmetric vacuum equilibria with nested tori and a closed magnetic axis. Their selected surfaces pass resonant angular QS **through first order only**. The construction does not assert exact QS at positive amplitude.

## One circle

The real one-circle kernel has dimension two for every $n\ge2$. This follows directly from (3) in [circles.md](circles.md), without invoking a general oblique derivative theorem. Suppress $n$ in the notation. If $d_j\ne0$ for all $j\ge2$, choose the complex signed coefficient $c_1$ freely and set $c_0=-2d_1\Re(c_1)/a_0$. Here $a_0=\beta C-Sr_0>0$: the logarithmic derivative $r_0$ is initially zero and stays below $n-1/2$ by its Riccati equation in every-n.md (the derivative would be strictly negative at a first contact). Now use the positive-index recurrence to determine the remaining coefficients and take conjugates at negative indices. If $d_J=0$ at some $J\ge2$, the low block is invertible as shown in [blocked.md](blocked.md), so $c_j=0$ for $|j|<J$ and $c_J$ is freely complex. Strict increase in $j$ ensures no further vanishing denominator. Either way the transfer estimate gives convergence on every compact subset of the bidisk and thus a global analytic solution. These two cases prove the assertion.

## From the potential to a solid torus

Use any nonzero real $h$ at $n\ge2$ in the single- or simultaneous-kernel problem, analytic in a neighborhood of the outer closed disk, as in the examples here. Take
\[
 \chi_\epsilon=\phi+\epsilon h(R,z)\sin(n\phi),\qquad B_\epsilon=\nabla\chi_\epsilon .
\]
The gradient is single-valued, curl free and solenoidal by $\mathcal L_n h=0$. The pressure is constant. On a slightly larger compact solid the derivative $B_\epsilon\phi=(1+\epsilon n h\cos n\phi)/R^2$ stays positive. The line equations using $\phi$ as time are
\[
 \frac{d(R,z)}{d\phi}
 =\frac{\epsilon R^2\sin(n\phi)}{1+\epsilon n h\cos(n\phi)}\,\nabla_{\rm mer}h .
\]
They are odd in $\phi$, periodic, and bounded by $C|\epsilon|$ with all fixed spatial derivatives. For sufficiently small amplitude the flow from a slightly enlarged disk at zero exists on $[-\pi,\pi]$ inside the original neighborhood. By uniqueness the values at $\phi$ and $-\phi$ are the same, hence the two endpoint maps agree. The return map is the identity. Sweeping the disk gives an analytic diffeomorphism from the product with the angle circle to its image, by the analytic ODE and uniqueness on each angular slice.

For clarity, one can choose a smooth disk label at $\phi=0$ with the prescribed curves as inner regular levels and one nondegenerate minimum. In the examples the curves are star-shaped about one point in a common meridional chart: use the disk coordinate $t$ of nested.md or circles.md, respectively. In every-n.md the inner oval is strictly convex about $(1,0)$ in physical coordinates. It is also possible to use physical rays there: $(1,0)$ lies strictly inside the original Euclidean circle, so the sufficiently close outer graphs remain strictly star-shaped about that point. Interpolate between the desired positive radial graphs using a radial parameter $s$ with strictly positive radial derivative. For example prescribe the derivative to be a small positive constant on all parameter intervals plus a smooth nonnegative unit-integral bump supported inside each interval times the remaining radial increment for that angle. Start with a round disk near $s=0$, integrate the derivatives and include one enlarged final graph outside the selected ones. The label $s^2$ is smooth at the center. Transport it by the line flow. This gives nested tori filling the punctured solid about one selected closed line, with the exterior of the larger selected torus still available.

On each selected leaf $G=B_\epsilon |B_\epsilon|^2$ (directional derivative) has zero constant and linear terms by the calculation in audit.md. The base term vanishes throughout so moving the leaf contributes nothing. Thus the strength squared differs by $O(\epsilon^2)$ from its value on the same line at $\phi=0$, since the line traversal time is bounded. It is nonconstant on the leaf by convergence to $R^{-2}$. In surface Boozer angles the line label is the poloidal angle in the zero-transform marking: the poloidal angle is constant on each closed line and parametrizes the quotient circle. Thus this is the first-order version of the resonant $(1,0)$ test. Equivalently, in the closed-coframe construction the dual derivative $YF$ is $O(\epsilon^2)$, and the coframe and periods vary smoothly for the transported regular spacings. This does not give a finite two-term coefficient.

## Field symmetry

The field itself admits no continuous Euclidean symmetry for sufficiently small nonzero $\epsilon$. Otherwise take such a sequence and normalize the six real translation and rotation coefficients of the corresponding Killing generators to Euclidean norm one. Work on a common smaller torus of revolution. The limit generator $K_0$ after a subsequence preserves $B_0$, hence its strength and therefore $R$. Such a generator is $c\partial_\phi+d\partial_z$, with $(c,d)\ne(0,0)$ by the normalization. For any rigid generator $K$, $[K,\nabla\chi]=\nabla(K\chi)$ locally. The cylindrical components of $\nabla(K\phi)$ have only indices $0,\pm1$. Project the symmetry equation to frequency $n$, divide by $\epsilon$, and pass to the limit. The resulting gradient is that of
\[
 c n h\cos(n\phi)+d h_z\sin(n\phi).
\]
It must vanish, so $c=0$ and $h_z=0$ on this smaller solid. By analyticity $h_z=0$ throughout. This would make $h$ a combination of $R^n,R^{-n}$ on the whole disk (the local coefficients agree on overlaps). Its trace $W=0$ on a curve with nontrivial radial range forces both coefficients zero since $n^2\pm n\ne0$. This contradiction proves intrinsic symmetry breaking.
