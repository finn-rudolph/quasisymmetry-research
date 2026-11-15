# X21 independent written audit: X18 and X20

Status: written proof review complete, 15 November 2026. This is the X21
MHS sub-referee's record. All reads were local and no pre-existing proof
file was modified. The independent large Cartesian rank assembly is owned
by the X21 root; this file separates the mathematical audit from those
computations. No assertion below treats a modular rank as an upper bound.

## Verdict table

| Statement | Verdict | Qualification |
|---|---|---|
| X18 symmetric representation and dimension `4m+5` | ACCEPTED | Actual analytic symmetric-germ jet image; `m>=4`, `dp!=0`, invariant rank two. |
| X18 strict Killing-witness dimension `3m+6` | ACCEPTED | This is a proper subfamily; it is not the full magnetic symmetry locus. |
| X18 analytic extension sections and embeddedness | ACCEPTED | Local sections of finite jets, supplied by quotient CK and explicit parameter recovery. |
| X18 Lemma T, transfer rank `L-3` | ACCEPTED | Real symmetric second jet, `C0 G0!=0`, regular pressure; the proof covers `u=a(p)K` with nonzero strain. |
| X18 exact two-level family `N_L`, dimension `5L+13` | ACCEPTED | `L>=6`, on the stated open patch; every stage-L extension with symmetric lower projection is included. |
| X18 local rigidity at the rank criterion | ACCEPTED | Conditional on its stated finite rank; independent reassembly is recorded by the root. |
| X18 smooth/formal germ corollaries | ACCEPTED | Profiles must be translated when pressure is recentered; formal conclusion does not assert convergence of B. |
| X18 stage 9 earliest for this criterion | ACCEPTED | This concerns the specific rank equality, not every possible rigidity test. |
| X18 rank/minor and obstruction-derivative conclusions | ACCEPTED as exact computational implications | Proof of the upper bounds is independent of the saved matrices; new-prime calculations are separate. |
| X20 full MHS strain reduction and lift | ACCEPTED | Local analytic or formal germs, nonzero `C`, nonvanishing generator, and regular pressure as in the theorem's setting. |
| X20 rotational pressure exception and translation family | ACCEPTED | Exact analytic fields and genuine all-order infinitesimal modes; no nonlinear field or torus is supplied. |
| X20 invariant rotational mode classification | ACCEPTED, exact finite-algebra input | The specified `20 x 20` rational-function prolongation and its 19-minor prove the claim; see below for audit scope. |
| X20 full seven-dimensional mode spaces and spectra | ACCEPTED | Uses the stage-9 rational rank, lifting, and a moving-center argument; does not assume angular invariance of arbitrary modes. |
| X20 transverse second-order obstruction | ACCEPTED | Exact-Q ranks `900/916/917`; higher-contact branches are explicitly not excluded. |
| X20 spherical-surface obstruction and eight deformed seeds | ACCEPTED | The first is a restricted analytic theorem; the latter are eight individually certified points, not a parameter classification. |

No substantive ERROR or missing geometric step was found in these statements.
The exact-computation evidence reviewed here is identified below; it must not
be presented as an independently rerun determinant unless a corresponding
X21 output exists.

## 1. Symmetric geometry rederived

For a one-system solution, `div u=0`, `[u,B]=0`, `u(F)=u(G)=0`.
A Euclidean magnetic symmetry K also annihilates F and G. If K vanished
at the base, its infinitesimal rotation would fix both invariant gradients,
forcing them onto the same rotation axis. Invariant rank two excludes this.
Thus K and u are nonzero and collinear. Writing `u=fK`, divergence and
commutation give `K(f)=B(f)=0`. Since `B cross K=dp/f` is nonzero,
B and K span a pressure level's tangent plane, and `f=a(p)` locally.
This argument applies equally to translations, rotations and screws and
never assumes the pressure-normalized witness is Killing.

Normalize `a(0)=1`, integrate `dpsi/dp=1/a`, and invert to `p=P(psi)`.
Then `P(0)=0`, `P'(0)=1`, `B cross K=dpsi`. The invariant vector
representation is

    B=(K cross grad psi+I K)/ell,   ell=K.K.

The K-component of force balance makes `B(I)=0`; K-invariance then gives
`I=I(psi)`. Using `curl(K/ell)=(K.curl K)K/ell^2`, the curl equation
reduces to the displayed quotient GS equation, with `D=I'` and
`C(P)=P'I`. The signs agree with `B cross K=grad psi` and
`curl B=-P'K-I'B`.

For a fixed analytic transversal to K, the GS principal symbol on
covectors annihilating K is positive definite. A local analytic Cauchy
construction therefore provides the required finite-jet extension, not an
assertion about a global elliptic boundary value problem. Stage m uses
six K coefficients, `2m` Cauchy coefficients for psi, `m-1` coefficients
`P_2,...,P_m`, and `m` coefficients `I_0,...,I_(m-1)`. Neither omitted
profile coefficient can enter a retained variable. Their sum is `4m+5`.

There is an actual analytic inverse, which is essential: `K0=u0` and
`S_u=a'(0) sym(K0 tensor dp0)` recover `a'(0)` by projection onto a
nonzero real tensor. Then `DK=Du-a'(0)K0 tensor dp0`. One nonzero K
component recovers `a(p)` through degree m-1; the submersion p recovers
its one-variable profile coefficients. The ODE `P'=a(P)` recovers P_m,
then `psi=P^{-1}(p)` and `I=C(P)/P'` recover all the other parameters.
Consequently the parametrization is an immersion with analytic left
inverse and is locally embedded. Retaining finite data and choosing new
Cauchy/profile coefficients analytically constructs projection sections.
Setting `P=psi` removes exactly `m-1` parameters and gives `3m+6`.

## 2. M19's symbol theorem and the exact transfer

I read M19 `theorem.md` Lemma 1, rather than using its sampled transfer
conjecture. At level j its symbol is

    (curl b + delta (g0.x)^(j-2)B0,
     div b, 2(u0.grad)(B0.b), (B0.grad)q+g0.b).

The symbol's homogeneous harmonic part has dimension four because each
nonzero real directional derivative maps harmonic degree d polynomials
onto degree d-1 with kernel two. Pressure adds `j+1`, and the two profile
coordinates add two, giving `j+7`. Divergence syzygies plus the stated
Laplacian compatibility functional are independent and exhaust the
cokernel by the explicit count `(j-2)^2`. The I1 identity makes the
syzygies automatic on a preceding-stage solution. The I2 identity
identifies the remaining compatibility with `[Phi]_(j-4)`; all terms
involving a top coefficient cancel. Thus it is both necessary and
sufficient for extension. Its real nonzero-vector hypotheses hold under
X18's stronger H assumptions.

For the transfer, normalize `B0=e_z`, `dp0=e_x`, `u0=(0,-1,c)` with
`c=C0`. The degree-zero equations give
`A23=A32=c A33`, `A31=A13-1`, `A21-A12=-(c+d)`, `tr A=0`.
Symmetry gives `U=Du=Omega+lambda u0 tensor e_x`; differentiating the
algebraic u and tangency also gives `U23=A11+(1+c^2)A33`.

Writing `n=L-1`, a symbol element is `b=grad h+delta b*`,
`b*=(0,-x^(n-1)/(n-1),0)`, with harmonic h and
`(u0.grad)partial_z h=0`. Decompose h into the two-dimensional
z-independent harmonic space and the two-dimensional u0-independent
harmonic space. This is justified by the isomorphism of `partial_z`
on u0-invariant harmonic homogeneous spaces in degrees at least two;
in coordinates `(x,cy+z)` its kernel is zero. A harmonic q0 solves
`partial_z q0=-partial_x h`, and the residual q freedom is arbitrary
`psi(x,y)`. In particular `partial_z Delta q=0`.

Expanding the coupling in the compatibility functional gives

    T = (-2c A33 partial_x+2A13 partial_y) Delta q
        +4(u0.grad)(A:Hess h)
        +2A33(n-2)[(n-1)gamma-(1+c^2)delta]x^(n-3).

The potentially dangerous flux-scaling term is exactly
`4 U:Hess b3=4lambda(u0.grad)partial_x b3=0`; skew Omega makes no
contribution. The delta terms from `Delta(2(u0.grad)((Ax).b))`
and the differentiated curl residual cancel using the displayed U23
identity. Thus every output is z-independent. On the pressure-only
subspace the map is a nonzero planar directional derivative after the
planar Laplacian, because its x coefficient is `-C0 G0`. Both maps are
onto between the relevant homogeneous spaces. Hence the full image is
exactly planar degree L-4, rank `L-3`, and the transfer kernel has
dimension `(L+6)-(L-3)=9`. This is a proof at every permitted real
symmetric second jet, not an inference from example ranks.

## 3. Exact N_L, nonlinear rigidity, and formal composition

Choose a symmetric extension of the stage L-2 base. Every level L-1
extension differs by its symbol kernel. Two altered coefficients have
weight at least `2L-4`, hence cannot multiply in retained rows, whose
weight is at most `L-1`; equivalently their first possible level is
`2L-3>L`. This also applies to the inverse-F series because F0 is a
unit and is unaltered. Thus the remaining conditions are exactly the
linear transfer and a final symbol equation, not only their tangent
approximations. Constant ranks yield analytic right inverses. Successive
projections recover base, transfer-kernel variable and final symbol
variable; the image consists of all the stated extensions. This proves

    dim N_L = (4(L-2)+5)+9+(L+7)=5L+13.

The rank upper bound follows from its tangent. At the matching lower
rank, independent equation rows define a manifold M of the same
dimension. The embedded N_L inclusion into M is locally open, so the
full zero set equals N_L after shrinking. This use of the implicit
function theorem is correct and excludes actual nearby low asymmetry,
while permitting the explicitly described finite top tails.

For germs use the intrinsic low-order tensor

    H=2S_u-[(C'-D)/C](u tensor dp+dp tensor u).

It vanishes on symmetric germs and is well-defined at C0!=0. Smooth
moving-center jets remain in the finite neighborhood only after also
replacing profiles by their translates `C(q+p(y)),D(q+p(y))`; X18
includes this step. Then H vanishes pointwise. The profile ODE
`a'/a=(C'-D)/C` gives `S_(u/a)=0`, hence one affine Killing field K,
not a pointwise choice of unrelated symmetry axes. `B(p)=0` gives
`[K,B]=0`.

For a formal solution, independent equation rows are analytic submersion
coordinates for M. The analytic Hadamard identity gives each component
of H as a linear combination of those rows. Formal translation and
pressure/profile recentering have a fixed finite-jet constant term;
composition with analytic coefficient functions is therefore well-defined
in the formal maximal ideal. The substituted equation rows vanish to all
orders. Formal integration of the profile ODE and the elementary second
prolongation of the Killing equation then give an affine K. No real
radical or merely set-theoretic implication is being substituted into
formal series; the actual analytic ideal identity is available.

The early-stage syzygy count is also valid: the leading divergence rows
are independent within each level and triangular across levels, yielding
`binom(L,3)` independent full-Jacobian relations. At L=6,7,8 the kernel
lower bounds 51,55,55 exceed 43,48,53 respectively. Consecutive regular
stages give genuine obstruction derivative rank `L+2`, with normal kernel
five, by the complete symbol projection exact sequence.

## 4. X20 lifting rederived without a vacuum assumption

Normalize `k=u/a`, `dpsi/dp=1/a`, `I=C/a`, `P=p`. Since
`a_p/a=(C_p-D)/C`, differentiation in psi gives `I'=D`, `P'=a`.
This removes exactly the flux-scaling strain and gives `S_k B=0`.
At a symmetric background k=K is Killing; linearization therefore
forces `div v=0`, `S_v B=0` independently of the magnetic variation.

For any vector fields, the one-form identity
`(L_v Bflat)^sharp=[v,B]+2S_vB` and volume-form differentiation give

    curl([v,B]+2S_vB)=[v,curl B]+(div v)curl B.

Thus the curl identity used in X20 does not require vacuum. Given v in
the strain space, solve `Kq=-v(psi)` locally and set

    b=[K cross(grad q-B cross v)+(I'q-B.v)K]/|K|^2.

The transport equation is exactly the missing parallel compatibility
for the cross equation. Lie differentiation of the background cross
and dot equations establishes `[K,b]+[v,B]=0`; the curl of the cross
equation then gives div b=0. Cartan's formula puts the remaining curl
residual in `span K`; its divergence makes the scalar coefficient
K-invariant. The invariant elliptic quotient operator in X20 equation
(13) removes that scalar by local CK or formal recursion. All profiles
can indeed be held fixed. Kernel variations with v=0 are precisely
linear symmetric variations; arbitrary Killing v is realizable by
varying K and solving the quotient equation. The claimed quotient
isomorphism follows.

This is a local analytic/formal theorem. It neither gives a periodic
lift nor invokes Fourier completeness. The nonzero-eigenvalue shortcut
follows from the same Lie identities with division by the nonzero
constant eigenvalue.

## 5. Explicit pressure exceptions and finite rank implications

For the rotation example, `t_R=-2R/t`, `t_z=4z/t` directly give
`B(t)=0`, `div B=0`, `curl B=-(6/t^3)K`, `B.K=1` and
`B cross K=d(t/2)`. With `p=3/2-3/(2t^2)`, `P'=6/t^3`, so the
full one-system holds. The mode's off-diagonal strains are
`R q_R/2=-2z/t`, `R q_z/2=2R/t`; its diagonal entries are 1,1,-2.
Multiplication by B cancels componentwise using `t^2=4z^2-2R^2`.
The q one-form is closed with common mixed derivative `8R/t^3`.
The listed base guards follow from `F=2/R^2+3/t^2` and
`G=-8z/(R^4t)` and are nonzero. Pressure surfaces here are noncompact
hyperboloids; the statement does not imply toroidal solutions.

For translation, the inverse analytic function has `w'=q`, `q'=wq^2`.
With `s=1-Im w` and `I=1+mu s`, CR gives `B_perp=J grad s` and
`Delta s=0`; `P'=-mu I` cancels `II'=mu I`. The planar mode has
`partial_zeta V=i|w|^2/2` and
`partial_bar(zeta) V=-i conjugate(q)/(2q)`. Thus div v=0, and its
planar strain acting on `grad Re w` is `grad s/2`. The mixed strain
cancels this because `I(dv_z/ds)=-1`. The vertical strain equation is
CR orthogonality. The guards are `dp=(0,mu,0)`, C0=-mu, G0=2,
and invariant cross product `(0,0,4+20mu)`. Exclusions
`mu=0,-1/5` are exact and substantive.

Both normalized strains are nonzero at the base. Their analytic lifts
are transverse to TN_L already in low jets, proving failure of X18's
rank criterion at every stage. At the rational seeds, this supplies the
characteristic-zero upper bound for the stated ranks. Nonzero modular
minors give lower bounds only; no field-characteristic argument is
used to assert an upper rank.

## 6. X20 complete mode spaces and second order

For the full spectrum, a nonzero stage-9 minor persists at nearby spatial
centers, while the analytic exceptional mode and the N_9 tangent give
the matching upper bound. Thus every nearby kernel is TN_9 plus the
same analytic mode. Its projection retains both strain and first strain
derivatives of the normalized witness. Any strain solution, lifted by
the theorem, therefore satisfies

    S_v=alpha S_*,   dS_v=alpha dS_*.

The same alpha comes from the single jet decomposition. Basepoint
profile normalization changes v by a nonzero constant scale plus a
Killing term, so both displayed projections transform together; it
creates no extra derivative term. Divide by a nonzero component of
S_* and differentiate to obtain `dalpha=0`. The remainder is Killing.
The formal version uses analytic matrix-inversion identities evaluated
on formally translated jets. Therefore all seven modes are convergent
and first-jet determined. The rotation spectrum is 0 (multiplicity 3)
and +/-i (multiplicity 2 each), semisimple; the translation adjoint has
two size-two nilpotent blocks and three size-one blocks. These follow
from the six-dimensional Killing algebra plus the invariant extra mode.

The invariant scalar reduction is independently consistent with the
cylindrical strain equations: eliminating Q and Z yields the two
operators (8.2) on `f=v_R/R`. Their derivative matrix is completely
specified by Leibniz coefficients, with no heuristic truncation claim.
The saved exact `Q(h)` elimination gives 19 pivots and coordinate rows
for `f_z,f_R`. Its minor has factors `h^33`, `(2h^2-1)^3`,
`(4h^2+1)^3`, and `144h^4-128h^2+31`; all are nonzero in
`h^2>1/2`, since the last quadratic in h^2 has discriminant -1472.
This supplies every-point differential identities and proves the
invariant classification, rather than a sample rank extrapolation.
The sub-referee reviewed this assembly and its exact output; an X21
independent small reassembly, if run, is named in a subsequent addendum.

For second order, clearing E1 and Q by F is an invertible triangular
row operation at F0!=0. Along two kernel vectors, differentiating
that row operation creates no extra terms modulo the Jacobian image.
The exact-Q code `q_arithmetic.py` uses a full coefficient product and
mixed automatic differentiation of the displayed polynomial equations;
`q_mixed.py` finds the entire rational kernel and identifies TN_10 as
its zero-normalized-strain subspace by dimension 63. Since N_10 is an
actual zero manifold, `H(TN,TN)` lies in im J by differentiation and
polarization. The ranks `900/916/917` therefore put `H(e,e)` outside
`im J+H(e,TN)`. For every transverse tangent `a e+t`, its quadratic
forcing modulo that space is the nonzero `a^2 H(e,e)`. This proves
obstruction at second order with arbitrary symmetric first-order
corrections, while saying nothing by itself about higher-contact
branches. The original exact-Q outputs and full two-prime AD checks
are explicit computational evidence, not a hand proof of the ranks.

Finally `Delta_* f(rho)=f''(rho)` makes spherical pressure surfaces
force `P'=0` by varying R on each sphere. The deformed flux
`psi=-rho-lambda R^4/8` instead has `Delta_*psi=-lambda R^2`, so
`I=1,P'=lambda` gives an exact pressure continuation. Eight separate
rank certificates establish regularity only at the listed eight values.
Their extrapolation to every lambda would be unjustified and is not
claimed.

## 7. Editorial precision

1. Retain the term **magnetic symmetry** for X18. Replacing it by
   “the pressure witness u is Killing” would make the statement false;
   the explicitly given exponential translation example refutes that
   replacement. The lane already states the correct normalization.
2. The X20 rotational invariant theorem's smooth version uses the
   required derivatives (five derivatives of f in the displayed
   prolongation). Analytic and formal statements have no regularity
   ambiguity; a bare C1 reading is not intended by that proof.
3. The pressure hypotheses and the real category must remain explicit.
   Neither the quotient geometry nor the transfer-rank argument is an
   assertion at C0=0, dp0=0, or over arbitrary complex characteristic.
4. No formal convergence of nonlinear B is inferred from finite-rank
   rigidity. Convergence in X20 concerns the classified *linear strain
   modes*, each explicitly a known analytic mode plus a Killing field.

## 8. Completed independent invariant-mode reassembly

`mhs_invariant_recheck.py` was run via `swarm/sw run X21` with a 60-second
limit and completed in 2.18 seconds; no run remains active. It imports no
lane code. It starts from the eliminated strain equations for Z_R,Z_z,
Q_R,Q_z, differentiates to obtain their compatibility operators, and
assembles the `20 x 20` prolongation by applying those operators and
subsequent derivatives to factorial-normalized Taylor monomials about
`R=1,z=h`. Thus neither the operators nor the prolongation matrix are
copied from the lane's assembly routine.

Exact arithmetic over `Q(h)` independently reproduced rank 19, pivots
0,...,18, the two coordinate RREF rows for f_z and f_R, the entire
reported RREF last column, and the factorization

    14495514624 h^33 (2h^2-1)^3 (4h^2+1)^3
        (144h^4-128h^2+31).

The final factor's discriminant was independently checked to be -1472.
Because the chosen minor is nonzero throughout the physical real domain,
row elimination is an identity with analytic unit denominators near every
allowed center. The f-gradient conclusion therefore applies to analytic,
sufficiently differentiable smooth, and formal invariant modes; it is not
a generic-rank assertion omitting exceptional real points. The remaining
one-dimensional top symbol in this finite matrix does not imply a free
all-order mode: the differential identities f_R=f_z=0 already force f to
be constant as a function/germ, and the original first-order reconstruction
then gives precisely the three invariant modes.

Outputs: `runs/mhs_invariant_recheck.json` and `.txt`. This upgrades the
invariant-mode computational input above from reviewed to independently
reproduced exact evidence. The large Cartesian stages remain the root's
separate computation.
