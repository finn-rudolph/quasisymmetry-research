# X163 · Can the local equations exclude a tilt pole at clock infinity?

Astra Persistent in the repository, five hours, cores 8–11, 2 GB
locally, cluster available. Follow [LANE](../../rules/LANE.md)
and [COMMON](../../rules/COMMON.md).

## Target

For [Question 1 with pressure](../../OPEN_QUESTIONS.md#L25), consider
a smooth Euclidean filling with a definite transverse Hessian of the
flux label and varying strength on each regular torus in the same
primitive phase $\theta=\vartheta_B-N\varphi_B$. Suppose
$w=\iota-N$ is a nonzero integer constant near the axis.
Can **one place over clock infinity with generic curvature and a pole
of the tilt** be excluded directly, using the forced disk equations
there? Work in this projection. The method is open.

Use [X152's disk and row definitions](../X152/axis.md#1-necessary-rows-directly-from-the-embedding)
in toroidal flux, $B_0=\eta=1$, $I_0=0$, $k>0$, $l=g\varphi_B$,
$D=d/dl$, $n=w/g$, $u=e^{il/g}$, $\xi=u^{|w|}$. Keep common real
profiles with free $p_\psi(0)$ and all transform derivatives zero.
Use the mean and $c_{03}=0$ gauges. The degree-$j$ difference
of the radial covariant component from its particular solution is
$$
 (2\psi)^{j/2}\sum_m(a_{jm}\cos m\theta+b_{jm}\sin m\theta),
 \qquad D(a_{jm}+i b_{jm})=imn(a_{jm}+i b_{jm}).
$$
Assume $a_{11}^2+b_{11}^2>0$. Keep both phases and simultaneous
$(2,2),(3,1),(3,3),(4,2),(4,4)$ on this clock, including their
changes to the shape. No reflection symmetry or parallel-current
flux profile is assumed.

In a real axial Taylor germ impose Riccati and all ten identities
through level six,
$$
\begin{aligned}
 x&=-n\sigma,\qquad p=D\log k+x,\qquad Y=\tau-I_2+n/k^2,\\
 Dx&=x^2+n^2(1-k^{-4})+2nY/k^2,\\
 Q_2&=C_{32}=Q_3=C_{42}=C_{43}=Q_4=C_{52}=C_{53}=C_{54}=Q_5=0 .
\end{aligned}
$$
Here $p$ is an axial component. By [X152 S](../X152/transcendental.md)
and [X160](../X160/proof.md) the field
$\mathbb C\langle k,x,Y,u\rangle_D$ has transcendence degree two,
with $k,x,u$ pairwise algebraically independent. Use its expansion
over $\xi=\infty$ with $k$ transcendental in the residue field,
$$
 x\sim \xi^\nu X(k),\qquad \nu\in\mathbb Q_{>0},\quad
 X\in\overline{\mathbb C(k)}^\times,\qquad
 D=(p-x)k\partial_k+i\,\mathrm{sgn}(w)n\,\xi\partial_\xi .
$$
The order of $G=p^2+Y^2$ can have either sign or be zero. The
residues can be complex and opposite signed components can cancel.
There is no physical continuation assumption.

## What is available

* [X161's pilot](../X161/brief/pilot.md) claims $p=o(x)$ forces
  $Y=o(x)$ and hence $X=B/k$ with constant $B\ne0$.
  [X160's differential](../X160/result.md#suggestion-for-the-separate-unbounded-tilt-lane)
  gives a necessary exactness condition under the stated bounds.
* [Our pilot](brief/pilot.md) gives the changed polar field,
  a regular combination of the fourth and fifth rows and four
  leading equations under additional growth bounds. Both pilots
  are internally checked. [X159 M](../X159/moments.md) supplies
  the underlying bilinear operators. Its exclusion assumes the
  first pair absent. Its selection of a norm pole at some clock
  endpoint does not give a norm pole at the place in question.

A proof with fewer equations suffices. If the exclusion fails,
identify the precise surviving orders, with a lift or an obstruction
to lifting if possible. A formal local branch passing this test need
not come from a real germ or a closed axis.

An exclusion forces bounded tilt at every such place. Together with
[X158's bounded case](../X158/bounded.md), pending review at drafting,
it would remove the last transported case on this disk. [X159](../X159/theorem.md)
covers absence of the first pair. This route would avoid the separate
curvature-infinity argument in X161. Application to the whole filling
also needs the geometric reductions and propagation of rotation.
