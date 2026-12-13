# X152 · Closed-line current defect

**Main results, CLAIM.** In the definite smooth disk with nonzero
constant rational phase speed and nonzero leading strength variation,
degree one or two must activate to break rotation. A nonzero tested
jet requires transcendental curvature of a rather specific kind
even then. I found no nonsymmetric equilibrium. All new proofs and
computations below are internally checked. They need independent
review, including the transfers from the particular equations.

* **[V, cubic transport](cubic.md).** The algebraicity proof of
  [X153](../X153/REVIEW.md) extends to a particular $C_{43}$
  residual which is any fixed real Laurent polynomial in $e^{inl}$,
  with $Q_2,C_{32},Q_3$ still particular. This includes degree
  three at both indices 1 and 3 together. The modified boundary
  identities are exact over $\mathbb Q$ through order eleven.
  The fast equilibrium uses an irrational extreme-frequency test
  from two more coefficients. See [clockP](clockP.txt),
  [replay](recheck.txt), [secondary points](resonance.txt),
  [norm](normcubic.txt), [fast](fastcubic.txt) and
  [fast replay](fastreplay.txt). The endpoints follow the
  [X158 pilot](../X158/BRIEF_NOTES.md). X158 has a
  [parallel proof](../X158/algebraicity.md) with a different final fast test.
  V plus D and
  the no-early-pairs part of J excludes cubic transport at level
  six *without* an algebraicity assumption. This covers $q=3$.
* **[R, algebraic exclusion with all phases](theorem.md).** At
  level $L\ge6$, an active degree $j\le L-2$ forces both $k,Dk$
  and $k,u$ to be algebraically independent as Taylor series at
  **every** real point. Here $D=d/dl$, $l=g\varphi_B$,
  $u=e^{il/g}$, $n=w/g$ and $w=p_*/q$. This handles $q=1,2$
  including their first allowed modes, all phases, arbitrary
  torsion and fixed real profiles, and constant curvature at even
  one Taylor germ. The argument is independent of V.
* **[S](transcendental.md), [T](vertical.md), [U](signed.md).**
  With such a jet, $k,x,u$ are pairwise algebraically independent
  for $x=-n\sigma$, and $D^2k$ is transcendental over $\mathbb C(k)$.
  The differential field has transcendence degree two or three.
  In dimension three all three $k,x,u$ are independent, but at
  every place above $u=\infty$ over generic $k,x$ the two components
  $p=D\log k+x,\ Y=\tau-I_2+n/k^2$ diverge with $Y/p\to\pm i$.
  U gives a short explicit list of leading coefficients and strict
  upper bounds for the second and third pairs there. It also
  covers certain bounded-tilt places in dimension two.

The assumptions in [A](axis.md) and [R](theorem.md) include
positive curvature, a smooth Cartesian Boozer disk in toroidal
flux with smooth profiles, a common primitive phase, nonzero
linear strength variation and zero transform derivatives. The
computations use axial strength and linear variation normalized to
one. There is no pressure-gradient sign or reflection hypothesis.
No extension to an arbitrary singular core, to $w=0$ or across a
change of phase is asserted.

## Implications and order of review

On a closed embedded axis in this disk, when the first two pairs
are absent V reduces the actual problem to
[X151's accepted P6 theorem](../X151/REVIEW.md) including unrestricted
degree four. The same reduction holds under any of the curvature
or tilt obstructions R and S. This gives a circle. For actual fields
in their common scope, [X154](../X154/REVIEW.md) and
[X155](../X155/REVIEW.md) then give one Euclidean rotation for
the field and foliation throughout the tube, and $h=0$ there.
Taylor vanishing alone cannot rule out a smooth flat defect.
Spatial closure is used only in passing from constant axis data
to the circle in these implications.

Review V and its restricted algebraic dependency first. For $q=2$
the relevant algebraic result is already J, for $q=1$ with first
pair absent L, with first pair present R. The papers link the
individual computations, commands and dependencies. The following
is a reading order.

1. [A](axis.md) and [B](fourier.md) exclude nonconstant finite
   Fourier $k^2$ with $k^2\tau$ of no higher degree through six.
   This includes finite spectra of the complex Bishop curvature
   up to a common spin, without a tilt ansatz. These are shorter
   standalone obstructions. [meridian.py](meridian.py) derives
   the forced recurrence from dot products, retaining the radial
   delay. [check.py](check.py) with the compare option gives
   [exact agreement](check.txt) against Q5's Cartesian disk on
   free jets. [transfer.txt](transfer.txt) includes the changed
   lower rows and subtractions.
2. [D](algebraic.md) and [the rates](rates.md) put the arclength
   exponential algebraic over the curvature differential field
   given a tested nonzero mode at level four or later.
   [E](clock.md), [F](components.md), [G](directions.md) use the
   two early oscillators in the polar flow. By level five the
   exponential is algebraic over $k,Dk,D^2k$ and the dimension
   is at most three. These dimension arguments are not needed
   for V or for R.
3. [B](fourier.md), [C](spin.md), [H](vanish.md) and
   [I](poles.md) treat places above $u=0,\infty$. With algebraic
   curvature and a tested jet there must be a curvature pole at
   *every* such place. Four types survive the local level-six
   comparison. [J](global.md) compares them with ordinary places,
   transferring X87 and X151 at the specific weights retained in
   the forced equations. At full divergent spin the third harmonic
   has a leading coefficient fixed by the second. This already
   eliminates all tested jets at $q\ge2$ on algebraic curvature.
4. [K](sinusoid.md), [L](mixed.md) add the simultaneous second
   and cubic case at $q=1$. [M](firstplaces.md) and
   [N](ordinaryfirst.md) transfer and eliminate ordinary curvature
   poles with a first pair present. [P](branch.md) fixes the
   exceptional first correction, [Q](exception.md) removes the
   two exceptional finite-place profiles, and [O](regular.md)
   gives the final contradiction in [R](theorem.md).
   S, T and U describe what is left beyond this exclusion.

Each new statement above is a **CLAIM** with exact internal
computations where indicated. The large finite-field dimension
bounds in F use one-sided rank specialization with separate lower
bounds. Matrix products in V are checked in characteristic zero.
No result relies on a numerical closing tolerance or an unverified
prime-slice lift.

## Structure and what failed

**Interpretation (heuristic).** The angular freedom is very small
after enforcing the differentiated Euclidean equations. A cubic
pair can supply a missing coefficient of the scalar compatibility
equation at a resonance, but the surrounding coefficients force
the wrong frequency. The two earlier degrees enter the evolution
itself. The phase is recovered algebraically from the lower geometry,
and the only large-component direction left in dimension three
has cancellation of the complex quadratic norm. This makes the two
signed components more useful than independent pole bounds.

* Nonzero transport really can pass the first levels. The
  [brief pilot](BRIEF_NOTES.md) has a level-four closed control
  with a second pair. Some local pole cancellations also occur,
  including the half-speed degree-four cancellation in I.
  Neither is evidence of a surviving orbit at level six.
  A and B rule out the conic and finite-spectrum extension routes
  with their stated hypotheses. This gives no obstruction to
  arbitrary transcendental curvature by those routes alone.
* Using the old zero residual at the signed boundary would discard
  a free coefficient at order five in V, and using it at the fast
  point would discard the seventh coefficient. The replacement
  identities in V are needed. The first smaller matrix searches
  at weights 14 and 15 did not give the desired products modulo
  65521. Raising each by one and computing through eleven worked.
  The full rational bases tried in some intermediate angular
  eliminations timed out. One-sided rank and explicit ideal
  memberships in E, F, G replaced those attempts. No timeout is
  used as a negative mathematical result.
* The active first pair changes the ordinary pole analysis even
  at finite curvature. An early rational-function trial incorrectly
  dropped a constant and an initial linear-pole count missed a
  scale factor. [N](ordinaryfirst.md) uses residues and the
  corrected exact checks. The earlier trials are superseded.
* At dimension two, a pole of tilt over generic $k$ at
  $u=\infty$ has not been excluded. Assuming torsion algebraic
  over $k$ did not by itself close the subcase $p=o(x)$.
  The bounded-tilt result U still has an exceptional shifted
  value. At dimension three the signed balances are only necessary.
  No actual moving solution beyond the known short controls was
  obtained.
* The denominator alone no longer distinguishes all open cases.
  On the present claims the least active pair is $(2,2)$ for
  $q=2$, or $(1,1)$ or $(2,2)$ for $q=1$. At $q=1$ a second
  activation can coexist with both cubic harmonics. A reduction
  dropping one phase, switching on shear or prescribing the
  tilt would leave part of this question open.

**Tool caution.** [satcheck.py](satcheck.py) and
[output](satcheck.txt) demonstrate that workstation Singular 4.4.1
returns the ideal from sat directly. Indexing by 1 takes just its
first generator. I reported this and used no such inference in
the proofs. This diagnostic alone says nothing about an older
calculation on a different installation.

## Focused next steps

1. **Second activation, $q=2$ first.** [Lemma W](quadratic.md)
   is a new partial claim with exact checks of the two new
   sources and both rational mixed products. At X153's signed
   section the second oscillator adds a projected source $U$ with
   eigenvalue eight. Order four loses its monic relation but
   order five supplies a replacement where the leading tilt
   slot is nonzero. All reduced branches of the section germ
   through $P_*$ have $U=0$. In the divergent norm case of
   dimension three this forces $x=X/p=0$ on the section. Either
   the component projects to the angular graph or the additional
   oscillator direction is generically nonzero at $X=\pm in$.
   I would spend a 4–6 hour local lane on that direction and the
   lift of the angular graph. At generic nonzero $J_*$ use
   $X=nE_*/J_*$ and $C_*/J_*=\pm i+O(r^6Y^2/J_*^2)$, preserving
   the signed Riccati equation for the first departure. Test
   normal derivatives of the quartic and the degree-lowered $N$
   with these extra columns, and at the fast point use the
   regular singular grading of V with $c_2,d_2$ retained.
   X153's original lift has fewer variables. W only addresses
   one section. The bounded-norm and unbounded-tilt cases need
   separate work. [quadraticChart.py](quadraticChart.py) and
   [quadraticP.py](quadraticP.py) give starting equations.
2. **Degree two at $q=1$.** In a second 3–5 hour lane add both
   cubic harmonics to W. Differentiate the entire second
   residual of (1) there with the operator of V, *after* adding
   the second-pair change. Keep the cubic amplitudes coupled to
   the second phase. For instance if $e^{inl}$ grows, the square
   of a growing third harmonic divided by the cube of the
   growing second is constant. This gives an additional algebraic
   relation at the section. Test the same slot products and
   secondary equilibria, with the order-five resonance permitted.
3. **First activation, $q=1$.** I would first target dimension
   three over generic $k,x$ in a separate 5–8 hour lane.
   [U](signed.md) starts with only three leading families.
   For the critical first pair the leading velocity is $B(s)/k^2$
   and the norm contains the forced $Za_*/(48U)$ term in U's
   notation. Use $s=x-jn/k^2$ as the independent parameter and
   $Ds=s^2+n^2+2jn(p-jY)/k^2$. At the next order derivatives of
   $B,C$ in $s$ enter. Compare the first new terms of all three
   level-five residuals against those same derivatives, retaining
   both possible later harmonics. For the subcritical first
   pair start from the linear variation of the unforced signed
   forms in [signed.py](signed.py). A separate 4–6 hour lane
   could handle the two-dimensional unbounded-tilt case by
   expanding first in the exponential at generic curvature and
   using $p/x$ as the scale discriminator. This avoids a
   full seven-state elimination with two oscillators.
4. **Review.** The fastest independent verification would start
   from Q5 free jets and reconstruct the changed columns and
   X151 subtractions. Split the algebraic transfer at J, L and R.
   The final first-pair cases M through Q require their own
   review even if the cubic and second-pair results are accepted.

These are estimates for individual lanes using one local heavy
process, 2–3 GB and the existing exact packages. If a new mixed
matrix grows much larger, send its rational solve and product
verification to the cluster with two pivot-selection primes.
**No unfinished runs or pending cluster requests.** All final
programs have terminated and their output files have been checked.
The early exploratory timeouts described above are superseded.
