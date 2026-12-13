# X160 · First-degree transport in dimension three

**No, subject to referee review. CLAIM, internally checked.**
Under [the brief](BRIEF.md), a nonzero degree-one transported pair
forces transcendence degree **two** at every real Taylor germ through
level six. In particular there is no dimension-three germ of the
proposed kind, closed or otherwise.
[Proof](proof.md) · [Internal audit](audit.md) · [Reproduction](verify.txt).

I use the dimension and initial clock-pole results of
[X152 S](../X152/transcendental.md),
[T](../X152/vertical.md) and [U](../X152/signed.md) as allowed in
the brief. After those inputs the obstruction uses the tilt and
$Q_2,C_{32},Q_3,C_{43}$ with their derivatives. Both phases are
retained, including the quadratic and both cubic pairs where they
enter. The later harmonics are free. The profiles, in particular
$p_\psi(0)$, are unrestricted in the new argument. I did not use
the other lane's dimension-three proof.

## What was established

* **CLAIM.** The [matching lemma](continuation.md) follows a joint
  initial tuple of algebraic functions from a clock pole to a
  curvature pole. It uses the finite Newton polygon subdivision
  for monomials in the tuple and a finite interpolation argument.
* **CLAIM with exact checks.** At intermediate growth rates the
  [leading equations](scales.md) have two first integrals.
  [Proposition 2](decreasing.md) restricts decreasing speeds to
  three explicit families. [Proposition 3](exceptional.md)
  excludes the two limits in which a component could cancel and
  the path could change direction. It uses a frozen jet calculation,
  with an Euler residue for one tie and second-order projected
  equations for the other.
* **CLAIM with exact checks.** [Proposition 4](plateau.md)
  controls the constant speed exponent even when the first harmonic
  exceeds its initial bound. Every surviving path reaches
  [Proposition 5](fast.md). The pole there forces $2x^2+n^2=0$
  for the limiting tilt $x=-n\sigma$, impossible at generic tilt.
* **Supplementary CLAIM.** The critical first pair of U is also
  impossible by [a separate argument](critical.md) using three
  rows after U. At loss $2-\gamma$ the augmented determinant
  on the $K^6$ coefficient is $-512/9$.
* **Exact rational computations, internal.** [audit.py](audit.py)
  and [cartesian.py](cartesian.py) reconstruct the Cartesian input
  equations, check reduction identities by descending arclength jets,
  and match the leading equations and all nineteen needed frozen
  prolongations by differentiating before truncation.
  [classify.py](classify.py) multiplies out explicit polynomial
  certificates over $\mathbb Q$. [structure.py](structure.py),
  [certificate.py](certificate.py), [fast.py](fast.py) and
  [critical.py](critical.py) verify the other algebraic identities.
  The mathematical inferences still need independent review.

From the repository root run

    SW_THREADS=1 swarm/sw run X160 -u swarm/X160/verify.py --compare

The [six checks](verify.py) all passed and matched the saved
transcripts. Omit the comparison flag to check just the identities
if a different engine version prints equivalent polynomials in a
different format. One process under the standard 3 GB cap sufficed.

## Scope, interpretation and limitations

**Heuristic.** Local compatibility at a fixed pole can conceal the
obstruction. Different leading families at small curvature relative
to the speed lead to the same incompatible large-curvature pole.
The useful extra datum in dimension three is the free tilt
coordinate at that last pole. It need not remain free in dimension
two. There is no inference of an actual moving dimension-two axis,
periodicity, spatial closure, or an equilibrium.

The first correction at generic curvature did not close the
subcritical cases. Homogeneous speed corrections survive in the
leading equations. Even after changing scale, the affine family
solves those equations exactly. Merely substituting it gives no
contradiction for the exceptional limits. In the $d\to1$ case
linear sensitivity vanishes in the three decisive rows, and the
remaining linear test can also cancel at $\beta=m$. The second
variation and the combination $\mathcal M_4+5\mathcal M_3/2$
at the conic test point resolve this. In the small-$R$ calculation
for $(b,s)=(1/2,1)$, $\kappa=0$, a trial requesting first powers
of all three targets failed. The final certificates prove fourth
powers suffice, which is enough for field-valued coefficients.
No minimality of the powers is claimed.

## Suggestion for the separate unbounded-tilt lane

**Conditional calculation and proposed test, no exclusion claimed.**
In dimension two use $k,\xi=u^{|w|}$ as the independent variables,
$E=k\partial_k$, $I=i\,\mathrm{sign}(w)$, and the original
$p=D\log k+x,\ Y=\tau-I_2+n/k^2$.
At generic $k$ let $x\sim \xi^\nu X(k)$ with $\nu>0$. If
$p/x\to P$ is finite and $Y=o(x^2)$, the Riccati equation with
$D=(p-x)E+I n\xi\partial_\xi$ gives
$$
                    (P-1)EX=X .
$$
In particular the difficult $p=o(x)$ case forces $X=B/k$ with
$B\in\mathbb C^*$. Try $\Theta=kx\xi^{-\nu}/B$ as the perturbation
variable. There is an exact cancellation of the largest tilt in
$$
 D\log\Theta=p+\frac{n^2(1-k^{-4})+2nY/k^2}{x}-\nu I n .
$$
For example with $p=O(1)$ and $Y=O(x)$, put $t=\xi^{-\nu}$,
$p_0=\lim p$, $T_0=\lim Y/x$. Lower fractional powers of
$\log\Theta$ below $t$ have $E$-constant coefficients by induction,
since $tD$ acts initially by $-(B/k)E$. Taking the constant term
of the unscaled equation gives the exact differential condition
$$
    -B\,d([t]\log\Theta)
          =\big(p_0+2n T_0/k^2-\nu I n\big)\,dk .
$$
The coefficient on the left is algebraic on the curvature curve
by formal expansion at $\Theta=1$. I would test the residues of
the right side at all poles of the leading $p_0,T_0$ from the
forced equations, including the places over zero and infinity.
For sublinear divergent $p$ use the first nonconstant correction
of $\Theta$ instead. The assumptions here do not cover
$Y$ of order $x^2$ or larger. I would budget 2–4 local hours,
one core and 3 GB, for the first residue and leading-balance tests.
This problem is reserved to another lane.

For review of the dimension-three result I would prioritize the
joint matching argument and the error estimates in Proposition 3,
then reconstruct the coefficient tests at the two ties. A few
hours of mathematical review and one local process for the checks
should suffice for an initial audit.

**No unfinished runs and no cluster requests.**
