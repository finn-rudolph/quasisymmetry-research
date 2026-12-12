# Continuation through an unfoliated solid torus

X140, R21. CLAIM pending review. This is a second route for the brief,
with a stronger conclusion. Its key point is that a genuine pole of the
witness would force arbitrarily short periods of the strength waveform.

**Theorem.** Suppose a smooth nonvanishing vacuum field is given on a
connected neighbourhood of a compact solid torus, tangent to its boundary.
Only a collar of the boundary needs to be smoothly foliated by invariant
tori. Use the joint Boozer coframe of [continuation.md §1](continuation.md)
for this collar. Suppose either an open subinterval is QS, or infinitely
many QS tori accumulate at a regular torus of the collar. The coprime
pairs can vary. Then $B=c\nabla\phi$ for a nonzero constant $c$, throughout
the connected vacuum region. No magnetic axis or foliation of the interior
has to be supplied.

For an interior limit or an open subinterval, choose one outer torus
in the collar beyond the selected subsequence and take the compact
solid it bounds. For a limit at the
outermost torus the same proof works if the field is vacuum across it
and the collar chart is smooth up to it with nonzero label differential
there. It does not address a missing outer edge.

The theorem uses the nontrivial-$W$ case of
[extremum.md §3](extremum.md), hence the optional rank-one result.
**The pole removal and the identity for the return below use none of
that result.** For a definite filling one can finish from those two
steps by the integer proof and (N) alone, as detailed in §4.

## 1. The same analytic quotient

As in (1), normalize the potential to period $2\pi$ on a generator of the
solid torus. A nonzero period follows even without an axis. Otherwise
$B=\nabla\chi$ with $\chi$ single valued and harmonic with zero normal
derivative, so $\int |\nabla\chi|^2=0$ by integration by parts. The
fibration and its section disk $D$ follow just as before. The boundary
surjects on the fundamental group of a solid torus, as does every torus
in its collar. The section circles there are single circles bounding
subdisks. Use $Y=B/F$ and the area form $\omega$ in (1). All orbits
remain in the compact solid. Thus for every disk point some $d_D f(\cdot,t)$
is nonzero, by the straight-line test. All time derivatives
$\partial_t^j f=Y^j F$ are bounded uniformly in time for each fixed $j$.

Pass to an accumulating sequence of one type as in
[continuation.md §2](continuation.md). The line-field winding proof still
excludes $M=0$. Resonance gives $G=0$ by analytic uniqueness. Then $P$
preserves $f(\cdot,0)$, which is nonconstant on a selected circle and
on nearby circles. Irrational rotations on those circles are impossible,
so the return has finite order on a subannulus by continuity, and hence
throughout by analyticity. Any nearby magnetic orbit is closed. Use
[moment.md §§2–4](moment.md) at that orbit. We have $E,S$ constant
by (12),(14) and $G=0$. The shear (15) has finite order and must be the
identity, giving (16). Hence the orbit is a circle, and (17) yields the
azimuthal field, as in §6 there.

In the transverse case use the Hopf lemma argument of
[continuation.md §2](continuation.md) on an enclosed solid. Choose the
time origin with $W_0\not\equiv0$. On $D$ we have the quotient $V=N_0/W_0$
and the analytic identities (2),(5), by the proof there, using only the
regular collar. We will use (5) for **all** returns. The following argument
works equally well for accumulation at a core whenever those two identities
are available, by (6). It requires a single transverse selected torus on
which to stop the extension.

## 2. Poles are curves, and cannot cross a selected circle

Where the quotient is defined it satisfies
$$
       V f(\cdot,t)=-f_t(\cdot,t),\qquad \operatorname{div}_\omega V=0.
                                                                    \tag{58}
$$
At any disk point choose analytic coordinates $x=f(\cdot,t_*)-f(a_*,t_*)$,
$y$ with $\omega=dx\wedge dy$ as before. Then
$$
       V^x=-f_t(\cdot,t_*),\qquad V^y=g(x,y)+R(x),                 \tag{59}
$$
where $g$ is analytic and $R$ is a quotient of one-variable analytic
functions. Indeed integrate $\partial_y g=-\partial_x V^x$ and take
$R=V^y-g$ on a horizontal line with nontrivial denominator. The second
identity holds in a nonempty patch and hence throughout the rectangle
after clearing both denominators. Thus after filling the removable
zeros the only possible singularities are genuine poles on smooth
analytic curves $x=\mathrm{const}$. They have constant positive integer
order locally and a nonzero leading vector tangent to the curve. The
pole set is closed relative to the open disk, and the analytic extensions
are unique by density.

Let $C$ be any transverse selected circle, with
$f_t+\lambda f_\theta=0$ for its nonzero constant $\lambda$.
At each point of $C$ one can choose $t_*$ with $f_\theta\ne0$, because
the nonconstant angular profile is translated through **all** angles
in potential time. Therefore a pole curve could only meet $C$ transversely.

On the regular part of $C$ we claim $V=\lambda\partial_\theta$ everywhere.
If for some time $W(a,t)\ne0$, this follows from
$X=W(\partial_t+V)$, proved from (58) as in the continuation proof,
and the two annihilations for the selected leaf. This covers even points
where the initial denominator is zero if $V$ extends there. It remains
to check an open subarc where $W(a,t)=0$ for **all** times, since all
other points follow by continuity.

On such an arc $V$ must be tangent to $C$. In fact the local $V$-flow
$\varphi_s$ gives $f(\varphi_s a,t)=f(a,t-s)$ and the same shift for
$G=f f_t$. Thus it preserves the locus of simultaneous vanishing of
$W(\cdot,t)$ for all $t$, since this is the vanishing of
$d_D f\wedge d_D G$ for all $t$. Transversality anywhere on the arc
would sweep an open set in this locus, contrary to $W_0\not\equiv0$.
Tangency and $f_\theta\ne0$ at some time give the claimed value of $V$.
This completes the claim. Now a putative pole transverse to $C$ would
have unbounded values along $C$ approaching it, by (59). This contradicts
the claim on the adjacent regular portions. Hence the quotient is analytic
on a neighbourhood of $C$.

## 3. No closed pole inside

Inside $C$, the poles, if any, form a compact smooth one-manifold without
boundary by §2, hence finitely many disjoint circles. Take one bounding
a disk with no other pole inside. On that open disk
$\iota_V\omega=d\Psi$ has a single-valued primitive by (58). Use smooth
collar coordinates $r,\theta$ with $r>0$ inward distance to the pole,
and write $\omega=D_*dr\wedge d\theta$, $D_*>0$ smooth. If the pole
order is $m\ge1$, (59) gives uniformly
$$
       V^\theta=r^{-m}(A(\theta)+O(r)),\quad A(\theta)\ne0,
             \qquad V^r=O(r^{1-m}).
$$
Indeed in (59) the vanishing defining coordinate for the pole equals
$r$ times a smooth unit. The leading vector is tangent and nonzero,
and the pole order is invariant under a nonsingular change of coordinates.

Since $\Psi_r=-D_* V^\theta$, the primitive tends uniformly to one
signed infinity at the pole. Every sufficiently extreme level in this
collar is a whole closed graph $r(\theta)$ by strict radial monotonicity
and single-valuedness. On such a graph $|dr/d\theta|\le C_1 r$ by
the velocity estimates, so the maximum and minimum of $r$ have bounded
ratio. Consequently the $V$-period $T$ on the graph through any point
of inward distance $r$ satisfies
$$
                           T\le C_2 r^m .
$$
All points sufficiently near the pole on this side lie on these graphs.
By (58), $t\mapsto f(a,t)$ has this period as well. For every $j\ge1$,
$$
       \sup_t |f_t(a,t)|\ \le\ T^j\sup_t |\partial_t^{j+1} f(a,t)|
                  \ \le\ C_j r^{mj}.
$$
Indeed each periodic derivative has mean zero and is bounded by the
period times the supremum of its derivative. The last estimate uses
the compact magnetic solid from §1. For each fixed $t$, analyticity
therefore makes $f_t$ zero in a neighbourhood of the pole, for example
by Taylor expansion on the straight inward normals. Thus $G=0$ everywhere,
contrary to a transverse selected leaf. No poles remain inside $C$.

## 4. The magnetic return is a time map of the witness

On the closed disk bounded by $C$, the analytic $V$ is tangent to its
boundary, complete and area preserving. By (2) the return $P$ commutes
with this flow. The map
$$
                 Q=P\circ\varphi_{2\pi}
$$
preserves area, maps this disk to itself and preserves $f(\cdot,t)$
for every $t$ by the seam and (58). It therefore preserves $G$ as well.
It has **finite order**. Indeed $W_0$ is nonzero on some interior open
patch, so $(f(\cdot,0),G(\cdot,0))$ is injective on a smaller open
patch there. Some positive iterate of this patch by $Q$ overlaps itself
by finite area. Thus $Q^k$ fixes an open set by injectivity, hence the
entire disk by analyticity.

In fact $Q$ is the identity. Brouwer gives a fixed point. Its derivative
there has finite order, preserves area and fixes a nonzero covector
$d_D f(\cdot,t_*)$, so is the identity. Averaging a centred chart over
the finite order action gives an invariant chart with invertible
derivative, hence $Q$ is locally identity. Even at a boundary fixed point
the maps extend to a neighbourhood for these finitely many times and
the argument applies on the disk side. Analytic continuation finishes.
We conclude
$$
                   P=\varphi_{-2\pi}.                              \tag{60}
$$
On $C$ this also gives $N/M\in\mathbb Z$ in the marking of §1,
so $|M|=1$ without any core assumption. It is the **same** assertion
for any other selected circle inside, in a common marking where
regular coordinates are available.

On the disk take $d\Psi=\iota_V\omega$ and put $u=\partial_t+V$.
The primitive descends because of (60), and (58) gives all the
normalized pair identities (4). The primitive is constant on $C$
and nonconstant inside, since $V$ is nonzero on $C$. It therefore
has an interior extremum. At any such point $V=0$ and (60) gives a
closed embedded magnetic orbit after one potential turn. Along it
$u$ is parallel to $B$, and $\Psi$ has a transverse local extremum,
possibly non-strict. But $W$ is not identically zero in any neighbourhood
of that orbit by analytic continuation. This contradicts
[extremum.md §3](extremum.md), proving the theorem.

### Shorter endpoints when a definite filling is present

* In case $P^q=1$, (60) makes $V$ the generator of a periodic action.
  At an interior extremum its linearization generates a periodic
  area-preserving representation in dimension two. This representation
  is nontrivial. Otherwise averaging a centred chart as above, now over
  a period, gives an invariant local coordinate system and $V$ vanishes
  on an open set. After a linear change the representation is a nonzero
  rotation, by averaging an inner product. Consequently the derivative
  of $\iota_V\omega$ at the fixed point is definite, contradicting (N).
  This endpoint uses **no** Hessian hypothesis on the supplied label.
* In case of dense irrational radii, $\Psi$ is invariant under $P$, hence
  constant on every supplied circle by continuity. Thus
  $V=\lambda(s)\partial_\theta$ and $\lambda+\iota$ is one integer by
  continuity and (60). With a definite filling use the smooth action
  from [continuation.md §1](continuation.md). A nonzero $\lambda(0)$
  contradicts (N) and the zero value gives exactly
  [the standalone integer theorem](moment.md).

Thus for the original A and B under the definite-label hypothesis, §§1–4
above through (60) and these two shorter endpoints form a second proof.
They do not use the rank-one algebraic arguments or the Fourier removal at
waveform zeros in [periodic.md](periodic.md).
