# X22 proved statements and exact scope

All vacuum statements use the normalized witness system

    Delta chi=0, div u=0, [u,grad chi]=0, u.grad chi=1,

near the rational point (3/5,0,4/5) of

    chi0=phi+asinh(z/R), u0=partial_phi.

The point is on U={G!=0, dF wedge dG!=0}. Stage L and the exact
symmetric-low manifold N_L have X15's conventions. Finite jets are
not fields; no nonsymmetric field or toroidal equilibrium is asserted.

## Theorem 1: the two remaining vacuum directions are excluded

At stage 11, there is a neighborhood in each projective normal chart
at the pure logarithmic and elementary P2 directions which contains
no lifted E_11-zero outside N_11. Equivalently no nonsymmetric-low
stage-11 solutions approach the seed in either of these two limiting
normal directions. The conclusion excludes arbitrary contact orders,
including formal one-parameter arcs with those leading directions.

**Proof.** The complete geometric proof is `geometry.md`, Sections 1-4,
independently checked in `vacuum_profile_geometry_audit.md`. Here are
its inputs and their exact certificates.

The original selected-row manifold has dimension 50, its symmetric
submanifold N_11 dimension 47, and X19's exceptional-tail family D_11
dimension 27. Its projectivized three-mode bundle has dimension 29.
For either chosen mode e the first projectively divided map has rank
20, so its selected zero manifold has dimension 30. The 29-dimensional
incidence is a hypersurface in that manifold; divide once more by its
local defining coordinate h.

An embedded 27-dimensional family of zeros of the second divided map
is constructed over all D_11 tails using dual numbers. The underlying
actual analytic first-order background/mode pair is the screw-pitch
pair from X19 for the log mode; for P2 it is the new angular-ratio pair
proved in `vacuum_profile_first_order.md`. The latter has a necessary
log(rho) term, and its full harmonic lift is included. Stream+A
penultimate tails and all final symbol tails extend these first-order
pairs by X19's exact transfer identities, over the dual-number ring.
Thus this is a persistent family, not a dimension extrapolation.

Let J=DE, H=D^2E, t the extra symmetric tangent, and choose

    J e1=-H(t,e), J s2=-H(t,t)/2,
    Q=H(e,e)/2, R=H(t,e1)+H(s2,e).

The actual allowed correction space is

    C=im J+H(e,TN_11)+H(t,ker J).

Exact rational elimination gives, for BOTH log and P2,

    rank J=951,
    dim[im J+H(e,TN_11)]=970,
    dim C=972,
    dim(C+<Q>)=973,
    dim(C+<Q,R>)=974.

The two additional projective columns and the independent curvature
therefore give rank three for the second divided derivative. Its
selected zero manifold has dimension 30-3=27 and contains the explicit
27-family. The inverse-function theorem identifies them. Every second
divided zero lies in h=0, hence on the original exceptional divisor;
there are no off-divisor solutions. Formal arcs follow from the same
analytic ideal identity h^2 in (hG) and the integral-domain property.

The exact reproducer is `constrained_curvature.py --level 11 --case
pitch --audit`, or `--case p2 --audit`, run through `swarm/sw run X22`.
It independently reassembles the factorial equation map, verifies all
saved first and second linear solves, and computes every rank directly
over Q using FLINT. Independently assembled convolution Jacobians and
both Hessian operators agree in EVERY column at primes 32009 and 40009.
All ten nonzero maximal minors per direction, their indices and hashes
are saved in `runs/constrained_{pitch,p2}_L11.json`. Upper ranks come
from rational elimination, not modular zeros. The log calculation at
the next stage gives 1207/1228/1230/1231/1232, also over Q, in
`runs/constrained_pitch_L12.json`. QED.

The selected second coefficient s2 has zero witness variation. It need
not itself be integrated: subtracting the second coefficient of any
actual N-curve with tangent t gives a J-kernel vector of zero low
strain, hence an element of TN. Its effect on R belongs to H(e,TN).
The proof and independent audit explain all representative freedoms.

## Corollary 2: vacuum parameter families at k^2=1 are rigid

Let (chi(epsilon,x),u(epsilon,x)) be a jointly real analytic family of
local witness solutions through the displayed seed on a common open
spatial neighborhood. Then S_u vanishes identically for sufficiently
small epsilon. More strongly, the same coefficientwise conclusion holds
for every family in R[[epsilon,X1,X2,X3]] with the specified seed at
epsilon=0, without convergence of its spatial coefficients.

**Proof.** If the strain has a first nonzero parameter coefficient,
subtract a symmetric family agreeing to lower parameter orders. X17's
complete mode classification represents the first non-Killing
coefficient by the three exceptional modes. X19's first blowup theorem
excludes every projective direction except log, P2, and the unique
zero-base-strain combination. Theorem 1 excludes the first two.

For the last, use X19 Corollary B5's spatial dilation about the
spherical center. It fixes the homogeneous seed and transforms the
leading amplitudes (a,b,c) to (lambda^-3 a,lambda^-3 b,c), modulo
Killing variations. The special point (2/3,40/9,1) moves to a direction
different from all three exceptional points when lambda!=1 is close
to one. The common analytic spatial neighborhood makes this a valid
family of germs, contradicting the already excluded generic direction.
Thus no first nonzero coefficient exists. Analyticity in epsilon gives
the asserted actual-family conclusion.

For wholly formal spatial coefficients replace the numerical dilation
by lambda=1+tau with a new formal variable. The substitution in coordinates
centered at x0 is X -> (1+tau)X+tau x0; it has zero constant term in
(X,tau), so is legal for arbitrary formal series. View its stage-11 jet
as an epsilon-series over the characteristic-zero field R((tau)). Its
leading normal direction is ((1+tau)^-3 a,(1+tau)^-3 b,c). X19's rational
mixed pencil has rank 20 over this field, since one of its maximal minors
is a nonzero rational function of lambda. The pure column is independent,
and the persistent projective incidence still has dimension29 over this
field. The FORMAL implicit-function theorem in the first-division proof
forces the normal amplitude to vanish, a contradiction. All formal
substitutions, scalar extensions, and rank steps are proved in
`formal_dilation.md`; no evaluation of a divergent series at a real
displaced point is used. QED.

This corollary does not silently assert a uniform neighborhood theorem
for every unrelated nearby germ, nor Z_11=N_11 at the remaining
zero-base-strain finite-jet direction. A separate prolongation/ideal
argument would be required for those stronger neighborhood forms.

## Theorem 3: complete nonlinear rigidity at the translation pressure seed

At X20's Gaussian translation pressure seed with mu=1, there is a full
ambient stage-11 neighborhood in which

    Z_11=N_11.

Consequently every sufficiently regular actual solution germ whose
stage-11 jet lies there is magnetically Euclidean-symmetric locally.
The same holds for formal spatial solution germs. All pressure/current
profiles remain free as in X18; this includes all contact orders.

**Proof.** The complete proof is `pressure_geometry.md`. In the
1242-dimensional ambient space, J has rank1173 and N_11 dimension68.
Select independent original equations to obtain a69-manifold M with
N={a=0}, and write the remaining equations E|M=aF. The exact ranks below
give rank DF=23. The selected F-zero manifold P therefore has dimension46.
X20's explicit persistent family D_11 has dimension45 and lies in P as
an embedded hypersurface. It includes the additional FINITE pressure
coefficient, seven penultimate tails, and all18 final symbol tails.

The universal first screw-pair lemma in `pressure_reduction.md`, Section5,
applies at every translation base with an invariant strain mode, without
restricting its harmonic separation parameter or current profile.
Its finite-error version applies to the additional pressure coefficient.
The full finite lifting lemma in `pressure_geometry.md` retains the
strain-error defects, and its flow integration restores the needed
spatial order. Extending the seven-tail construction over dual numbers
gives one additional incidence tangent transverse to D at EVERY D point.
Thus rank DF<=23 there; the nonzero base minor gives equality after
shrinking. This is the requisite persistent rank statement.

On P, divide again: F=hG, D={h=0}. The persistent rank statement implies
G=0 on D. Let t,s2 be the first two coefficients of the actual symmetric
screw background curve and solve J e1=-H(t,e). Retaining the third
derivative of the cleared MHS equation map, define

    R=H(t,e1)+H(s2,e)+D^3E(t,t,e)/2, Q=H(e,e)/2.

Exact Q elimination proves

    rank J=1173,
    rank[J,H(e,TN)]=1195,
    rank[J,H(e,TN),Q]=1196,
    rank[J,H(e,TN),Q,R]=1197.

The last increase says DG!=0 in the sole direction transverse to D in P.
Its zero manifold thus has dimension45 and contains D; the implicit
function theorem identifies them. Every F-zero lies in D, so every
E-zero lies in N. The geometric proof also gives a^3 in the local
analytic equation ideal, proving the formal conclusion after substituting
formally translated jets. For actual fields, moving the spatial center
keeps the jet in the neighborhood and forces normalized strain zero
at every nearby point. The normalized witness is Killing; the pressure
witness differs from it by a nonzero flux factor. QED.

Exact reproducer: `pressure_screw_curvature_q.py --level 11 --audit-primes 32003,32009`,
through the X22 wrapper. It verifies the symmetric curve in EVERY row
through screw order2 and the first mode equation exactly, and extracts
the curvature as the full coefficient [h^2 epsilon] rather than omitting
the cubic terms. The entire Jacobian, every mixed Hessian column, and
all six polynomial coefficients for the actual rational vectors agree
with independent modular assembly at32003 and32009. Records:
`runs/pressure_screw_curvature_Q_L11.{json,txt}`. No rank upper bound is
inferred from vanishing modular minors.

This theorem settles the specified translation pressure seed, not the
hyperboloidal axisymmetric pressure seed or every exceptional background.
It produces no nonsymmetric field and no compact tori.

## Pressure finite-stage identification and the remaining rotation case

At X20's Gaussian translation pressure seed with mu=1, stage 11 has
the exact rational incidence-tangent dimensions

    rank J=1173, dim TN=68,
    rank[im J+H(e,TN)]-rank J=22,
    dim ker(H(e,.) mod im J)|TN=46.

The projection of this last kernel to the derivative of the normalized
Killing generator has rank one. Its only skew component is rotation
around the translation axis. All tangents of X20's proved persistent
45-dimensional translation family have zero such derivative, so its
one missing incidence-tangent direction is an axial screw direction.

This identification is exact Q linear algebra in `pressure_incidence.py` and
`runs/pressure_incidence_translation_L11.json`. At this translation
seed the normalized Killing gradient is zero, so differentiating its
polynomial numerator computes the gradient projection up to one fixed
nonzero denominator. Theorem3 supplies the separate nonlinear closure;
there is no claimed actual family of exceptional screw backgrounds.

At the axisymmetric pressure seed, the bounded stage14 computation modulo
32003 and32009 gives low incidence dimension8 through levels2-10, while
the known actual family has dimension6. The screw-pitch and D(0)
projections each have rank1 and together still rank1. Thus one low
direction couples pitch to current; a second has neither projection.
`pressure_rotation_low.py` and `runs/pressure_rotation_low_L14.json`
record this evidence. Modular rank upper bounds are not promoted to Q
or to analytic families. The nonlinear rotational question remains open.
