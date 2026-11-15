# X24: strain, transfer, and an open finite-type patch for MHS

Evidence: the statements in Sections 1--4 are proved over characteristic zero.
The numerical tables in Section 5 are exact finite-field experiments with
their stated scope. No nonsymmetric field, convergent nonsymmetric series,
or toroidal equilibrium is constructed, and no global nonexistence theorem
is claimed.

## 1. Setting and the MHS strain condition

Use M19's one-system, levels, and Z_L:

    F=B.B, G=B.grad F, W=det(grad F,grad G,B),
    u=(C(p)B+grad p cross B)/F,
    E1=curl B+u+D(p)B, E2=div B, E3=B.grad p, Q=u.grad F.

The pressure is shifted to p(0)=0. A level-k unknown consists of p_k,
B_(k-1), c_(k-1), d_(k-2); stage L includes E1,E2,Q through degree L-2
and E3 through degree L-1. The genuine extension conditions are M19's
`[Phi]_(L-4)=0`, where

    Phi=Delta Q-2u.grad[(B.grad)E2-B.curl E1].

Assume B0!=0, dp0!=0, C0!=0. Where needed impose G0!=0,W0!=0; the latter
are the regular rank-two guards on this C0!=0 patch. Let a be any nonzero
solution of a'/a=(C'-D)/C and put

    T=sym grad(u/a), A=DB, h=sym A, P=p+F/2.

**Theorem S (proved strain form).** On Z_(L-1), L>=4,

    [Phi]_(L-4)=2[a L(T)]_(L-4),
    L(T)=2 grad P.div T+2 B.grad(T:h)+2 T:(A A^T).          (1)

This is a first-order homogeneous linear differential operator in the
normalized strain T. Its full proof, residual terms, and precise order
argument are in `strain_derivation.md`, Sections 2--3. That file also proves
an off-shell identity in the unnormalized strain without C0!=0. Its
Section 1 independently proves M21's vacuum Lemma A. Four universal
symbolic identity checks, not point samples, are in `strain_check.py`
and `runs/strain_check.txt`; `audit.md` contains an independent proof audit.

The tensor H=a(0)T(0)=S_u-((C'-D)/C)sym(u tensor dp) at the point is the
appropriate symmetry defect. S_u alone can be nonzero for a magnetically
symmetric equilibrium with u a flux-dependent multiple of a Killing field.
On U, H!=0 excludes a Euclidean symmetry of an actual solution germ:
any magnetic Killing field K annihilates F and G, so rank two forces
K parallel to u. The divergence and commutation equations then make the
proportionality a flux function; the Cartan identity fixes its logarithmic
derivative to (C'-D)/C. Hence the normalized witness would be Killing
and H would vanish. This implication concerns actual germs, not an
arbitrary finite jet that has not extended.

## 2. Exact first transfer and a persistent pressure direction

Normalize B0=e_z, dp0=e_x by a physical similarity and rotation, and put
c=C0, u0=(0,-1,c). Then H has entries H11=s,H12=t,H22=-s and zero third
row/column. Let n=L-1>=5,m=n-3. `transfer_derivation.md` proves the full
first-generation formula, including both free current profiles, and proves:

    H!=0: im T_L=P_m(x,y)+span_R(Re zeta^m,Im zeta^m),
           zeta=i sqrt(1+c^2)x+cy+z,
           rank T_L=L-1, dim ker T_L=7;
    H=0:  im T_L=P_m(x,y), rank T_L=L-3, dim ker T_L=9.   (2)

The exact first degeneracy factor is

    (1+2c^2)^2 s^2+4c^2(1+c^2)t^2.                      (3)

For real c!=0 it vanishes exactly at H=0. Complex/finite-field exceptions
require the additional qualifications in that proof. An exact symbolic
check on every kernel column at two levels supplements the all-n proof.

**Lemma R (three-generation pressure tail).** At any stage-four background
in this normal form with c G0!=0, for every n>=5 the nonzero level-n vector

    delta p_n=x^n, delta c_(n-1)=n c,
    delta B_(n-1)=0, delta d_(n-2)=0                     (4)

has a homogeneous extension through levels n+1,n+2,n+3. The explicit
construction in `transfer_derivation.md`, Section 3, uses a pressure
pseudofamily, an invariant Poisson response, and a final pressure stream.
Its third-generation compatibility value before the final stream is

    8 c A33 n H12 x^(n-1),

which the stream cancels identically. `relabel_symbolic.py` verifies the
formula for symbolic n and all free second-jet parameters; `relabel_audit.md`
independently audits its interpretation as the actual compatibility value.
The construction is a finite tail, not a pressure-relabel symmetry of MHS.

In particular literal two-generation injectivity is **false** for the full
MHS system with free profiles: (4) always survives that long on this patch.

## 3. An exact open fifth-jet finite-type theorem

Write the stage-ten rows of levels 6,...,10 at a fifth jet z in Z5 as

    M(z)y+b(z)=0, y=(levels 6,...,10).

All coefficients are rational functions of the fifth jet with F0 inverted.
There are 910 rows and 795 columns; 93 columns belong to level6 and 702
to levels7,...,10. The system is affine in y: every row has weight at most9,
whereas two level6 variables would have weight10. Write M=[A6 A_tail].

Let Delta(z) be the 769x769 minor whose indices are saved in the first
certificate of `runs/finite_type_certificates.json` (prime32003). The
indices specify a rational minor in characteristic zero, not a polynomial
defined only modulo that prime. Define the open subset of Z5

    O={B0!=0,dp0!=0,C0 G0!=0,H!=0,Delta!=0}.              (5)

W0!=0 may be imposed as well. No claim that O contains the fifth jet of an
actual nonsymmetric solution is needed or made.

**Theorem F.** O is nonempty as a real rational finite-jet locus. On O,

    rank A_tail=676, rank M=769,
    ker M has dimension26 and zero level6 projection.    (6)

Hence every solvable stage-ten extension has the same level6, a rational
function f(z) of its fifth jet. Every smooth or formal solution germ whose
fifth jet belongs to O is uniquely determined by that fifth jet. Smooth
solution germs there are analytic. This is finite type on the explicitly
guarded patch, not a statement that all of U is finite type.

**Proof of the structural upper bound.** M19's symbol has dim K10=17.
The first-transfer junk at level9 has dimension7 by (2), and every such
vector extends through10 by M19's complete compatibility lemma. Lemma R
provides one independent tail starting at level8 and surviving through10,
and one starting at level7 and surviving through10. Their distinct lowest
levels prove that ker A_tail has dimension at least17+7+1+1=26. Thus

    rank A_tail<=702-26=676,
    rank M<=676+93=769.                                 (7)

This bound uses only the stage-four background equations, so it holds at
every relevant fifth jet, not merely at full stage-ten solutions. Physical
similarities and rotations preserve weighted levels and transport the
construction to unnormalized base data near the displayed point.
The26 kernel vectors have local analytic choices: use constant-rank
symbol bases/right inverses and the explicit relabel formulas. Their
independence has nonzero leading-level minors, and their kernel identities
follow algebraically from the lower equations. Consequently the same
upper bound holds over formal series with the relevant minors as units;
the formal conclusion below does not rest only on set-theoretic ranks
at real points.

**Proof of nonemptiness and the lower bound.** `rational_lowjet.py generic`
constructs a rational point z_* of Z5 by exact rational affine elimination;
all low rows are re-evaluated over Q. Its second jet is

    p=x+x^2+2xy+3y^2-xz-yz-z^2+...,
    B=(x+y+2z,-4x-2y+2z,1+x+2y+z)+...,
    C=2+p+..., D=3+... .

All fifth-jet coefficients are in `runs/rational_generic_Z5.json`.
They satisfy G0=2,W0=-808/9,H=[[4,-1,0],[-1,-4,0],[0,0,0]]. At this
rational point the selected minor is nonzero modulo32003 (det28933),
so it is nonzero over Q. A second independent minor modulo32009 has
det29634. No coefficient denominator vanishes at either prime. Complete
indices, matrix hashes and separate dual-number/affine finite-difference
checks are recorded by `finite_type_certificate.py`. These modular minors
are exact certificates of rational lower bounds. Combined with (7), they
prove (6) over Q and over every real point of (5). This use of a proved
upper bound is essential: pointwise projected-kernel injectivity alone
would not be an open property.

**Proof of rational reconstruction.** Any 769-column basis of M must
contain all93 level6 columns, since the other columns have rank676.
Solve the selected769 rows on the selected769 columns, setting the
remaining26 tail coordinates to zero. Cramer's rule defines rational f(z).
For an actual consistent extension any other solution differs by ker M,
whose level6 projection is zero by (6). Thus its level6 is f(z).

**Proof of germ uniqueness.** Use variable-base jets and recenter pressure
by subtracting its value at the moving base point; the profile Taylor
coefficients must be shifted along with it. Ordinary Taylor coefficients
obey

    partial_i p_alpha=(alpha_i+1)p_(alpha+e_i),
    partial_i B_alpha=(alpha_i+1)B_(alpha+e_i),
    partial_i c_k=(k+1)c_(k+1)p_i,
    partial_i d_k=(k+1)d_(k+1)p_i.                        (8)

Level6 supplies exactly the missing derivatives of the retained fifth-jet
state z. Substituting f into (8) closes a first-order system

    partial_i z=R_i(z), i=1,2,3,                        (9)

with rational, hence analytic, right sides on the minor patch. At nearby
points of an actual solution the same identity holds: all guards persist
by continuity. Uniqueness of finite-dimensional ODEs along straight lines
proves uniqueness of smooth solution states. Analytic dependence of these
ODE flows on the line direction makes the state analytic. Recover p from
its gradient with the fixed initial pressure. For formal series, (9)
determines coefficients recursively; Delta(z_*) is a unit, so the same
argument is purely formal and needs no convergence. QED.

The rational z_* is a fifth jet only. The certificate neither checks that
it extends to stage10 nor asserts a field with that fifth jet exists.

## 4. Explicit finite nonlinear problems and limits

`core_design.md` supplies a complete saved stage11 problem at a specified
rational second jet. In its original slice, it consists of202 quadratic
equations in238 low coordinates and an affine1010x980 high block, all
equations of degree<=5. The full polynomial arithmetic circuit and its
rank-two saturation guard are in `runs/core_stage11.json` and its listed
compressed chunks. It includes all rank strata, so it does not rely on
Theorem F or on a sampled rank. It is a finite-jet problem, not a field.

On Theorem F's patch stage10 instead reduces to fifth-jet data and an
explicit rational Schur complement. The generic fixed-second-jet export
is documented in `core_design.md`; it has145 low coordinates,116 low
equations, and an800x795 affine block. Rank769 leaves31 consistency
conditions. `chart29_export.py` now gives an exact polynomial chart of
the entire Z5 slice in29 parameters:9 surviving level3 choices,8 level4
choices,12 level5 choices. Every coefficient has degree<=2 and every
Z5 residual vanishes identically over Q. Only constant nonzero pivots
were used, so no components were discarded. The saved2167-term map is
`runs/chart29_generic.json`. Substitution yields31 rational stage10
conditions in29 variables on the minor chart. No unit ideal or real-root
decision has been obtained.
The saved retained-row minor has determinant19223 modulo32003 at z_*.
Using that particular31-row Schur formula also requires its determinant
to be nonzero: it is a second minor chart, not automatically the whole
original Delta chart. Their intersection contains z_* and is nonempty.

For stage11 on this intersection, insert the stage10 Schur parametrization into
the36 coefficients of Phi_7. The result is affine in the26 stage10 tail
parameters, since they all start at level7. Thus a safe exact core retains
the31 stage10 consistency conditions in29 chart variables and36 equations
affine in26 auxiliary variables. No unproved rank17 reduction is needed.
`core_design.md`, Section8, and `runs/core_recurrence_recipe.json` specify
the rational matrix circuit. The universal-base polynomial model in
`runs/core_stage10_unfixed.json` retains all169 state coordinates and
documents the necessary conversion from F*E1,F*Q back to the original
certified row convention. Fixed-second-jet models are not differentiated
as though those constants remained fixed under recentering.
`runs/core_stage11_generic.json` also saves the unreduced stage11 equations
on the same generic second-jet slice, so the rational core can be checked
against a complete polynomial model.

**All-order algebraic reduction.** `all_order_core.md` proves a further
precise statement. In the localization of Q[z_1,...,z_169] at the full
guard, start with Z5, the Schur consistency residual, and the507 coordinate
components of [R_i,R_j]. Close this ideal under the three derivations R_i.
Noetherianity makes the ascending chain stabilize after finitely many
steps. A real guarded fifth jet is the initial jet of a formal solution
if and only if it is a zero of the stable ideal, if and only if it is the
initial jet of a real analytic solution. The proof uses invariance of the
ideal under analytic flows and works even at singular initial loci.

This is a finite algebraic reduction in169 variables (170 with a guard
inverse), with an explicit algorithm for its equations. The stable ideal
itself, its stabilization order, and its real zero set have **not** been
computed. A truncated closure is necessary only until stabilization is
proved. Nor is the complement Delta=0 excluded; all second- and fourth-
generation degeneracy factors have not been classified.

## 5. Additional experiments, expressly limited evidence

At the rational z_* and modulo32003, levels n=6,7,8 have surviving symbol
dimensions n+7,7,1,1,0 after0,1,2,3,4 generations. Random guarded Z6
backgrounds at two primes show the same pattern (also n=9 at three
generations). These computations suggested Theorem F; their universality
is not assumed in its proof.

The different rational second jet used for the original stage11 export
has H11=0 and surviving counts n+7,7,2,1,0 in a tested rational Z5
extension. Thus extra second-generation degeneracies actually occur.
An H11 factor is suggested but not proved as a complete degeneracy
classification. Logs and exact input coefficients are in runs/.

No floating-point residual or rank decision is used in X24's conclusions.
