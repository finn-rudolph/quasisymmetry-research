# X18: local MHS rigidity near regular symmetric points on U

Evidence: **LEMMA, complete written local proofs and exact rational ranks**.
The rank lower bounds are nonzero modular minors of rational matrices; the
matching characteristic-zero upper bounds are proved geometrically below.
No floating-point rank or approximate equilibrium is used. This is an open
near-symmetry theorem, not global nonexistence or a classification of every
exceptional symmetric point.

## 1. System, normalization, and statement

Use M19's full Cartesian one-system, with both profiles free:

    F=|B|^2, G=B.grad F, p(0)=0,
    u=(C(p)B+grad p cross B)/F,
    curl B+u+D(p)B=0, div B=0, B.grad p=0.

The quasisymmetry residual Q=u.grad F is a differential consequence and is
included in the stage equations. Stage L retains p through degree L,
B through degree L-1, c_0,...,c_(L-1), d_0,...,d_(L-2). Its equations are
E1,E2,Q through degree L-2 and E3 through degree L-1. Let Z_L be their zero
set, J_L the full Jacobian, and

    n_L=binom(L+3,3)-1+3 binom(L+2,3)+2L-1.

Throughout the theorem restrict to

    dp(0)!=0, C(0)!=0, G(0)!=0, dF(0) wedge dG(0)!=0.       (H)

Let Sym_m be the image of stage-m jets of actual local analytic magnetically
symmetric one-system germs. Crucially, magnetic symmetry here means

    u=a(p)K,  a nonvanishing, K a nonzero Euclidean Killing field,

and does not require the pressure-normalized u to be Killing. The latter
restriction would remove ordinary symmetric pressure profiles from the full
system. `seed_geometry.md` gives an exact counterexample on U to that
unqualified identification.

**Theorem 1.** Let L>=6 and s in Sym_L satisfy (H). If

    rank_R J_L(s)=n_L-(5L+13),                             (R_L)

there is an ambient neighborhood V of s such that

    Z_L intersect V
      = {z in Z_L intersect V : pi_(L-2)z in Sym_(L-2)}.   (1)

This zero set is a smooth analytic manifold of dimension 5L+13. Every
smooth solution germ with continuously varying stage-L derivatives and
stage-L jet in a sufficiently small V is locally Euclidean-symmetric.
Every formal solution germ with such a base jet is likewise invariant
under a nonzero affine Euclidean Killing field; convergence is not assumed.

The rank criterion is satisfied at the four explicit rational seeds in
Section 3, at L=9,10,11. Stage 9 is the first stage L>=6 where this criterion
can hold at any solution. Thus the theorem gives genuine open neighborhoods
of axisymmetric, helical, and translation-symmetric equilibria with pressure,
including ones whose pressure-normalized witness has nonzero strain.

## 2. Proof of the theorem

All auxiliary calculations are proved in the named files inside X18, rather
than inferred from numerical dimensions.

**Symmetric family.** `symmetric_geometry.md`, Lemmas 1-2 and Theorem 3,
prove that every symmetric germ on (H) has the representation

    p=P(psi), B=(K cross grad psi+I(psi)K)/ell,
    u=P'(psi)K, C(P(psi))=P'(psi)I(psi),
    D(P(psi))=I'(psi), ell=K.K,
    ell div(grad psi/ell)+(K.curl K)I/ell+II'+ell P'=0.

Normalize psi(0)=P(0)=0 and P'(0)=1 by constant rescaling of K.
The scalar quotient equation is analytic elliptic in two variables and
admits a noncharacteristic Cauchy construction. Effective stage-m data are
six Killing parameters, 2m scalar Cauchy coefficients, m-1 pressure-profile
coefficients, and m current-profile coefficients. The displayed proof
reconstructs them analytically from the retained jet, proving embedding
and the exact dimension

    dim Sym_m=4m+5.

It also constructs analytic extension sections to every higher level.
The strict u-Killing subfamily instead has dimension 3m+6.

**Exact tails.** M19's refereed symbol theorem gives dim K_j=j+7 and the
complete obstruction [Phi]_(L-4) to one-level extension, with

    Phi=Delta(u.grad F)
        -2 u.grad[(B.grad)div B-B.curl(curl B+u+D B)].

`tail_geometry.md`, Lemma T, proves at every symmetric second jet satisfying
C0 G0!=0 that the transfer from K_(L-1) has image exactly the homogeneous
degree-(L-4) polynomials independent of B0. Its rank is L-3, even when
u=a(p)K has nonzero strain. The proof includes a full normal-form calculation;
it does not rely on M19's sampled full-transfer rank conjecture.

Consequently ker T_L has dimension 9. Fix a symmetric extension of the
stage-(L-2) base. All extensions through L are parametrized by k in this
nine-dimensional kernel and a final symbol coordinate h in K_L. Products
of two altered coefficients have level at least 2L-3>L, so the construction
is exactly affine, not just its tangent approximation. Constant symbol and
transfer ranks provide analytic sections. Successive projections recover
the base, k, and h, giving an embedded exact family

    N_L={z in Z_L : pi_(L-2)z in Sym_(L-2)},
    dim N_L=[4(L-2)+5]+9+(L+7)=5L+13.

This proves rank J_L(s)<=n_L-(5L+13) over the reals. Under (R_L), select that
many independent equation rows. Their zero set M is a manifold of dimension
5L+13 by the implicit-function theorem and contains N_L and Z_L. The inclusion
of N_L into M is an embedding of equal dimension, so N_L contains an open
neighborhood of s in M. Shrinking V gives (1).

**Germs.** The invariant tensor

    H=2 sym(Du)-[(C'-D)/C](u tensor grad p+grad p tensor u)

depends only on stage-2 data and vanishes on Sym. For a smooth solution,
apply (1) to nearby spatial centers, recentering pressure and translating
the profiles as p_y(x)=p(y+x)-p(y), C_y(q)=C(q+p(y)), and similarly D_y.
Then H vanishes throughout a neighborhood. Solve the scalar profile ODE
a'/a=(C'-D)/C, a(0)=1. The field K=u/a(p) obeys sym(DK)=0, hence is a
nonzero affine Killing field, and [K,B]=0 follows from B(p)=0 and [u,B]=0.

For formal germs, every component of H vanishes on the local analytic
manifold M, so analytic submersion coordinates express H as an analytic
linear combination of the selected equations. Substitute the formally
translated, pressure-recentered jet. All equation series vanish, hence H
vanishes formally, and the same profile ODE and Killing prolongation apply.
Complete details, including well-defined formal composition, are in
`germ_rigidity.md`; `tail_geometry.md` gives an independent proof. QED.

**Why stage 9 is first.** M19 identity (I1) supplies, at a solution, independent
linearized syzygies with leading part div(delta E1) at every level j>=3.
There are binom(j-1,2) at that level. Their leading homogeneous blocks are
independent because divergence onto homogeneous scalar polynomials is
surjective; independence across levels follows by their triangular leading
blocks. Thus the total number of independent syzygies through stage L is
binom(L,3), and

    rank J_L <= [5 binom(L+1,3)+binom(L+2,3)]-binom(L,3).

At L=6,7,8 the resulting kernel lower bounds are 51,55,55, whereas 5L+13
is 43,48,53. Therefore (R_L) is impossible at those stages. Stage 9 permits
the equality, and the following minors attain it. This does not claim
that every earlier jet extends, or that another rigidity test cannot act
earlier.

## 3. Exact seeds and rank certificates

`seed_geometry.md` proves the fields and all U guards analytically;
`seeds.py` constructs their rational Taylor series without fitting.

For rotation/screw seeds put l=log R, w=z-h phi and

    K=partial_phi+h partial_z,
    B_R=a(R+2h^2 l/R),
    B_phi=-hR/2+(c+2ahw-hb)/R,
    B_z=R^2/2-2aw+b,
    p=a(R^2+2h^2 l)w-R^4/8-h^2 R^2/4+hc l
      -bR^2/2-bh^2 l-constant,
    C=c, D=0.

Then curl B=-K, div B=0, K.B=c and B cross K=grad p exactly. Expand
about (R,phi,z)=(1,0,z0), on a local angular branch.

1. **Rotation:** (a,b,c,h,z0)=(1,0,2,0,0), with G=-6 and invariant cross
   (0,-20,0).
2. **Screw:** (1,0,2,1,0), with G=-9/2 and invariant cross (0,262,262).
3. **Generic screw:** (3/2,1/3,2,1/2,1/5), with nonzero exact guards
   recorded at both certificate primes. It has rational Taylor coefficients.
4. **Flux-scaled translation:** psi=e^x+2e^y,
   B=(-2e^y,e^x,1), p=(9-psi^2)/2, C(p)=-sqrt(9-2p), D=0.
   Here u=-psi partial_z, G=4, invariant cross=(0,0,24), and S_u!=0.

For all four seeds the exact characteristic-zero ranks are:

| L | equations | columns | rank | kernel | dim Sym_L |
|---|---:|---:|---:|---:|---:|
|9|765|731|673|58|41|
|10|1045|964|901|63|45|
|11|1386|1242|1174|68|49|

There are 24 maximal minor certificates for this table: four seeds, three
stages, two primes (32003,32009). Each stored square minor has nonzero
determinant modulo its prime. Seed formulas have rational coefficients with
invertible denominators at those primes, so each is a nonzero rational minor.
The geometric upper bound above proves equality over Q. Two primes are an
arithmetic cross-check; they are not used to infer an upper bound.

`linearize.py` assembles the analytic first variation of the rational
one-system in exact modular arithmetic. An independent dual-number series
evaluation agrees on a deterministic random direction at every certified
matrix, and separate exact finite differences verify selected affine
highest-level columns. `certify_ranks.py` stores row/column indices,
determinant residues, matrix hashes, all-row zero residuals, U guards, and
the two-level fiber dimensions. The latter equal L+16 as proved above.

Files: `runs/rank_certificates.{json,txt}` for the first three seeds and
`runs/scaled_rank_certificates.{json,txt}` for the fourth. Earlier-stage
records are also present; their exact Q upper bounds follow from the
syzygy count just proved. No floating-point rank decision occurs.

Arithmetic note: M16's reused convolution helper accumulates already-reduced
integer residues using `bincount` with float64 weights. At these stages a
single coefficient has at most (L+1)^3 summands, each below 32009, so their
sum is far below 2^53 and is represented exactly. Integer products and sparse
matrix sums are below 2^63. Thus this implementation detail introduces no
rounding into the modular matrices or determinants.

`audit.py` independently replayed all 42 saved minors (24 at the rigidity
stages plus 18 earlier controls), including their hashes and seed guards.
It also compared EVERY Jacobian column against independent dual-number
series differentiation at the rotation and scaled-translation stage-9
seeds: all 1462 columns agree. `check_transfer.py` checked formula (10) of
the transfer proof on every symbol column at L6-9, zero and nonzero
flux-scaling strain, and both primes: all 16 cases passed. Outputs are
`runs/final_audit.{json,txt}` and `runs/transfer_check.{json,txt}`.
The separate mathematical audit is recorded in `proof_audit.md`.

## 4. The genuine conditions and the older directions

At any of these seeds, the derivative of the complete stage-10 obstruction
[Phi]_6 has rank 12 on T Z_9; the derivative of [Phi]_7 has rank 13 on T Z_10.
Indeed the linearized extension space has dimension dim T Z_L, and its
projection kernel is K_L of dimension L+7. For consecutive stages satisfying
(R_(L-1)) and (R_L),

    rank d[Phi]_(L-4)|T Z_(L-1)
       = (5L+8)-[(5L+13)-(L+7)]=L+2.

It vanishes on the symmetric tangent space of dimension 4L+1. The normal
quotient has dimension L+7 and obstruction kernel dimension 5. These five
directions are exact top tails: the nine-dimensional penultimate kernel
modulo the four symmetric extension directions. They do not parametrize
a symmetry-breaking low jet or an all-orders non-symmetric field.

The newest transfer contributes L-3 to the full rank L+2; the older
directions contribute FIVE here. M19's sampled seven older directions
refer to generic nonsymmetric data and cannot be appended to the symmetric
family count. This resolves the apparent extra-seven ambiguity in the brief.

## 5. Exceptional set and limits

For each L>=6 define precisely

    Exc_L={s in Sym_L satisfying (H):
           all [n_L-(5L+13)]-square minors of J_L(s) vanish}.

The entries of J_L are rational in the finite jet, with denominators powers
of F0; after clearing those nonzero denominators this is a determinantal
condition on symmetric data. Exc_9 is proper: the four seeds lie outside it.
The complement is open, and on each connected analytic symmetric parameter
component containing a certified point it is dense, by analytic continuation
of a nonzero minor. No claim is made about components not reached this way.

The theorem covers the ambient neighborhoods from any successful stage.
The all-orders unresolved exceptional germs are those whose stage-L jets
lie in Exc_L for EVERY L>=6. Rank failure alone implies neither flexibility
nor a nonlinear branch. Their classification is not attempted here; the
mission's requested open regular-symmetry result is established.

The exclusions C0=0, dp0=0, G0=0, or invariant rank one remain substantive.
Far-from-symmetry class-(b) germs on U and the global toroidal problem remain
open. No candidate without Euclidean magnetic symmetry was constructed.
Finite nonsymmetric highest tails are permitted by (1); they are not fields.

## Reproduction

From the repository root, with all output paths inside X18:

    swarm/sw run X18 swarm/X18/seeds.py --L 6
    SW_TIMEOUT=900 swarm/sw run X18 swarm/X18/certify_ranks.py --levels 7,8,9,10,11 --cases rotation,screw,generic --primes 32003,32009
    SW_TIMEOUT=900 swarm/sw run X18 swarm/X18/certify_ranks.py --levels 6,7,8,9,10,11 --cases scaled --primes 32003,32009 --output scaled_rank_certificates
    SW_TIMEOUT=300 swarm/sw run X18 swarm/X18/check_transfer.py
    SW_TIMEOUT=900 swarm/sw run X18 swarm/X18/audit.py

Redirect long-run output to the corresponding X18/runs text file and poll
until completion, as required by the swarm protocol.
