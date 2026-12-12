# A weighted stress identity and a period comparison

**CLAIM, internal derivation.** This checks the [brief notes](BRIEF_NOTES.md).
Let $\Omega$ be the filled solid with smooth boundary $S$. Assume
$B=\nabla\chi$ is vacuum and nonvanishing throughout, tangent to $S$,
with $F=|B|^2=f(\chi)$ on $S$. Extend $f(\chi)$ to the interior using
the potential angle and set $w=f^{-1/2}$. Then
$$
 A=w[(F-f)I-2B\otimes B],\qquad
 A n|_S=0,\qquad \operatorname{div} A=-(F-f)w' B .        \tag{1}
$$
Indeed $FI-2B\otimes B$ has divergence zero by curl and divergence
freeness, sends $B$ to $-FB$, and $(fw)'=-fw'$. Here prime refers to
$\chi$. Thus for any smooth vector field $X$,
$$
 \int_\Omega w\{(F-f)\operatorname{div} X-2(B\otimes B):\nabla X\}
   =\int_\Omega (F-f)w' B\cdot X .                        \tag{2}
$$
When $R>0$ on the solid, $X=e_R/R$ has derivative
$(e_\phi\otimes e_\phi-e_R\otimes e_R)/R^2$. This gives exactly
$$
 2\int_\Omega w(B_\phi^2-B_R^2)/R^2
    =-\int_\Omega(F-f)w' B_R/R.                            \tag{3}
$$
Components are orthonormal. Neither (1) nor (2) uses reflection or a
particular return map.

## An estimate independent of the choice of axis

Take $X=x-c$ in (2). Write $d=\max_{\Omega}|x-c|$, and let
$M,m$ be the largest and smallest values of $b=\sqrt f$ on the
potential circle. The maximum principle gives $|B|\le M$ throughout
the solid. If $M^2<3m^2$, the left integrand has one sign and absolute
value at least $(3m^2-M^2)/M$. In general $|F-f|\le M^2$. Thus
$$
              3m^2-M^2\ \le\ d M^4\|(1/b)'\|_\infty .    \tag{4}
$$
One can minimize $d$ over $c$. This excludes every constant-strength
QP trace and profiles flat enough in potential angle relative to
the enclosing radius. A pointwise version before weakening constants
is $\int w(3f-F)\le d\int |F-f|\,|w'|\sqrt F$.
This argument also excludes any constant-strength leaf of a filled
nonzero vacuum, since in that case $f$ can be taken constant.

## Thin cyclic tubes

Put $\delta=1/n$, $x=n(R-1)$, $y=nz$, $t=n\phi$, $q=(x,y)$,
$h=1+\delta x$, $\chi=\phi+(a/n)v(q,t)$, with $v$ smooth
$2\pi$-periodic in $t$. On a fixed bounded scaled region containing
the solid, take bounded $C^2$ norms of $v$ and $a,\delta\to0^+$.
Then
$$
 B_\phi=(1+a v_t)/h,\quad (B_R,B_z)=a\nabla_q v,\quad
 \frac{dq}{dt}=\frac{a h^2\nabla_q v}{1+a v_t}.
$$
In particular $F=1+O(a+\delta)$, $dF/dt=O(a)$ along each line and
$d(n\chi)/dt=1+O(a)$. If a QP trace exists, one complete boundary
line covers all values of $\chi$ modulo its period. Consequently
$w'=O(na)$ and $F-f=O(a+\delta)$ throughout. Equation (3), divided by
volume, requires $1\lesssim na^3+a^2$, i.e. $\delta=O(a^3)$.
This includes general smooth periodic $v$, with no fixed harmonic
cutoff in the estimate.

For the comparison with periods take $v=u_\delta(q)\sin t$ with
$u_\delta=I_0(|q|)+O(\delta)$ smoothly on the region, as obtained
in the brief by a Dirichlet problem. The scaled vacuum equation is
$\Delta_q u_\delta+\delta h^{-1}\partial_x u_\delta
-h^{-2}u_\delta=0$. Uniform ellipticity, uniqueness by the maximum
principle and smooth dependence via inversion of this Dirichlet
operator at $\delta=0$ give the asserted expansion on interior
subdisks. For small $a$ there is room in any fixed collar for the
$O(a)$ excursions in one cell. The odd symmetry of the velocity about
$t=\pi$ then gives identity return, including on a slightly larger disk.

The one-turn period divided by $2\pi$ is
$T=\langle h^2/(1+a v_t)\rangle_t$ along one such cell. At
$\delta=0$ there is the useful exact formula
$$
 T=1+a^2\left\langle\frac{v_t^2+|\nabla_q v|^2}{1+a v_t}
                                      \right\rangle_t .      \tag{5}
$$
Expand the inverse as $1-a v_t+a^2v_t^2/(1+a v_t)$ and use
$\langle v_t\rangle_t=-\langle\nabla_q v\cdot q'\rangle_t$
since the endpoint values of $v$ agree. This holds for any sum of
sine modes. Smooth ODE dependence gives, for initial position $q_0$
and $r=|q_0|$,
$$
 T=1+2\delta x_0+\tfrac12 a^2(I_0(r)^2+I_1(r)^2)
                 +O(a^3+a\delta+\delta^2)
$$
in $C^2$ on compact inner disks. For fixed small $c>0$ and
$\delta=c a^2$, $(T-1)/a^2$ limits to $2cx_0+1/2+3r^2/8+O(r^4)$.
The positive definite minimum near $(-8c/3,0)$ and surrounding closed
regular contours persist. Equation (3) excludes QP there for small
$a$, while [single.md](single.md) excludes it for this family at
every amplitude and finite $n$. In the straight periodic limit the
radial symmetry gives a common nonconstant profile on swept circles,
with first variation $2a I_0(r)\cos t$ in $F$.
