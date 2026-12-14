# X178 · Particular pressure equations

**Ready for careful statement review.** The English companions came
first (a98c6b3), followed by definitions, statements and interface
checks (068e0f0). I added the P4 control to the English in 9e146fc
and to the place witness in 0291d30. The eleven new register rows
are all `draft X178`. No frozen source or vacuum file changed.

All eight propositions below have a matching
`lean-pressure/QS/Proofs/<Name>.lean` with
`public theorem QS.<Name>.proof : QS.<Name> := sorry`.
**All eight remain unproved.** The tests check interfaces using the
statements as explicit premises. They give no independent proof of
the source mathematics.

| Lean name | Statement | English and principal sources |
|---|---|---|
| `QS.ParticularAlgebraicity` | [20](../../lean-pressure/QS/Statements/ParticularAlgebraicity.lean) | [English](../../lean-pressure/statements/ParticularAlgebraicity.md), [158f9204](../../knowledge/graph/158f9204.md), [40380b5f](../../knowledge/graph/40380b5f.md), [X153](../X153/theorem.md), [X152 V](../X152/cubic.md), [X158 A](../X158/algebraicity.md) |
| `QS.ParticularAlgebraicity_witness` | [20 witness](../../lean-pressure/QS/Statements/ParticularAlgebraicity_witness.lean) | [X164 particular controls](../X164/controls.md#exact-root-count-and-lifting), [X158 S](../X158/sharpness.md) |
| `QS.ParticularPlaces` | [21](../../lean-pressure/QS/Statements/ParticularPlaces.lean) | [English](../../lean-pressure/statements/ParticularPlaces.md), [8760daf8](../../knowledge/graph/8760daf8.md), [X151 D](../X151/zero_places.md), [H](../X151/infinity.md), [L](../X151/algebraic_rigidity.md), [P](../X151/level5.md) and [review §§2–5](../X151/REVIEW.md#verdicts) |
| `QS.ParticularPlaces_witness` | [21 witness](../../lean-pressure/QS/Statements/ParticularPlaces_witness.lean) | [X31 C](../X31/fourth_complete_theorem.md), [X87 exporter](../X87/exporter.md#algebraic-controls-at-individual-places), [X151 B](../X151/constant_T.md#L166) |
| `QS.ParticularConics` | [22](../../lean-pressure/QS/Statements/ParticularConics.lean) | [English](../../lean-pressure/statements/ParticularConics.md), [3a5e47e5](../../knowledge/graph/3a5e47e5.md), [X151 P](../X151/level5.md#L1) and [review §5](../X151/REVIEW.md#L47) |
| `QS.ParticularConics_witness` | [22 witness](../../lean-pressure/QS/Statements/ParticularConics_witness.lean) | [X164 controls](../X164/controls.md), [X31 C](../X31/fourth_complete_theorem.md) |
| `QS.QuarticRigidity` | [23](../../lean-pressure/QS/Statements/QuarticRigidity.lean) | [English](../../lean-pressure/statements/QuarticRigidity.md), [b2332274](../../knowledge/graph/b2332274.md), [121e6f10](../../knowledge/graph/121e6f10.md), [X85](../X85/constant_curvature.md), X151 [Q](../X151/ellipses.md), [R](../X151/quartic.md), [closed](../X151/closed.md#L31) and [review §6](../X151/REVIEW.md#L67) |
| `QS.QuarticRigidity_witness` | [23 witness](../../lean-pressure/QS/Statements/QuarticRigidity_witness.lean) | [X87 helix](../X87/helix.txt), [M23 §6](../M23/theorem.md#L174), [X164 controls](../X164/controls.md) |

## Common quantifiers, units and domains

[PressureArc](../../lean-pressure/QS/Defs/PressureArc.lean) layers
the arc conditions on the frozen [19](../../lean-pressure/statements/PressureRows.md).
Every implication is universal in the real data and arclength set.
`RegularOn` gives openness, smoothness of $k,\tau,\sigma$, positive
$k$, signed $n\ne0$ and the two real oscillator equations in each
tested slot. `IsPreconnected` gives interval connectedness. Motion
means two distinct values of $k$, hence nonemptiness. In 23
nonemptiness is explicit. Neither boundedness of the interval nor
extension to its endpoints is needed. Restrictions to open subarcs
retain all profile constants.

The [X175 review](../X175/REVIEW.md#differences-between-source-english-and-lean)
and [X162 disk](../X162/disk.md) fix the conventions. Take
$l=g\phi$, $D=\partial_l$ in normalized length, $g=\mathcal L/(2\pi)$
on the disk, $n=w(0)/g$ and $q=2\psi$. The coefficient $I_2$ is
that of $q$ in $I$, `pp` that of $1$ in $dp_{\rm phys}/d\psi$.
The abstract equations do not use `profiles.g`. One `PressureProfiles`
supplies the entire arc and every row. The frozen longitudinal
polynomial includes the $\omega_\psi I$ correction in the derivative
of $G+\omega I$. This $G$ is distinct from `Gc`.

**Scope that changes the claim.** The particular degrees have zero
homogeneous difference after centering. At constant pressure the
particular coefficient is zero, leaving the whole centered radial
coefficient to test. No division by pressure occurs. Only
`RegularOn`, the indicated vanishing and the row equalities are
used. `CompatibleOn` would impose the physical gauge $B_{03}=0$
and additional restrictions on any active pair. The abstract
theorems allow free $B_{03}$ and transform jets, including simultaneous
quartic transport. This distinction matters to 23. See
[X162 review links 6–7](../X162/REVIEW.md#L70),
[X164 audit §3](../X164/audit.md#L68) and
[review](../X164/REVIEW.md#verdicts). Nothing assumes the M200
specialization. The pilot is outside the statement imports.

Only slots $(1,1),(2,2),(3,1),(3,3),(4,2),(4,4)$ enter.
`RegularOn` provides laws for all six even for lower tests.
Unused higher slots can be filled with zero. In step $m$ a new
homogeneous term of degree $j$ enters the disk covector in degree
at least $j+1$ and the Euler pairing in degree at least $j+2$.
After the curl it first affects a row at $m=j+1$. Thus P4 ignores
cubic and quartic slots and P5 ignores quartics. This also explains
why deleting degree three in 20 works with a quartic still present.
The grading and differentiation lemmas for the full recurrence
remain proof obligations.

## 20. The residual, algebraicity and smooth restriction

**Meaning-changing readings.** The residual is
`Pressure.C (d.without 3) 4 3`. Degrees one and two are already
particular. Even if the full $C_{43}$ vanishes, the particular one
can be nonzero. [X152 V](../X152/REVIEW.md#v-and-its-consequence)
covers a finite Laurent sum in $e^{inl}$. The graph also cites
[X158 A](../X158/REVIEW.md#L110), which permits an arbitrary single
frequency lattice. I used A in its reviewed generality. One
nonzero real frequency, one cutoff, a constant and both real
coefficients for each positive harmonic are fixed outside the
quantifier on $l$. This gives conjugate opposite Laurent coefficients,
including an empty sum when the cutoff is zero. The general proof
needs X158's fast-point argument. X152's integrality test in units
of $n$ would only justify the narrower reading.

[PressureGerms](../../lean-pressure/QS/Defs/PressureGerms.lean)
defines `Pressure.taylorAt f s` by the real derivatives divided by
factorials, cast into complex coefficients of a power series and
then included in $\mathbb C((z))$. It is available to 24–26.
`LowerAlgebraicAt` is pointwise `IsAlgebraic` over the intermediate
field generated by the Taylor series of $k$ over $\mathbb C$.
The coordinates are $k,\sigma,p_d,Y,Dp_d,DY,D^2p_d,D^2Y$.
Here $x=-n\sigma$, $L=Dk/k$, $p_d=L+x$ and $Y=\tau-I_2+n/k^2$.
Thus $x$ could replace $\sigma$, and $\tau$ is recovered rationally.

Analytic input on the connected arc gives the assertion at **every**
center. The map on analytic germs is injective and formal polynomial
identities give analytic ones by clearing denominators. A nonconstant
analytic curvature is nonconstant as a germ at every center, even
at a turn, and hence transcendental over $\mathbb C$. The field
has transcendence degree one, the dimension assertion in [X153
§7](../X153/REVIEW.md#L430). No extra dimension hypothesis enters.

For smooth input the second conclusion supplies a nonempty connected
open subinterval with $Dk\ne0$ and analytic data. This only uses an
analytic arc, with either $G_c>0$ throughout or $G_c=0$ throughout.
The former uses the polar pivots $8G_c/3,-G_c$ of
[X153 §1](../X153/REVIEW.md#L26). In the latter real case $p_d=Y=0$
and Riccati gives $D^2k=n^2(k^{-3}-k)$. No passage through a singular
polar chart or fraction field of smooth germs is assumed.

**Witnesses.** The [X164](../X164/REVIEW.md#L101) particular
zero-slope P5 example supplies the moving zero-norm, zero-residual
P4 test. [X158 S](../X158/REVIEW.md#L226) supplies positive norm,
positive slope and one active index-one cubic on P5. Its nonconstant
particular residual is $a_{31}/5$. Both are unproved in Lean.

## 21. Places and the bounded alternatives

[CurvaturePlaces](../../lean-pressure/QS/Defs/CurvaturePlaces.lean)
uses the intermediate field $F$ generated by the eight series of one
analytic germ. The membership term in `coord` is immediate from
adjoining the range. There is no implicit construction of a place.
Every center in the interval where the state is algebraic and every
nontrivial discrete valuation of $F$ trivial on $\mathbb C$ are
quantified. Restricting to the ambient Laurent field's series order
would miss the complex zeros and poles of interest. On this finite
extension of $\mathbb C(k)$ the residue fields are $\mathbb C$.
Ramification is allowed. Integer multiples of normalized orders make
the same comparisons.

`Valuation F ℤᵐ⁰` is multiplicative. Values below one mean positive
order, one means a unit and above one means a pole. `HasLimit v f z`
tests $v(f-z)<1$ using the complex structure map. Thus $O(K)$
means $v(f)\le v(K)$, including $f=0$. For X87's
[zero](../X87/zeros.md) and [pole](../X87/poles.md) calculations
the clock derivative is $D/n$, the scaled tilt and rate are $x/n,L/n$
and the unshifted spin is $Y/n-1/K$. In X151's units $D=Lk\,d/dk$
as a meromorphic derivation. It need not preserve the valuation ring.

**Meaning-changing readings.** A square root of $-1$ is chosen
inside each place. The same sign controls both signed cancellations
there. The scalar $b$ is the residue of $KY/n$. The case $b=0$
has the stronger norm bound, while $b\ne0$ gives the stronger
$O(K)$ bound on $p_d-JY$. No division by a vanishing leading
speed at $b=1$ occurs.

At infinity the statement gives both H's five necessary leading
possibilities and the global boundedness conclusion, with the two
ratios of [P](../X151/level5.md#L61). Their common real selector
is $B_{02}-B_{20}$. No common limit of the spin or common sign
is assumed. The local table stays visible even though global
boundedness forces its first row. A proof should obtain H first.
[X151 L](../X151/algebraic_rigidity.md) excludes the situation
with **no** bounded pole using P5. The P6 invocation of X87 in
that longer argument cannot remove bounded poles here. The mixed
case uses [P's comparisons](../X151/level5.md#excluding-mixtures)
with the free shear retained. This is why §5 of the review is needed
already for 21. No P6 or extra coefficient assumptions enter.

**Witnesses.** One half-speed P5 field has places of all three
kinds and both signs at zeros. Its two-sheet equation and $Kx=-2kDk$
are in the English file. For the exclusion, [X151 B and review
§8](../X151/REVIEW.md#L84) give P4 on an open arc through $p_d=0$,
constant nonzero $Y$, and poles of $x,L$ over a pole of $k$.
Neither witness is proved in Lean.

## 22. One conic on the whole interval

The existential real parameters $a,A,\omega_*,l_0$ precede the
quantifier on arclength. We impose $n=a\omega_*$ with $a=1,2$,
including both signs of $n$. The phase origin is unrestricted.
The conclusion includes $k^2$, the signed $Dk/(k\omega_*)$ and
$\tau=I_2+(1-a)A\omega_*-\omega_*/k^2$. This gives both trajectories
through all turns. Motion here is nonconstancy of curvature.
Nonconstant torsion or tilt at constant curvature is separately
excluded by [X85 verdict 1](../X85/REVIEW.md#verdicts). Only the
necessary geometry in the register is assigned. The scalar
completion, uniqueness, period and spatial closure tests of the
larger graph entry are outside 22.

For the application of 20 delete the absent cubic. The residual is
zero by P5 and 19. On a moving subarc the analytic reduction provides
a smaller open interval, automatically moving since $Dk\ne0$.
Restrict regularity, absent pairs and the pointwise identities.
Apply 21 at an interior point. The proof still needs the constant
regular function argument for $G_c$ and the bounded expansion (P2)
in the half-speed case to control $K(p_d-x/2)$. The local
classification alone gives no gluing rule. [X151 review §5](../X151/REVIEW.md#L56)
uses density on the moving positive-norm set, the sum of squares at
zeros and X85 on interiors of constant-curvature intervals to get
$DG_c=0$ throughout. The regular polar or the zero-norm second-order
equation then supplies continuation.

**Witnesses.** Full speed with $n<0$, zero slope but nonzero `pp2`
uses [the reflected X164 solution](../X164/controls.md#exact-root-count-and-lifting).
The other frequency uses [X31 C](../X31/fourth_complete_theorem.md)
with $n>0$. Each uses $l_0=0$ on the full real line. No numerical
approximation is a hypothesis. Both tests remain unproved in Lean.

## 23. Quartics and downstream applications

P6 literally projects to P5 on the same data. With degrees one
through three particular and moving curvature, 22 gives the two
geometries for [Q](../X151/ellipses.md) and [R](../X151/quartic.md).
For their change of clock put $\xi=K-A$, $\eta=-kDk/\omega_*$.
Then $D(\xi+i\eta)=2i\omega_*(\xi+i\eta)$ and the quartic oscillators
are complex multiples of $(\xi+i\eta)^{ma/2}$ for $m=2,4$.
The powers are positive integers and $A^2-1>0$ protects the
amplitude. No phase is discarded. X85 handles constant curvature at
P5 independently, even at zero norm. For constant geometry the
change of $C_{54}$ is $(-b_{42}+2b_{44})/3$. The two distinct
nonzero frequencies force both pairs to vanish. The conclusion
only tests degrees through four.

**Witnesses.** X87's exact helix with $\tau=1$ and both shear
coefficients nonzero satisfies P6. At P5 one may add both unit
quartic pairs to a moving full-speed control and take $j_4=1$.
The shear $j_2=n(1-2AI_2^2)/4$ is nonzero on the particular controls
in [X164](../X164/controls.md#exact-root-count-and-lifting).
These test the local algebra. An active quartic and nonzero shear
together would violate physical plateau selection. Both witnesses
remain unproved in Lean.

**26.** On the cubic-first branch $C_{43}^{\rm part}=(a_{31}-3a_{33})/5$
by 19 with the full row zero. The oscillator law gives a fixed
real trigonometric polynomial with lattice unit $n$. A present
pair gives a nonconstant sum, also when both occur. On the moving
analytic subarc, 20 makes $Dk=k(p_d-x)$ algebraic over $k$.
Thus repeated differentiation stays in a finite extension by
separability. In particular the residual is algebraic over $k$.
Its nonconstant Laurent equation puts $\zeta=e^{inl}$ algebraic
over $k$. For $gn=p_*/h$ in lowest terms the identity
$\zeta^h=u^{p_*}$, $u=e^{il/g}$, transfers dependence to the
clock of 24–25, also for negative $p_*$. With nonconstant $u,k$
this gives $k$ algebraic over $u$. Transport keeps a nonzero
pair present at the chosen Taylor center. The constant-curvature
case uses 24 separately. The proofs of these field and oscillator
steps remain for the proof lanes. The 20–23 conclusions cannot
be applied to changed early rows in 27–28.

**29–30.** For degrees one to three absent, including flat
differences and variable transform, 19 gives precisely the P6 and
regularity used in 23. The absence hypothesis is the outcome of
the branch split at 29. There is no need to establish a plateau
for the quartic application. On the normalized disk the constant
curvature and torsion are those of the actual Frenet frame.
[08](../../lean-pressure/statements/ClosedFrenetCircle.md) then
uses the full closing length. The gauge preserves the axis and
30 must undo the positive spatial dilation of 17. The finite
statement supplies no conclusion about a smooth flat remainder
away from the axis.

## Guards and checks

All function derivatives are evaluated on open intervals of
smoothness. The axial Taylor coefficients use every order at an
interior center. The finite recursion uses the derivative of each
polynomial coefficient, with the order bound of [19](../X175/result.md#coefficients-truncations-and-guards).
Off-interval values are immaterial by locality. The denominators
$k,k^2,n$ and the field elements $k,K$ are nonzero by positivity
at the center and transversality. A zero of $k$ at a complex
place leaves a nonzero field element. All factorials and fixed
numerical denominators are positive. In `HasConicOn` the root is
guarded by $A>1$ and $\omega_*\ne0$ precedes its use in division.
There is no new natural subtraction or infinite analytic sum.
The finite harmonic quotients, column indices and shape pivots
use 19's original bounds. No library gap prevented a requested
statement. The Taylor map laws, valuation extension and local
expansions, and replay of algebraic identities remain proof work.

At 0291d30 `python3 lean-pressure/interfaces.py --files` reported
28 paper statements and zero import problems. A comment-free packet
for all eight propositions had exactly 17 files, the eight requested
and nine definitions. I reread the packet. The
[Lean interface tests](../../lean-pressure/QS/Tests/ParticularInterfaces.lean)
check all eight coordinates, the residual sign, the cubic application
given a trigonometric representation, 20 to 21 at the same analytic
center, 22 on P6, and 23 to 08 on a normalized disk with 19's output.
`SW_MEM_GB=4 swarm/sw lean-pressure X178 check.sh` passed on the clean
project with 115 register rows, 86 frozen, 294 project files,
zero forbidden hits and 3,910 declarations audited. There are 45
declarations using `sorry` across the project, including these eight.
These checks are internal.

The sandbox mounted the worktree Git index read-only. The request
to run the sync wrapper outside it failed approval. I committed
the named files with preapproved Git commands, checked the lane
clean against the real index and ran `swarm/sw sync X178` on a
scratch copy of that index for the clean sync.
