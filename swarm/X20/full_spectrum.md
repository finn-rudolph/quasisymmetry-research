# Complete strain-mode spaces at the two pressure exceptions

Evidence: **LEMMA, analytic/formal proof using exact rational rank inputs**.
The rank inputs are the parent lane's separately certified matrices, not
floating-point or finite-field-only rank estimates. The argument uses
moving spatial centers and does not assume rotation/translation invariance
of the unknown mode or import the vacuum finite-type theorem.

## 1. A corank-one moving-center lemma

Let `(B,p,C,D)` be a local real analytic symmetric MHS solution on X18's
regular stratum, and normalize its pressure witness to a nonzero Euclidean
Killing field `K`. Suppose an analytic vector field `v_*` satisfies

    div v_*=0,   S_(v_*) B=0,   S_(v_*)(x0) != 0.

The lifting theorem of `strain_reduction.md` supplies a full analytic
linearized one-system mode `e_*` with normalized witness variation `v_*`.
Fix `L>=6`, and assume the exact characteristic-zero rank at x0 is

    rank J_L = n_L-(5L+14).                        (1)

**Theorem 1.** After shrinking the spatial neighborhood of x0,

    V(B) = {Euclidean Killing fields}
               direct-sum span_R{v_*}.            (2)

The statement holds both for analytic germs and for formal germs at x0.
In particular every formal strain-system solution is convergent and is
determined by its first jet. There are seven independent solutions.

**Proof.** At every nearby spatial center, translate and pressure-recenter
the analytic background, including translation of the profile arguments.
All X18 regularity hypotheses persist. The explicit analytic `e_*`
translates to a full linearized solution whose normalized strain remains
nonzero. It is independent modulo `T N_L`, since X18's `N_L` has symmetric
projection through stage L-2 and its tangent has zero low normalized
strain. Hence the analytic family `N_L` together with this one mode gives
the universal rank upper bound `n_L-(5L+14)` at every nearby center.

A nonzero minor witnessing (1) remains nonzero on a sufficiently small
spatial neighborhood, giving the matching lower bound. Therefore the rank
is constant there and

    ker J_L = T N_L direct-sum span{e_*}             (3)

at each center. This conclusion uses the full characteristic-zero kernel
dimension. No inference about the kernel is made from a modular upper
rank bound.

Take an arbitrary analytic `v in V(B)`. The lifting theorem gives a full
analytic linearized mode e. Decompose its stage-L jet at each center by
(3). The projection of its `T N_L` part through level L-2 is tangent to
actual symmetric germs; by X18's analytic extension sections it can be
represented by the jet of an actual symmetric variation. Its normalized
witness variation is therefore a Killing field. The two-jet of the
normalized witness is retained in this low projection because `L>=6`.
Consequently, at every point there is a scalar alpha such that

    S_v = alpha S_(v_*),
    partial_j S_v = alpha partial_j S_(v_*)
          for j=1,2,3.                            (4)

The same alpha occurs in both relations: both are projections of the
single decomposition (3) of the full jet at that point.

Here the profile normalization must be handled consistently. If X18's
basepoint convention sets its profile multiplier to one at the new center,
whereas a fixed neighborhood convention is used for K, their normalized
witnesses in each perturbed field differ by a scalar depending on the
center and the perturbation parameter, but constant in the local spatial
argument. Linearizing multiplies v by a nonzero constant and adds a
constant multiple of K. Such a change multiplies both its strain and its
strain derivative by the same nonzero constant; the added K contributes
zero. Thus (4) is valid for the fixed physical fields v and v_* as stated.

Choose one Cartesian component of `S_(v_*)` nonzero at x0 and keep it
nonzero by shrinking. The first relation in (4) expresses alpha as the
ratio of that component of `S_v` to the corresponding analytic unit, so
alpha is an analytic function. Differentiate it and compare the second
relation in (4):

    (partial_j alpha) S_(v_*)=0.

The selected component implies `partial_j alpha=0` for every j. Thus
alpha is constant, and `v-alpha v_*` has zero Euclidean strain. The
Killing equation implies it is an affine Euclidean Killing field. Every
Killing field lies in `V(B)`, and v_* is independent from them by its
nonzero strain, proving (2) and the dimension statement.

For a formal v, use the formal lifting theorem. The chosen nonzero minor
in (1), the analytic tangent bundle of `N_L`, and the analytic vector e_*
give analytic linear-algebra identities expressing (4) whenever the
stage-L linearized equations vanish. This is ordinary matrix inversion
with a nonvanishing analytic determinant: the identities hold on each
nearby kernel (3), hence identically in the background spatial parameter.
Substitute the formally translated jet of v into these identities. This
is legitimate because all background coefficients are analytic and the
translated finite derivatives are formal series. It gives (4) as formal
identities. The same component division and differentiation give a
constant formal alpha. The formal Killing equation has only affine
solutions, so the formal v is a constant multiple of the known analytic
v_* plus an affine Killing field. It is therefore convergent.

Finally its first jet determines alpha from the strain and then determines
the affine Killing remainder from its value and first derivative. This
proves first-jet determination. QED.

This is a finite-determination theorem for the actual analytic/formal
solution space at these specified coefficients. It does not claim that
the raw first-order symbol vanishes without prolongation, nor a uniform
finite-type theorem for every MHS coefficient field.

## 2. Application to both exact pressure seeds

The parent lane's `exceptional_seeds.py` and
`runs/exceptional_ranks.{json,txt}` give the following exact rational ranks
for both the rotational hyperboloid seed and the translation Gaussian
pressure seed (the latter at `mu=1`):

    L=9:  n_L=731,  rank J_L=672,  nullity=59,
    L=10: n_L=964,  rank J_L=900,  nullity=64,
    L=11: n_L=1242, rank J_L=1173, nullity=69.

The nonzero minors at two good primes give rational lower bounds, while
X18's exact `N_L` family and the separately proved analytic extra mode
give the matching characteristic-zero upper bounds. Thus these are exact
Q ranks. Only the stage-9 equality is needed in Theorem 1.

For the rotational seed use `pressure_exception.md`, Sections 1-2:

    t=sqrt(4z^2-2R^2),
    B=(2z/(Rt))e_R+(1/R)e_phi+(1/t)e_z,
    K=partial_phi,
    v_*=R e_R+R q e_phi-2z e_z,
    q_R=-4z/(Rt), q_z=4/t.

Its rational center is `(R,phi,z)=(2,0,-3/2)`, where the strain is
nonzero. For the translation seed use `translation_pressure.md`, (9)-(11),
with `mu=1`, `K=partial_z`, and

    (v_*)_x+i(v_*)_y=-i conjugate(w)/(2qh),
    (v_*)_z=1-log(1+s).

The normalized strain is nonzero at its rational Taylor base. All required
regularity guards and full analytic lifts are proved in those files.
Theorem 1 therefore classifies the full unrestricted local V(B) at both
seeds. The invariant calculation in `pressure_exception.md`, Section 8,
is an independent analytic/rational-function check of its invariant part.

## 3. Complete Lie_K spectra

Complexify the seven-dimensional spaces in (2). Both explicit extra
modes are invariant under their respective K.

At the rotational seed, `K=partial_phi`. Its adjoint action on the six
Euclidean Killing fields is the usual rotation representation: two axial
fields have eigenvalue zero, and the two transverse translation/rotation
pairs each give eigenvalues `+i` and `-i`. Adding the invariant v_* gives

    eigenvalue 0: multiplicity 3,
    eigenvalues +i,-i: multiplicity 2 each.

The operator is diagonalizable. There are no extra invariant,
nonzero-eigenvalue, or generalized modes.

At the translation seed, `K=partial_z`. On a Killing field
`v=t+b cross x`,

    [K,v]=b cross e_z,

so its square vanishes, its rank is two, and its kernel on the Killing
algebra has dimension four. The invariant extra mode adds one kernel
dimension. Thus Lie_K has only eigenvalue zero, with two Jordan blocks
of size two and three blocks of size one. Its kernel has dimension five.

These are spectra of the normalized witness variations. Their full
magnetic/pressure lifts can contain the generalized zero-coordinate
dependence described in `strain_reduction.md` and `translation_pressure.md`.
No periodicity assumption is imposed, and no nonlinear branch follows
from the existence of these infinitesimal modes.
