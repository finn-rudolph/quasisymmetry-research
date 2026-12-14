# A transverse planar-linked trace determines the analytic field

**CLAIM for review.** In [linked.md](linked.md) the restriction of
$B$ to a single transverse angular QS torus determines the field
uniquely among analytic equilibria with planar trajectories on
a collar and pressure constant on the selected torus. The given
field satisfies the filled planar hypotheses of linked.md.
No prescribed agreement of pressures, currents, spacings, or
surfaces off the torus is needed. Only the common connected domain
of definition containing the torus is intended for uniqueness.

In particular any physical rotation preserving the torus and
its magnetic trace extends to a symmetry of the field locally
and wherever the comparison fields extend together. For a full
circle of rotations this gives a commuting Euclidean rotation on
the connected analytic domain, by continuation of the Lie bracket.
There is no accompanying assertion that a given degenerate family
of labels must be preserved.

## Proof

Use coordinates $(s,t)$ on the selected torus as in linked §2.
With $x$ the position, write $B=x_t,\ K=B\cdot x_s\ne0$ constant
and $u=|B|$ nonconstant along each orbit. The plane normal $n$
is constant along each line and the scalar $h=n\cdot x_s$ is
affine in the plane position along that line. It has at least
two distinct zeros by the nonzero winding in linked §1. In fact
any nonzero section displacement has that property, since its
pairing with the rotating row takes both signs. Intrinsically
$x_s$ varies the line since phase is transverse.

Write $r$ for a regular local torus label for $B$, with the
selected torus at zero, so $Br=0$ on a collar. On the torus
$$
                    \nabla r=D(s) B\times x_s,\qquad D\ne0 .
$$
Indeed $D$ is constant along each line. The time-transported
variations of the section and of an initial transverse displacement
with $dr=1$ give a constant volume determinant by $\operatorname{div}B=0$.
This gives the displayed formula, independent of the phase choice
of the transverse variation.

Let $\widetilde B$ be the other field with the same trace, and suppose
inductively
$$
             B-\widetilde B=r^k b+O(r^{k+1}),\qquad k\ge1 .
$$
All orders are in smooth coordinates, so coefficient functions on
the torus can be differentiated tangentially. Divergence implies
$b\cdot\nabla r=0$. Write
$$
                     b=\alpha B+\beta x_s .
$$
The unit normals to the two families of planes may be chosen
smoothly and consistently at the torus. They satisfy
$n-\tilde n=r^k w+O(r^{k+1})$. To see the order, mark three
noncollinear points along a common line by fixed finite flow times.
The two flows starting at a common nearby point differ by $O(r^k)$
for these times, by the smooth ODE estimate and $Br=0$. The plane
normal from those three marked positions is a smooth function
of the positions in a neighborhood. Covering the torus by such
neighborhoods gives the assertion with the orientation fixed from
the common trace.

Taking order $k$ of $D_B n=0$ and $n\cdot B=0$ for the difference
of the two solutions gives
$$
                    w_t=-\beta n_s,\qquad w\cdot B=-\beta h .
$$
Here $n_s$ is constant in $t$. On a lift of the time interval write
$\chi_t=\beta$ and $w=a-\chi n_s$ with $a$ a constant vector along
that line. Then $n_s\cdot B=-h_t$ since $n\cdot B=0$. Hence
$$
                     (\chi h)_t=-a\cdot B,\qquad
                     \chi h=a_0-a\cdot x .
$$
The right side is affine in the orbit plane and vanishes at the
two distinct zeros of the nontrivial affine $h$. Thus it is a
constant multiple of $h$ on that plane. This forces $\chi$ constant
along the line, by density of $h\ne0$ (the line is analytic and
not straight). In particular $\beta=0$.

Finally $J-\widetilde J=k r^{k-1}\nabla r\times b+O(r^k)$ and
$[B,J]=[\widetilde B,\widetilde J]=0$ by force balance and the
divergences. Since $\widetilde J$ is tangent to the common torus,
$[B-\widetilde B,\widetilde J]=O(r^k)$. Tangency follows from
$\widetilde J\times\widetilde B=\nabla\tilde p$ and constant trace
of $\tilde p$, including points with zero gradient. At order $k-1$
we therefore get on the torus
$$
                 [B,\nabla r\times b]=0,\qquad
                 \nabla r\times b=D\alpha(u^2x_s-KB).
$$
The bracket is intrinsic since the two vector fields on the torus
are tangent and $Br=0$ throughout. Thus $\alpha K$ and $\alpha u^2$
are both constant in $t$ because $x_s,B$ commute. As $K\ne0$ and
$u$ is nonconstant, $\alpha=0$. This proves the induction. All
Cartesian derivatives of the difference vanish on the torus and
the conclusion follows by real analyticity.

The affine argument only requires the two zeros, not their
simplicity. The induction applies to any such planar trace with
the stated commuting coordinates and speed condition.
