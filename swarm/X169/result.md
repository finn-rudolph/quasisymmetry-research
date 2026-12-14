# X169 · Two angular QS tori in one analytic filling

**Partial rigidity results. The general question remains open in both versions.**
I found no nonsymmetric pair. My main conclusions are the following,
all **CLAIM** pending independent review.

* **Individual planar trajectories, without any smallness.** One
  resonant angular QS torus forces the azimuthal vacuum. In vacuum
  even one angular torus of either type suffices. For general current
  the only planar exception is a transverse QA torus with transform
  $\pm1$, subject to further restrictions below.
* **Thin multiple covers.** No pair in the entire translated-section
  cable limit of [cable.md](cable.md), including X144's resonant
  cable. This is an actual neighborhood theorem, with free shapes,
  no expansion or convergence rate, and no separation assumption.
* **Closed-line pressure cylinders.** In the chart and profile range
  of [pair.md](pair.md), containing both X148 pressure mechanisms,
  equal helicities force an actual rotation at **all sizes** near
  the limiting cylinder. With independent helicities the same is true
  up to size $O(\sigma^{1/3}\log^{598}(1/\sigma))$ in $C^{2000}$.
  Without monotonicity, up to slope $30-12\sqrt6$ every power
  exponent above $1/5$ suffices, and up to slope $16-4\sqrt{15}$
  every positive power suffices.
  Higher-amplitude restrictions and sharp obstructions to continuing
  formal examples are in §§3–4.
* **Force-free rapid spin.** In the jointly analytic branch class
  of [rank.md](rank.md), with nonzero leading bending and
  $\kappa=O(\sigma)$, every pair forces a true rotation. This
  includes all spectra, both resonances, mixtures and arbitrary
  nested Jordan sections in a compact subdisk. Variants without
  parameter regularity are in §5.
* **The bare harmonic disk test admits nonmonomials** at every
  radius ratio, even with $P'(0)\ne0$. The examples have winding
  zero and fail physical spacing. A compulsory second harmonic
  in the equilibrium rules out all nonmonomial leading data for
  two separated transverse circles, including high windings.

In each symmetry conclusion the Killing field is a Euclidean
**rotation commuting with the magnetic field**, and hence prohibited
in the brief. Statements about preservation of particular levels are
given below. All written proofs linked here are in this directory.
The **exact** grade applies only to the indicated computations.
I have internally checked the work. I have no independent referee
verdict. There is no candidate for a field acceptance test.

## 1. Planar lines

[planar.md](planar.md) assumes just the hypotheses of the brief
allowing symmetry, and
$$
          \det(B,D_B B,D_B^2 B)=0
$$
on **some nonempty open subset**, with $D_B=B\cdot\nabla$.
Analytic continuation, completeness and nonvanishing make each
trajectory planar, possibly in its own plane. All lines close.
A single resonant angular level then forces $B=c\nabla\phi$
in a fixed rigid frame on the entire connected filling. **All**
the supplied levels are preserved. Neither a plane foliation nor
pressure monotonicity is assumed.

The two normal-to-plane variations of a closed line are affine
functions of its position. On a resonant level the pressure
gradient vanishes. The planar support function evolves by an
inverse curvature equation, giving Gaussian decay of its Laurent
coefficients at an interior time. The affine variations and
the divergence and current equations give a second identity
incompatible with the growth of that series except for circles.
A Taylor induction propagates the resulting azimuthal patch.

[linked.md](linked.md) treats a transverse level. The affine
normal row winds with degree $0,\pm1$ along a line. The signed
area formula forces a phase circle on which the in-plane normal
component of the section variation vanishes everywhere. Comparing
windings on that circle forces QA and linking $\pm1$. The map from
lines to oriented normals has full rank on the enclosed disk and
no two distinct lines have parallel planes. If current vanishes
even **just on that level**, a critical surface of total pressure
at any curvature zero gives a speed minimum. This forces convexity,
and the normal transport equations then have a strictly signed
period derivative, a contradiction. Thus a planar vacuum needs
only one QS level for the global conclusion. For any pressure and
current the planar cases of (I) and (C) coincide.

Further nonperturbative results, all **CLAIM**:

* [planes.md](planes.md) gives height independence and vacuum
  even **without** QS if $B\cdot e=0$ on an open set for a
  fixed nonzero $e$. [turning.md](turning.md) gives the global
  azimuthal conclusion from one angular torus with a local
  foliation by planes tangent to the field, allowing the planes
  to turn.
* [circular.md](circular.md) excludes a transverse level with
  circular magnetic lines on that level and individual planar
  lines in the filling, for any current. [unique.md](unique.md)
  proves that the magnetic trace on any such planar-linked
  transverse level, also noncircular, determines the analytic
  field among planar-line equilibria on a collar. Hence a
  continuous symmetry of the trace extends to the field.
* Suppose in common transported phase and flow time the orbits
  of one transverse level in the planar family are congruent
  as parametrized curves. A nonsymmetric trace requires an
  irreducible algebraic plane profile of degree **3 through 16**,
  at most 11 at zero pressure gradient. Above degree 4 (3 at
  zero gradient) there are extra pencil conditions on the
  lines of vanishing normal displacement. It also needs a
  moving pivot, variable body rate and nonproportional affine
  normal speeds after the normalizations in
  [pivot.md](pivot.md). See [congruent.md](congruent.md),
  [tilt.md](tilt.md), [pivot.md](pivot.md),
  [algebraic.md](algebraic.md), [degree.md](degree.md),
  [ellipse.md](ellipse.md). In particular the translated
  rotation alternative of [X170 rational (2)](../X170/rational.md)
  cannot be nonsymmetric with these **additional planar** hypotheses.
  The rotation conclusions preserve the selected torus. In
  general they make no claim about all other constant-pressure
  labels.

I do not know how to deduce congruence from equal speeds. In
arclength the tangent angle obeys
$\theta_s=(a'/\theta')'+a\theta'$ away from zeros, with $a=K/u$
fixed by the common speed and primes denoting arclength derivatives.
The apparent parabolic direction changes at speed extrema.
Noncongruent planar QA with current and the algebraic cases above
remain open, as do general nonplanar orbits.

## 2. The cable result

For a fixed positive integer $m$ use an embedded product on a
fixed round label disk with action period $2\pi m$,
$$
 X=e_R+\epsilon E U+\epsilon e_\phi W,\qquad E=(e_R,-e_z),
 \quad B\circ X=a(y)X_\tau/|X_\tau|^2,\quad a>0.
$$
Suppose $\epsilon\downarrow0$, $U\to y+c(\tau)$ and
$W\to W_0(\tau)$ through 120 derivatives. Assume the full nested
MHD filling there or the force-free alternative of
[cable §1](cable.md). Allow any two nested smooth Jordan sections,
including sections moving to the rim, merging or shrinking to a point.
The period submersion forces constant pressure in the full filling
and excludes transverse angular levels. Two resonant levels require
$$
                 c_1''+c_1=0
$$
after subtracting the mean. For $m>1$ this contradicts embedding
of the different strands. For $m=1$ this is only a necessary condition.

Here a blowup of the largest low spatial jet of the oscillatory
log strength would give a harmonic polynomial of degree at most
four. The maximum principle and the signs on diameters of nested
loops exclude it. Thus enough actual derivatives are small to
compute the next Laplacian on the whole outer section. It tends
after rescaling to $2(c_1''+c_1)$, which must vanish by the
interior zero. For [X144](../X144/construction.md) it is
$-10\cos(3\tau/2)$. This gives isolation over the original disk
and a sufficiently short exterior collar as in cable §5. No
spatial analyticity of that construction is inferred.

## 3. Near the closed-line pressure cylinder

Here and in §5 the rapid-spin chart is
$$
 \epsilon=\sigma\kappa,\quad m^2\epsilon^2=\kappa,\quad
 t=m\tau,\quad X=e_R+\epsilon E U(y,t)+m\epsilon^2 e_\phi Z(y,t),
 \quad V=X_\tau,\quad h=|V|^2 ,
$$
with positive parameters tending to zero, integer $m$, one-turn
action and $2\pi$-periodic fast components. Use smooth convergence
on the closed scaled disk to $U=R(t)y,\ Z=0$, with $R$ planar
rotation. In the pressure case use precisely the equations and
gauges of [pressure §1](pressure.md),
$F=(h-1)/(2\kappa)$, $S=\Pi F$ (time mean),
$B\circ X=a(S)V/h$, $a\to a_0>0$ smoothly, and the supplied
**pressure levels and spacing** of that chart. Normalize the
outer selected section to the unit circle and use any strictly
smaller inner normalized radius $\xi>0$. The disk can sit inside
a larger equilibrium. Except where noted take
$$
 0\le\lambda=r\partial_r\log a_0(r^2/2)^2\le .63
                 \quad\text{nondecreasing}.
$$
All conclusions below are **CLAIM** about sufficiently near
fields, equivalently exclusions of converging asymmetric sequences
with the indicated properties. Rotation is about the physical
vertical axis and preserves the field and the pressure levels
in the chart. It continues to a connected analytic filling and
preserves all supplied levels there if pressure is nonconstant.

**No size relation, no prescribed waveform.** By
[pair.md](pair.md) version (C) forces rotation. In (I) an
exception needs an inner line $D_p=(-p,1)$, $p=1,2,3$, in true
section and cell-time indices, different from the outer line.
In linking marking this means the primitive reduction of
$(p,m(p+1))$. With primes denoting derivatives in $\log r$, set
$$
 H_p''-p^2 H_p=-\lambda W_p,\qquad W_p=H_p'+p(p+2)H_p,
               \qquad H_p\sim r^p \quad (r\to0).
$$
Necessarily $W_p(1)=0$. A positive limiting inner radius needs
some other $W_q$ zero there. A shrinking one requires $p=1$ and
bending smaller than every power of the first oscillatory gradient
at the centre. See [inner.md](inner.md) and [tiny.md](tiny.md).
For the actual outer waveform generator $(-a,b)$, including
additional period factors, [lattice.md](lattice.md) gives
$1\le |bp-a|\le 3$ for $p=2$, at most 7 otherwise. Nondivisibility
of $p+1$ by this index requires another crossing at **both**
radii. Any fixed positive power size bound leaves only finitely
many possible cell indices.

The [linear estimate](estimate.md) adapts the X148 pressure
inverse to an a priori estimate on already smooth variations,
with endpoint anchors for translations and the three negative
modes. Project relative to the outer line and interpolate to
control arbitrarily small asymmetries. Weighting the projections
by integer determinants handles collisions between doubled modes
and other kernels. A first hidden mode and its forced square
would need zero true traces at both radii unless the inner line
is that mode. In a rotating planar Euler description the square
gives a scalar radial problem with a strictly signed integral.
See [rotating.md](rotating.md), [radial.md](radial.md) and
[wide.md](wide.md). A regular linear mode can have many Robin
zeros, so this obstruction goes beyond linear isolation.

**Size results with independent helicities.** Write size for
$\|U-R(t)y,Z\|$ in the specified smooth norm, in addition to
the stated convergence.

* At $O(\sqrt\sigma)$ in $C^{20}$, [stress.md](stress.md)
  forces both levels QA. This and pair.md cover both X148
  pressure scalings and limiting profiles, including the
  helical crossing above .60.
* At $O(\sigma^{1/3})$ in $C^{2000}$, **all pairs force rotation**,
  without any waveform assumption. See [fourth.md](fourth.md)
  and [reverse §7](reverse.md). At $O(\sigma^{1/4})$ only
  inner $D_3$, outer $D_1$ remain. In this order put $s_i$
  equal to the sum of absolute values of the outer first
  displacement and strength coefficients as in fourth §1.
  One needs $\sigma\le C s_1^2s_3$, $s_1=o(\sigma^{1/4})$,
  $s_3/\sigma^{1/2}\to\infty$ and an outer waveform whose
  $C^{1000}$ norm above frequency
  $c\log(1/\sigma)/(1-\xi)$ divided by $s_1$ tends to infinity.
  See [escape.md](escape.md). Its §4 improves the cubic threshold
  to $O(\sigma^{1/3}\log^{598}(1/\sigma))$ by summing the Fourier
  tail, with any fixed log power possible at higher regularity.
* With size $O(\sigma^\gamma)$ in $C^{20}$ for $\gamma>1/5$,
  [fifth.md](fifth.md) requires $\{p,q\}=\{1,3\}$ for the
  inner line $D_p$ and some Robin crossing $q$ at the limiting
  inner radius. This uses no waveform assumption. The key is
  that the inner waveform from the third harmonic up is cubic
  in the size, even in the presence of an outer high tail.
  With no first-mode crossing at the limiting inner radius,
  fifth §3 also excludes inner 3 for exponents above $1/7$
  and inner 2 above $1/6$.
* [free.md](free.md) removes monotonicity entirely for
  $0\le\lambda\le30-12\sqrt6$, by a new rational matrix
  test for both lower modes. There is no third mode then,
  so common helicities force rotation at all sizes and **all**
  helicities do so at the preceding fifth-order bound.
  For $0\le\lambda\le16-4\sqrt{15}$ even the second mode is
  absent, so only the shrinking flat-bending exception remains
  without a size bound.
* In the smaller range $0\le\lambda\le1/2$ **without**
  monotonicity, [pressure.md](pressure.md) gives rotation
  without a size relation if $\xi$ stays bounded away from
  zero, or the inner line differs from $D_1$, or the helicities
  agree. With smooth convergence and size $O(\sigma^\alpha)$
  in $C^{20}$ for **any** fixed $\alpha>0$, [tiny.md](tiny.md)
  removes the last exception.


## 4. The remaining pressure mechanisms at higher amplitude

For the same monotone range up to .63, any of the following
additional conditions reduces the list to the **two unordered
pairs 12 and 23**.

1. Full smooth expansions of the scaled data in a parameter
   and finite leading bending order $s$, as in
   [polygon.md](polygon.md). No expansion of the inner
   radius is assumed.
2. The relative regularity condition (1) of [wave.md](wave.md)
   on just the outer true $F$ waveform, including fixed finite
   frequency ranges or fixed smooth shapes. The amplitudes
   can tend to zero at arbitrarily different rates.
3. Size $O(\sigma^\gamma)$ in $C^{20}$ for any $\gamma>0$,
   with a fixed analytic strip for the outer true $F$ waveform,
   bounded there by a fixed power of $1/\sigma$. The strip is
   unnecessary if the gap $1-\xi$ is $O(\sigma^\delta)$ for
   any $\delta>0$. See [transfer.md](transfer.md) also for
   a logarithmic frequency cutoff version. The transfer proof
   propagates power estimates in true coordinates over radial
   intervals of length $c/k$ at precision of order $k$, allowing
   a loss of one power on each interval.

Both radius limits must be positive, and each mode needs a
Robin zero at the **other** radius. In (1) the first orders $k_i$
of those modes satisfy
$$
       s\ge3k_1+2k_2\quad\text{or}\quad s\ge4k_2+3k_3 .
$$
In (2),(3) with the first-mode sizes $s_i$ defined by wave §1
the analogues are $\sigma\le C s_1^3s_2^2$ or
$\sigma\le C s_2^4 s_3^3$. In particular in (3) rotation
follows for $\gamma>1/5$. These are necessary conditions.

The opposite signs of the two leading modes are important.
On the signed edge for 13, $-B_+=-2D_1+D_3$ where $B_+=(1,1)$
is bending. The horizontal and vertical integral stress tests at
both levels give a signed cubic comparison, including the mean
shape fixed by pressure spacing. [cubic.md](cubic.md) excludes
inner $D_1$ and forces a long separation in the other order.
[reverse.md](reverse.md) rules out that order too. Stress equality
forces either a long low-slope interval or proximity to an earlier
$D_3$ crossing. In both cases two adjoint integrals of the mixed
positive-frequency system are incompatible. If a $D_2$ mode can
cancel the $D_1+D_3$ test, the $D_2+D_3$ test supplies the
contradiction. This reasoning also closes the cubic-size case
in §3. With larger unrestricted waveforms I cannot bound the
outer stress contributed by pairs of high harmonics relative to
the cubic size. The obstruction is quantified in escape.md.

**Passing quadratic compatibility does happen.**
[mixed.md](mixed.md) constructs analytic monotone profiles and
two distinct limiting radii for each of 12,13,23 with inner
index smaller, solving both angular traces and the scaled
equilibrium through degree two. This uses a step comparison
and analytic smoothing preserving a strict bracket. For 13
the cubic stress already fails. For each adjacent pair
[signed.md](signed.md) gives a further scalar test from
$2D_p-D_{p+1}$ in either ordering, retaining the entire regular
homogeneous ambiguity. It fails on the narrowed brackets there
for 12 and 23. Hence **for each pair there are analytic profiles
passing degree two but impossible in degree three**. These are
formal solutions to degree two only. No sign is known to me for
the signed cubic test over all monotone profiles in the adjacent
cases.

## 5. The force-free rapid-spin product

In the chart of §3 take $B\circ X=V/h$, the force-free equations
and one-turn product selection of [spin.md](spin.md), with
**free** neighboring label spacing. Use $\sigma/u\to b>0$,
$\kappa=O(u)$, $U=R(t)(y+O(u)),\ Z=O(u)$. The two smooth
Jordan sections can vary freely in a compact interior subdisk.

* [limits.md](limits.md) and [rank.md](rank.md) together give
  rotation for either (I) or (C) when the scaled functions and
  parameters are jointly analytic through $u=0$. The physical
  equations need only hold on the integer sequence. Both tori
  are transverse QA and preserved. The rotation continues over
  any connected analytic extension of the field, with no
  assertion about the rest of a constant-pressure labeling.
* For two transverse levels limiting to separated positive radii,
  convergent smooth first variations suffice to force the
  equivariant leading signal and QA at both levels by
  [double.md](double.md). Full smooth expansions in that case
  force all symmetry-breaking jets to vanish. See limits.md
  for the precise statements for moving radii. The first time
  coefficient is harmonic with fixed nonzero holomorphic
  derivative at zero. Its two moduli would allow a second
  analytic sheet for a nonmonomial. The forced second harmonic
  has incompatible continuations on those sheets, independently
  of its homogeneous part. The proof uses the outer trace to
  avoid assuming a second variation.
* [collapse.md](collapse.md) excludes resonant pairs for
  converging smooth first variations with finite leading
  oscillatory spectrum and $\kappa/u\to c>0$.
  [annulus.md](annulus.md) excludes any pair containing a
  resonant level at all $c\ge0$ for uniform holomorphic bounds
  on the first deviations on a fixed complex neighborhood of
  the labels and time strip, without parameter regularity.
  In the resonant case two zero loops must collapse to the
  same nonzero critical point. A common factor has at least
  five real limiting branches by counting signs on diameters.
  Their harmonic rays force the first two spatial jets of the
  second-order Laplacian into a time span of dimension at most
  one. For $c>0$ the strain would lie on an algebraic curve
  with an impossible pole, and for $c=0$ a higher vanishing
  jet gives the contradiction. The annulus argument straightens
  drifting harmonic parts and uses Laurent coefficients to
  recover these conditions.
* [small.md](small.md) assumes a fixed larger holomorphic
  **bidisk** in the two independent spatial variables and a
  fixed fast-time strip for the scaled first deviations.
  Both levels must be transverse QA. In the coefficient norm
  of that file the nonequivariant part on any smaller interior
  domain is at most $\exp(-c u^{-1/4})$ times its norm on a
  larger one. In particular a relative growth bound
  $\exp(o(u^{-1/4}))$ forces rotation. I cannot pass from
  the exponential alternative alone to exact symmetry.

[The separate disk result](disk.md) concerns
[d63ddb2c](../../knowledge/graph/d63ddb2c.md).
For a complex harmonic map with moduli $1,k$ on $1,r$, the
windings agree and $k\le r^{|w|}$, strictly for nonmonomials.
Rational data, monotone winding of magnitude one, or any further
nonzero locked harmonic force a monomial. Nonmonomials need
$k>1/3$. For any $r$ the analytic implicit function theorem
gives nonmonomials arbitrarily near a constant, with nonzero
holomorphic derivative at zero and with the other harmonics zero.
These give the two moduli and the formal translated-profile
test. Their degree zero fails Boozer spacing. I leave open the
bare monotone high-winding question with no second harmonic
equilibrium equation imposed.

## 6. Scope, interpretation and review priorities

**Scope of the claims.** The pressure chart requires the cell
periodicity and pressure spacing. The free-spacing branch theorem
requires analytic dependence on the small parameter. Neither
follows from Cartesian analyticity of a field in the brief.
The actual small X148 pressure regimes are in the range of
the pressure estimates. The X144 transverse designs have their
own [isolation proof](../X144/review/isolation.md), and my branch
theorem does not establish parameter regularity of those families.
The resonant X144 cable lies in §2. The fixed-radius deformations
of [X141](../X141/proof.md) are **outside** my general class
theorems. They are already isolated by
[78db043f](../../knowledge/graph/78db043f.md). In particular
my results leave [X142's general second-order problem](../X142/second.md)
open. Closed nonplanar lines beyond these charts, other return
maps and shear remain possible locations for a counterexample.
No use is made of acceptance of the extended M183 fibres argument.

**Heuristic.** The important missing data appear as a forced
harmonic with a free regular homogeneous contribution but two
boundary values. This recurs even with very different spacings.
Pressure allows genuine simultaneous zeros at the first two
orders. The next failures depend on two different signs of the
frequency sums, so counting amplitudes or examining the positive
harmonics alone would be misleading. In the cable and planar
results the geometry itself supplies a second condition before
any assumption of a finite-dimensional spectrum.

**Spatial analyticity of the four rapid-spin examples.** The
[M187 review](../M187/REVIEW.md) accepts this for the physical
examples with the corrections to [M187](../M187/analytic.md)
and the [independent supplement §§1–5](../M187/review/interior.md).
In particular the QH estimates use $.63$ and geometric
$O(\sqrt u)$ as in [X148 helical §5](../X148/helical.md).
The crucial absorption still holds since $\sqrt2(.63)<1$.
This resolves the constants issue I flagged. The reviewed
statement supplies neither a uniform radius nor parameter
analyticity here.

For independent checking I would start with cable §§3–4,
planar §§2–4 and linked §§2–4. For pressure first check
estimate §§2–3, the collar angle conventions, the weighted
induction in pair §3 and the conversion in wide §1. Then check
the signed stress and mixed tests. In the force-free argument
I would prioritize the sheet identity in double §2, the
Laplacian in collapse §2 and the algebraic argument in rank
§§3–5. I have checked these internally only.


## 7. Reproduction and next investigations

Run scripts individually from the repository root, for example

```sh
SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X169 swarm/X169/rev_cert.py
SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X169 swarm/X169/signed_cert.py 120
```

Each script has a matching plain-text log. Use the same command
with the indicated filename, no argument unless shown.

| Evidence | Scope | Files |
|---|---|---|
| exact | cable seed coefficients through degree two and harmonic multipliers at collapse | [cable_jet](cable_jet.py) · [log](cable_jet.txt), [collapse_check](collapse_check.py) · [log](collapse_check.txt) |
| exact | planar circle coefficient identities and conic minor | [circle](circle.py) · [log](circle.txt), [ellipse](ellipse.py) · [log](ellipse.txt) |
| exact | radial pressure identities and rational matrix inequalities | [qa_check](qa_check.py) · [log](qa_check.txt), [barrier](barrier.py) · [log](barrier.txt) |
| exact | nonmonotone pressure certificate | [free_cert](free_cert.py) · [log](free_cert.txt), with separate float64 [search](free_sdp.py) · [log](free_sdp.txt) |
| exact | mixed bilinear forms and interval brackets | [mixed](mixed.py) · [log](mixed.txt), [mixed_cert](mixed_cert.py) · [log](mixed_cert.txt) |
| exact | cubic stress algebra and energy certificates | [cubic_check](cubic_check.py) · [log](cubic_check.txt), [cubic_cert](cubic_cert.py) · [log](cubic_cert.txt) |
| exact | rational mixed equations, backward matrices and scalar bounds | [rev_bounds](rev_bounds.py) · [log](rev_bounds.txt), [rev23](rev23.py) · [log](rev23.txt), [rev_cert](rev_cert.py) · [log](rev_cert.txt), [bounds_check](bounds_check.py) · [log](bounds_check.txt) |
| exact | signed cubic sources, area identity and interval determinant | [axis_zero](axis_zero.py) · [log](axis_zero.txt), [signed](signed.py) · [log](signed.txt), [signed_cert 120](signed_cert.py) · [log](signed_cert.txt) |

The symbolic formulas and rational inequalities are exact. Some
logs include decimal displays for readability. The interval
computations use Arb. [Rerun record](recheck.txt) compares the
archived outputs with fresh runs. The backward certificate
uses the archived decimal matrices [first](rev_sdp.txt) and
[second](rev_sdp23.txt) as exact rationals, checking 72 and 76
matrix inequalities and the endpoint bounds. No optimization
solver is required for verification.

**Exploration only, heuristic.** The float64 searches
[plateau](plateau.py), [profile_transfer](profile_transfer.py),
[cubic_search 7](cubic_search.py), [cubic_forward](cubic_forward.py),
[reverse](reverse.py), [rcheck](rcheck.py),
[rev_explore](rev_explore.py), [rev_sdp 3](rev_sdp.py) and
[rev_sdp23 3](rev_sdp23.py) guided the inequalities. No
accuracy guarantee for their small residuals. In particular
the experiments suggest loss of a fixed sign in the $p=3$
radial obstruction above the proved range. They do not prove it.
[algebra](algebra.py) and [check_forms](check_forms.py)
are auxiliary symbolic explorations, including approximate
root displays. All quantitative conclusions use the written
inequalities or the exact checks above.

**Unfinished runs and cluster requests.** None.

**What I would try next.** These are estimates of effort.

1. For 12 and 23, combine the positive mixed matrix of mixed.md
   with the corrected signed lift of signed.md. Search for two
   simultaneous zeros using monotone profiles with two or three
   plateaux. First use matrix exponentials on one workstation
   core for 1–3 hours, then verify any sign box with Arb. A
   stable joint zero would justify testing the opposite signed
   edge and the two positive cubic modes. Sign separation would
   suggest a coupled Lyapunov certificate, likely another day.
2. For unrestricted pressure waveforms, attack the regular-to-regular
   transfer of the high pairs $D_3+nD_1$ with **both** forbidden
   traces. The real issue is the exponentially small inner value
   of a homogeneous high harmonic, which absolute smooth bounds
   cannot compare to its quadratic sidebands. A relative estimate
   for the two radial propagators could remove the tail in
   escape.md. I would budget 1–2 days of analysis before a search.
3. For a nonperturbative attack, use the trace uniqueness and the
   polar equations of pivot.md at the two intersections of
   each zero-normal-displacement line. The conic proof suggests
   testing cubic and quartic profiles next via polynomial
   divisibility, starting with pencils and vanishing pressure
   gradient. Estimate 4–8 hours for the first symbolic reductions,
   one core and 1 GB. The main geometric issue remains the
   noncongruent case. Outside planar curves the analogue would
   need a replacement for the two affine normal displacements.

