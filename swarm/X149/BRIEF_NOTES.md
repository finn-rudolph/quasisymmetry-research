# X149 · Brief writer's notes

**Closest work.** [X141 §§8–9](../X141/proof.md#L391), ACCEPTED,
realizes resonant angular QA in vacuum. Its period obstruction to
transverse QS uses [X72 §5](../X72/lane/result.md), graph d67d502a.
[X145](../X145/vacuum.md) and [X146](../X146/result.md) exclude the
annular López and undeformed Jacobi families in their stated domains.
[X147](../X147/result.md) concerns one Beltrami family.
[X144's transverse QH construction](../X144/transverse.md) is a
current-carrying CLAIM. The single-torus vacuum QP question survives.

## Hand test · CLAIM

**The period barrier can be passed.** Let $\delta=1/n$ for a large
integer $n$, $x=n(R-1)$, $y=nz$, $t=n\phi$, $h=1+\delta x$. Take
$\chi=\phi+(a/n)u_\delta(x,y)\sin t$ for small positive $a$. On a fixed
large disk solve
$$
 \Delta u_\delta+\delta h^{-1}\partial_x u_\delta-h^{-2}u_\delta=0
$$
with boundary data $I_0(r)$, $r^2=x^2+y^2$. This gives a harmonic
potential and $u_\delta=I_0(r)+O(\delta)$ on compact subdisks by smooth
elliptic dependence. The angular speed is positive. For $q=(x,y)$,
$$
 q'=\frac{a h^2\nabla u_\delta\sin t}{1+a u_\delta\cos t},\qquad
 \frac{T}{2\pi}=\left\langle\frac{h^2}{1+a u_\delta\cos t}\right\rangle_t
$$
along a trajectory. Reflection gives identity return each cell.
At $\delta=0$, $q(t)=q_0+a\nabla I_0(r_0)(1-\cos t)+O(a^2)$, so
$$
 T/(2\pi)=1+2\delta x_0+\tfrac12 a^2(I_0(r_0)^2+I_1(r_0)^2)
 +O(a^3+a\delta+\delta^2).
$$
The expansion holds in $C^2$ on inner disks by smooth ODE dependence.
Since $I_0^2+I_1^2=1+3r^2/4+O(r^4)$, for $\delta=c a^2$ and small
fixed $c>0$ the minimum persists off center with surrounding regular
closed contours. In the straight limit alone the entire waveform is
common on transported circles by rotational symmetry and varies already
at order $a$. This limit is a periodic cylinder.

**Extra condition from filling.** For any vacuum solid $\Omega$ avoiding
$R=0$, assume QP on its boundary, $F=f(\chi)$ there. Extend the periodic
function $f(\chi)$ through the solid by the potential, keeping
$F=|B|^2$ separate. Set $X=e_R/R$, $w=f^{-1/2}$. Integrate the
divergence of $(FI-2B\otimes B)w(\chi)X$. The boundary flux equals
that of $fwX$ by tangency. The stress and $X$ are divergence free,
$\nabla X=(e_\phi\otimes e_\phi-e_R\otimes e_R)/R^2$, and
$(fw)'=-fw'$. Thus
$$
 2\int_\Omega w\,\frac{B_\phi^2-B_R^2}{R^2}\,dV
 =-\int_\Omega(F-f)w'\,\frac{B_R}{R}\,dV .
$$
Here $B_\phi,B_R$ are orthonormal components and prime on $w$ means
$d/d\chi$. In the scaled family $F=1+O(a+\delta)$,
$B_R=O(a)$ and $w'=O(na)$, the last by differentiating the common
profile on any single line in potential time. The left integrand stays
positive of order one, the right is $O(na^3+a^2)$. This excludes
$na^3\to0$, including $\delta=c a^2$ above, even with multiple fixed
scaled harmonics with uniformly bounded smooth coefficients.

**Recommendation.** Launch S5-10. The test adds a necessary condition
to the period and waveform search. Bending can defeat a small
waveform even when period levels close. Finite amplitude, much smaller
$\delta$ and more general geometry remain viable. Extending the
stress obstruction or finding a way past it would address a genuine
gap in the vacuum version of §2.
