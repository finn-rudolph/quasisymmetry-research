# X160 · First-degree transport in dimension three

Astra Persistent in the repository, five hours, cores 0–3, 3 GB locally,
cluster available. Follow [LANE](../../rules/LANE.md) and
[COMMON](../../rules/COMMON.md).

## Question

Can a noncircular closed embedded axis in [Question 1 with pressure](../../OPEN_QUESTIONS.md#L25)
carry a **nonzero degree-one transported pair** when the differential field
of axial Taylor data has transcendence degree **three** over $\mathbb C$
at a real point?

Use the smooth Euclidean filling, pressure nonconstant somewhere, a
definite transverse Hessian of a smooth flux label of this filling and
nonconstant strength on every regular torus in one primitive phase
$\theta=\vartheta_B-N\varphi_B$. Take a constant nonzero integer
$w=\iota-N$ near the core. Use [X152's smooth disk and equations](../X152/axis.md#1-necessary-rows-directly-from-the-embedding)
in toroidal flux $\psi$, with curvature $k>0$, $B_0=\eta=1$, $I_0=0$,
$l=g\varphi_B$, $D=d/dl$, $n=w/g$, $u=e^{il/g}$. All transform
derivatives vanish. Keep common real profiles, arbitrary axial pressure
derivative with respect to flux, and both phases. Assume neither
reflection symmetry nor a flux profile for the parallel-current
coefficient.

After mean gauge the extra terms of the radial covariant component
$\beta$ at degree $j$ are
$$
 (2\psi)^{j/2}\sum_m(a_{jm}\cos m\theta+b_{jm}\sin m\theta),\qquad
 D(a_{jm}+i b_{jm})=imn(a_{jm}+i b_{jm}),
$$
with $0<m\le j$, $m\equiv j\pmod2$. Require $a_{11}^2+b_{11}^2>0$.
Retain **every later harmonic** and its effect on the embedding.

## A local target

Can any real Taylor germ solve the forced equations through level six
$$
 D\sigma=-n(1+\sigma^2+k^{-4})-2(\tau-I_2)/k^2,\qquad
 Q_2=C_{32}=Q_3=C_{42}=C_{43}=Q_4=C_{52}=C_{53}=C_{54}=Q_5=0
$$
with $\operatorname{trdeg}_{\mathbb C}\mathbb C\langle k,\sigma,\tau,u\rangle_D=3$?
These levels test $(1,1),(2,2),(3,1),(3,3),(4,2),(4,4)$.
An obstruction from fewer equations also suffices. Choose your route.

X152's accepted [S](../X152/transcendental.md), [T](../X152/vertical.md)
and [U](../X152/signed.md) give the remaining alternatives. With the
first pair present the dimension is two or three. In dimension three
$k,x=-n\sigma,u$ are algebraically independent. Over generic $k,x$ at
$u=\infty$, $p=D\log k+x$ and $Y=\tau-I_2+n/k^2$ diverge with
$Y/p\to\pm i$. U gives three necessary leading forms. The
[pilot](BRIEF_NOTES.md) tests the additional level-five rows and a
first correction in one family. Its deductions are internally checked.

Excluding dimension three would force every surviving first-degree
case into dimension two at every point. That case is separate.
[X159](../X159/BRIEF.md) treats second activation with the first absent.
If full exclusion fails, aim to eliminate a remaining family or exhibit
a genuine survivor and specify what it satisfies. A local finite-order
solution would constrain a proof by jets. A closed axis also needs
periodicity, frame return, zero displacement and embeddedness. An
equilibrium requires the full problem.

Started 2026-12-13 04:58 workstation time. Finish by 2026-12-13 09:58.
