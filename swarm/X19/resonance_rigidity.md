# Nonlinear rigidity at the new rotational resonance k^2=1/11

Evidence: **LEMMA, complete analytic proof plus exact nonzero modular
minor certificates implying the needed characteristic-zero ranks over
Q(sqrt(11)).** The finite-stage theorem excludes higher-contact branches.
No numerical rank tolerance or approximate zero is used.

## 1. Statement and exact background

Use the normalized vacuum witness equations

    Delta chi=0, div u=0, [u,grad chi]=0, u.grad chi=1.

Let E_L denote their stage-L polynomial equation map, Z_L its zero set,
and N_L the exact analytic family of stage-L solutions with symmetric
projection through level L-2. X15 proves dim N_L=3L+14 on U. Symmetry
here means that the retained low witness jet is Euclidean Killing.

Fix either real root k of 11k^2=1 and take

    chi=phi+k asinh(z/R), u=K=partial_phi,

centered at Cartesian (3/5,0,4/5). Write s for its stage-11 jet.
`axis_profiles.md`, Theorem A, proves that it lies on U and has the
non-Killing analytic linearized mode e=(f,v), where

    v^rho=(4/5)rho^3 c(1-c^2),
    v^t=rho^2(1-c^2),
    v^phi=(k/5)(4rho^2-11R^2),
    f=-phi h, h=(2k/5)(2z^2-R^2),

with t=asinh(z/R), c=z/rho. Its base strain is nonzero.

**Theorem R.** There is an ambient neighborhood V of s in stage-11 jet
space such that

    Z_11 intersect V = N_11 intersect V.             (1)

Consequently every sufficiently regular actual solution germ whose
stage-11 jet lies in V is Euclidean-symmetric. The same conclusion
holds for formal solution germs. Yet the displayed background fails
X15's sufficient rank criterion (R_L) at every L>=6.

At this background the complete analytic/formal space V(B) consists
of the six Euclidean Killing fields and the one displayed mode v.
In particular its dimension is exactly seven.

This proves local rigidity at the new rotational resonance and its
ambient neighborhood. It does not settle the k^2=1 rotational
exception or arbitrary axisymmetric profiles. It does not assert
that the same selected minor stays nonzero at every point of the
six-parameter family.

## 2. A persistent 27-dimensional singular family

Move the spherical center, vary its unit axis, and multiply chi by
nonzero C, keeping k fixed. The resulting family A has dimension six:
three center parameters, two axis parameters and C. Its normalized
Killing generator is C^(-1) n cross (x-p). Its affine jet recovers
five parameters (axis line and speed); the remaining center position
along the axis is recovered from the potential gradient, since
partial_z asinh(z/R)=1/rho has nonzero variation as a germ. Thus A is
embedded by a finite low stage, and carries the transported analytic
mode with nonzero base strain. In particular its stage-9 projection
is embedded near s.

The following is the one-mode version of `blowup_geometry.md`, Lemma B2;
the details are included to make the dimension and normalization explicit.
For every L>=7 there is an embedded analytic family D_L subset N_L,
through the corresponding symmetric jet, of dimension

    dim D_L=6+5+(L+5)=L+16,                          (2)

such that ker J_L(z) has a vector transverse to T_z N_L at every z in
D_L, where J_L=DE_L.

Choose the displayed full mode e_a smoothly on A. The stage-1 map of
the FULL symmetric family is a submersion onto (B0,K0), K0.B0=1.
Subtract a smooth symmetric tangent with the same stage-1 component,
to arrange (e_a)_1=0. Its base strain remains nonzero. This tangent
need not belong to T_a A: only its being a full linearized solution
at a is used in the following tail argument.

At fixed first jet, M18's transfer has rank L-3 at symmetric U data.
Its stream subspace of dimension L surjects onto P_(L-4)(x,y), while
the two-dimensional A symbol part also maps into that space. Their
transfer kernel therefore has dimension L+2-(L-3)=5. Use precisely
these five level-(L-1) directions h, add their exact level-L correction
q_a(h), and add any of the L+5 top symbol directions k_L:

    z=a+h+q_a(h)+k_L.                               (3)

X15's exact tail construction makes (3) an exact stage-L zero. The
successive projections through L-2,L-1,L recover the A parameter,
h and k_L, so the family is embedded and has dimension (2).

The interaction J_L(z)e_a is confined to equation level L: the mode
has zero level 1; only its level 2 can pair with the level-(L-1) tail.
Its genuine obstruction is the derivative of the transfer applied
to h. The stream and A images stay inside P_(L-4)(x,y) for every valid
second jet, including strained ones, so this obstruction can be
cancelled by a level-(L-1) stream correction. A level-L correction
then cancels the remaining symbol-image residual. Further tail
interactions lie above stage L. These are exact finite-parameter
identities, not merely first derivatives in h. The corrected mode
keeps its nonzero base strain and is transverse to T_z N_L.
This proves the persistent family claim. At L=11, D=D_11 has
dimension 27 and lies inside the 47-dimensional N=N_11.

## 3. Exact arithmetic and why the ranks hold in characteristic zero

The base and mode Cartesian Taylor coefficients belong to the real
quadratic field F=Q(k), 11k^2=1. `profiles_resonance_ranks.py` builds
each coefficient explicitly as a+k b with a,b rational. It uses the
rational Taylor base (3/5,0,4/5), rho=1. The mode and background have
separate analytic identity proofs in `axis_profiles.md`.

The script reduces this exact data at each of the following split
primes, using a root of 11k^2=1:

| prime | k mod prime | rank J11 | rank [J11,H(e,TN)] | rank [J11,H(e,TN),H(e,e)] |
|---:|---:|---:|---:|---:|
| 65521 | 47920 | 953 | 973 | 974 |
| 100003 | 76507 | 953 | 973 | 974 |

Here H=D^2E_11(s); using H(e,e)/2 instead of H(e,e) gives the same
rank. The script checks every modular background equation and every
modular linearized mode equation, then records explicit row and
column indices and nonzero determinants for these minors. It also
records matrix hashes. Files:

    profiles_resonance_ranks.py
    runs/profiles_resonance_ranks.json
    runs/profiles_resonance_ranks.txt

The JSON is about 414 KB. No denominator is silently discarded:
`modq` uses Python's modular inverse of every rational denominator,
which raises an exception on a nonunit. Both runs completed. The
relation denominator 11 and the quadratic-forcing factor 2 are also
units at both primes.

A minor reducing to a nonzero residue is nonzero in F. Therefore the
Jacobian lower bound is 953. Its opposite upper bound is geometric:
T_sN has dimension 47 and the displayed full mode supplies one more
independent kernel direction. With 1001 unknowns this gives rank
J11<=1001-48=953. Hence

    rank_F J11=953, ker J11=T_sN direct-sum F e.       (4)

The tangent TN used in the augmentation is constructed as the kernel
of J together with the base-strain functionals. This is exactly TN:
all its vectors have zero base strain, while the sole extra mode in
(4) does not. Its modular dimension is 47. These modular kernel
bases lift to bases over the localization of F at the chosen prime:
choose the same nonzero elimination pivots for J and for its
restriction to the strain functionals. Kernel bases in different
choices differ by an invertible matrix, so the augmented nonzero
minor establishes a basis-independent characteristic-zero lower
bound. No rational upper rank is inferred merely from sampling primes.

To get the upper bound on the mixed and augmented ranks, use D from
Section 2. The mixed map H(e,.) modulo im J annihilates T_sD: choose
a smooth extra kernel vector along D and differentiate J(z)e(z)=0;
the derivative of e contributes only an im J term. Thus its rank is
at most dim N-dim D=47-27=20. The modular mixed minor gives the
opposite lower bound 973-953=20, proving equality. Adding one pure
column raises rank by at most one; its modular minor gives increment
21. Consequently all displayed ranks are exact over F (and under
either real embedding):

    rank [J,H(e,TN)] = 953+20=973,
    rank [J,H(e,TN),H(e,e)] = 953+21=974.            (5)

The stage-10 comparison also certifies rank J10=735 with nullity45.
There the measured mixed/pure increments are16/17 rather than the
18/19 needed for the same dimension argument, so stage10 alone is
not used to claim nonlinear rigidity. Stage11 supplies the missing
finite-tail constraints.

## 4. The divided-equation proof closes all contact orders

Select 953 independent equation rows at s. Their zero set M is an
analytic 48-dimensional manifold containing N and all nearby E-zeros.
The 47-dimensional N is an embedded hypersurface in M. Choose analytic
coordinates (y,a) with N={a=0}. Each remaining equation vanishes on N,
so restrict it to M and divide exactly:

    E_j|_M = a h_j(y,a).                            (6)

At s, h=0 by (4). Modulo im J, the derivative Dh has the mixed columns
H(e,TN) and the pure column H(e,e)/2. Equation (5) therefore gives
rank Dh=21. Choosing another normal representative e+t changes this
rank by column operations and im J terms; H(TN,TN) lies in im J
because N consists of exact zeros.

At every point of D, a transverse extra kernel vector exists.
Differentiating (6) in that transverse direction at a=0 gives h=0.
Thus D lies in the divided zero set. Choose 21 independent components
of h. Their common zero set P is an analytic manifold of dimension
48-21=27, containing the embedded 27-dimensional D. By the inverse
function theorem the inclusion is locally open; shrink around s so
P=D. Every zero of all divided equations is therefore in {a=0}.
An E-zero with a!=0 would satisfy h=0 by (6), which is impossible.
Thus every E-zero is in N, while N is already an exact zero family.
This proves (1), including branches with arbitrarily high contact.

## 5. Actual and formal germs; complete infinitesimal spectrum

For an actual solution with stage-11 jet in the neighborhood (1),
all sufficiently nearby spatially recentered jets remain in that
neighborhood by continuity. Their base strain vanishes because they
lie in N. Thus S_u vanishes throughout a spatial neighborhood, and
the Euclidean Killing equation makes u affine Killing. As u.B=1,
this is a nonzero Euclidean symmetry of the magnetic field.

For a formal solution, the same coordinate argument has an ideal
form. The coordinate a vanishes on the smooth divided zero set
D=P, so locally a is an analytic linear combination of the 21
selected h_j. Multiplying by a and using (6) gives

    a^2 in the analytic ideal generated by E_j|_M.  (7)

Substitute the formally translated solution jets. The selected
independent equations already put the formal jet in M; all E_j
vanish. Since a formal power-series ring over R is an integral
domain, (7) forces a=0. Every base-strain component vanishes on N,
so after formal translation every strain coefficient is zero.
This proves formal Euclidean symmetry without assuming convergence
of the nonlinear formal germ.

Finally, the transverse Hessian restriction from `axis_profiles.md`
is diag(0,-k cos(theta)/(rho^2 sin(theta)^2)); it has nonzero tracefree
part on U. X17's finite-type theorem therefore makes every V(B) mode
determined by its eight-jet and makes formal modes convergent. Every
mode lifts to a full linearized solution. By (4), its stage11 witness
jet is a Killing tangent plus a multiple of the displayed mode,
up to N11's top tails. Projection through stage9 removes those tails
and retains the witness eight-jet. Finite-type injectivity then
identifies the full germ. Hence V(B) is exactly six Killing fields
plus this one non-Killing mode, as claimed.

## 6. Independent equation-assembly audit

`profiles_resonance_audit.py` reconstructs every level11 equation from
X12's independent factorial harmonic-basis formula, using 150923
bilinear coefficients and 660 linear divergence coefficients. At
p=65521,k=47920 it independently rebuilds every column of J and H(e,.),
checks the seed and mode residuals and the quadratic forcing, and
reproduces all four saved matrix hashes and maximal-minor determinants.
The Jacobian, pure, mixed and mixed-plus-pure determinants are,
respectively, 16766,7548,64521,19766 modulo65521, all nonzero. The
run completed successfully in under four seconds. Exact output:
`runs/profiles_resonance_audit.json` and `.txt`.
