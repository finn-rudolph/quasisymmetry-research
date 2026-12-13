# Period, mean tilt and the rotation after a repeat

**Corollary of Theorem P (CLAIM).** For a smooth moving solution
on a full intrinsic period $\mathcal L$ under the first six identities
of [the brief](BRIEF.md), put $n=\nu$ and use $a=n/\omega=1$ or $2$
from [Theorem P](level5.md). Then
$$
 \mathcal L=m\pi/|\omega|,\qquad
 \frac{n\mathcal L}{2\pi}=\operatorname{sgn}(n)\frac{a m}{2}
 \quad (m\in\mathbb Z_{>0}).
$$
In particular **level five suffices to force constant data on the
particular branch unless $n\mathcal L/\pi$ is an integer**.
This already concerns coefficient return, before testing spatial
closure. The integer $m$ can be any number of repeats allowed by
the equations and, for a closed axis, by the spatial return.

Indeed $K=k^2$ has least positive period $\mathcal P=\pi/|\omega|$.
Its nonzero amplitude is essential. Since $\sigma=D\log k/\omega$,
$$
 \int_0^\mathcal P\sigma\,ds=0,\qquad
 \exp\left(2\int_0^s(-D\log k+n\sigma)\,ds\right)
       =\left(\frac{K(s)}{K(0)}\right)^{a-1}.
$$
The latter is the [H6 integrating factor](../X28/higher_order_reduction.md).
Thus the periodic weight here is a consequence of the six equations.
Also the average of $1/K$ is one, by integrating
$(A+\sqrt{A^2-1}\cos u)^{-1}$ over $[0,2\pi]$ with $\tan(u/2)$.
The mean torsion is therefore $J_0-\omega$ with
$J_0=I_2+(1-a)A\omega$.

## The spatial test

The trigonometric form of $K$ makes $k,\tau$ even and $\sigma$ odd
about **each** extremum. In particular the geometric symmetries below
are forced. No symmetry of the input profiles has been imposed.
Let $\rho_i$ be rotation by $\pi$ about the principal normal line at
the $i$th successive extremum. If the corresponding arclength is $s_i$,
the initial tangents of the curves
$\gamma(s_i-u)$ and $\rho_i\gamma(s_i+u)$ are both
$-\mathbf T(s_i)$. Their principal normals are both $\mathbf N(s_i)$
and their binormals both $-\mathbf B(s_i)$. They have the same
curvature and torsion as functions of $u$, since reversing the curve
parameter preserves the sign of torsion. By uniqueness of the Frenet
system the two curves agree.

Consequently one intrinsic repeat acts on position and frame by
$\rho_1\rho_0$, with $s_1-s_0=\mathcal P/2$. Closure after $m$
repeats with frame return is equivalent to
$(\rho_1\rho_0)^m=\mathrm{id}$ as a Euclidean motion, since a
position and an oriented frame determine such a motion.
For nonparallel lines a component of translation along the common
perpendicular is twice the signed separation. This follows by
projecting the two half turns onto that direction, where each acts
by reflection about the projected center. If the lines meet, the
motion is a rotation by twice their angle. Distinct parallel lines
give a nonzero translation and coincident lines give the identity.
Thus a closing multiple exists exactly for meeting lines with angle
a rational multiple of $\pi$, including coincidence.
This recovers the [M23 test](../M23/theorem.md) for the first
family and applies to every moving case of Theorem P.

For the second family the [total-curvature moment test](BRIEF_NOTES.md)
already excludes all closing multiples at the one level-five profile
point up to reflection. Spatial closure of the first family subject to
**only** the level-five profile restrictions is not decided here.
[Proposition Q](ellipses.md) suffices at level six.
