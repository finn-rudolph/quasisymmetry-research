# Independent proof audit: X15, X17, and X16 Theorems 5 and 9

X21 sub-referee, 15 November 2026. This file audits written arguments by
rederivation. It does not import or execute another lane's equation assembly.
The independent arithmetic audit is owned by the X21 parent; statements below
depending on an exact rank explicitly identify that input. No new field or
numerical nonexistence claim is made. Only `swarm/X21/` is written.

## Verdicts

| Source/statement | Verdict | Qualification |
|---|---|---|
| X15 symmetric geometry, dimensions and analytic extensions | ACCEPTED | Local analytic charts; the gauge quotient dimension is a local quotient statement. |
| X15 exact family `N_L`, its dimension and exhaustiveness | ACCEPTED | Uses the established complete symbol compatibility theorem and M18 transfer; these uses are checked below. |
| X15 Theorem 1 and smooth/formal germ corollaries | ACCEPTED | Conditional on the displayed rank criterion, with precisely the stated finite differentiability. |
| X15 rank-12 stage-10 derivative and five tail directions | ACCEPTED | Follows from exact stage-9/10 ranks, independently reassembled elsewhere in X21. |
| X15 literal finite-tail branch | ACCEPTED, independently reproduced over Q | `tail_data_audit.py` imports only saved polynomial data and independently differentiates/multiplies sparse polynomials. |
| X15 strain linearization and ordinary-mode lemmas | ACCEPTED | Generalized zero modes must remain allowed, as the source explicitly says. |
| X17 exceptional translation family and all-order modes | ACCEPTED | The classified sector in Proposition 1 is translation-invariant `v`, not all of `V(B)`. |
| X17 `tail30.md`: persistent 30-dimensional `D` | ACCEPTED | The restriction to stream plus A, and removal of the mode's level-1 part, are essential. |
| X17 S5 and Theorem 3, including formal rigidity | ACCEPTED | Exact ranks 735/749/750 are the arithmetic input. No higher-contact gap remains once those hold. |
| X17 finite-type theorem and complete spectra at the two seeds | ACCEPTED | The final dimensions use separately certified stage-11 ranks 953 and 951. |
| X17 rotational second-order obstruction | ACCEPTED | Uses the stated exact rational mixed/pure ranks and excludes transverse first variation, not every higher-contact branch. |
| X17 conditional family theorem and 31 examples | ACCEPTED as stated | The family theorem is proved geometrically; the count 31 is a finite saved-certificate assertion, not a generic classification. |
| X16 Theorem 5 | ACCEPTED | Real `m`, real nonzero `k`, ordinary spherical chart; no witness equivariance assumption is needed. |
| X16 Theorem 9 | ACCEPTED | The single-valued regular flux potential in a neighborhood of the compact surface is essential and is stated. |

No substantive gap or error was found in these proof files. Two scope errors
in the report's condensed wording are recorded at the end.

## 1. X15: the symmetric finite-jet manifold

Stage `m` retains harmonic `chi` through degree `m` (constant omitted), `u`
through degree `m-1`, bracket/divergence equations through degree `m-2`, and
the dot equation through degree `m-1`. If the retained witness is Killing,
it is uniquely `K=v+Omega cross x`: differentiating the Killing equation
and permuting the three indices gives all second derivatives zero.

For Killing `K`, `[K,grad chi]=grad(K chi)`. Thus the bracket equations add
nothing to `K chi=1` through degree `m-1`. In analytic flow coordinates
`K=partial_t`, this is exactly the statement that the `m`-jet of `chi-t`
is independent of `t`. The apparent loss of one derivative is correct:
differentiating a degree-`m` jet lowers the degree by one. The remaining
equation for `f(y1,y2)` is a scalar analytic second-order elliptic equation.
The induced principal matrix is positive definite on the independent
covectors `dy1,dy2`, including at translation generators and at screw-axis
base points.

Noncharacteristic Cauchy data consist of `m+1` coefficients of `f(y1,0)`
and `m` coefficients of `f_y2(y1,0)`. Removing the potential constant gives
`2m` free coefficients. Coefficient recursion determines every other
retained derivative, and analytic Cauchy--Kowalevski realizes arbitrary
finite Cauchy data (take polynomial data). A transverse plane fixed near
one nonzero `K(0)` produces flow coordinates analytic jointly in `K` and
space. The same recursion/CK construction is analytic in its finite
parameters. Hence the six Killing parameters give `dim Sym_m=2m+6` and
analytic extension sections `Sym_(m-2) -> Sym_m`. No assumption about
periodicity, closed orbits, or a toroidal domain enters.

The projection to magnetic-potential jets is locally embedded on `U`.
For two witnesses differing by `D=d+Omega cross x`, the identities
`D chi=D F=D G=0` at the base force `d=0`: `dchi,dF,dG` are independent
because the common annihilator of the last two is spanned by the nonzero
witness and `K chi=1`. Differentiating `D chi` and `D F` once gives
`Omega cross B=Omega cross grad F=0`; these two vectors are independent
since `K F=0`, `K chi=1`, and `G!=0`. Thus `Omega=0`. The required
orders are available already at `m=3`, and the invertible linear systems
also give an analytic inverse to the projection.

The five-parameter gauge freeness argument is valid with positive spatial
and potential scalings. `|B0|` fixes potential scaling, independent `B0,u0`
fix rotation, and `G0!=0` fixes spatial scaling. This proves the local
dimension subtraction. Freeness alone is not a blanket assertion that an
arbitrary global quotient is Hausdorff; no such global quotient is needed.

## 2. X15: why the tail family is exact and exhaustive

For levels `i,j`, every quadratic term first occurs at equation level
`i+j-1`. Fix a symmetric base through `L-2` and an analytic symmetric
extension. Its arbitrary stage-`L-1` extension differs by an element of
`K_(L-1)`, of dimension `L+4`. The sole new obstruction at stage `L` is
the first transfer of that element: quadratic tail-tail terms begin at
`2L-3>L`. The transfer at zero strain on `U` has rank `L-3`, leaving
seven free parameters. Completeness of the symbol compatibility map,
including the divergence syzygies, then makes the full level-`L`
inhomogeneous equation soluble; its solution fiber is `K_L`, of dimension
`L+5`. Analytic constant-rank right inverses exist locally.

The explicit map is

`(b,h,k) -> sigma(b)+h+q(b,h)+k`.

Successive projections through levels `L-2`, `L-1`, and `L` recover `b,h,k`.
This proves injective immersion and an analytic inverse onto its image,
hence local embeddedness. Conversely every stage-`L` zero with symmetric
`L-2` projection must differ from `sigma(b)` in exactly these ways, so this
is the entire relevant set, not a selected family. Its dimension is
`(2L+2)+7+(L+5)=3L+14`.

The particular M18 transfer properties needed here and in Section 5 can
also be seen directly. In the real normalization `B0=e_z`,
`u0=(a,0,1)`, let `H=Hess chi0`, `U=grad u0`, `D=a partial_x+partial_z`.
The stream symbol is `(0,(psi_y,-psi_x,0))`. Its transfer is
`2(H13 partial_y-H23 partial_x) Delta psi`, onto the homogeneous
plane polynomials of degree `L-4`: both the planar Laplacian and the
nonzero directional derivative are onto. At a valid second jet,
`G0=2H33=-2aH13`, so the required nonzero `a,H13` follow from `G0!=0`.
The A symbol has `chi=f(x,y)` planar harmonic and
`u=(az f_xx,az f_xy,-a f_x)`. Every possibly `z`-dependent transfer
term is `z` times a derivative of planar harmonic `f`, killed by the
Laplacian; its transfer remains in the plane-polynomial space for
every valid second jet. The B symbol has `Dg=0,u=0`; its transfer is
`4 sym(U):Hess(partial_z g)`, which vanishes at zero strain. Thus the
zero-strain transfer rank really is `L-3`.

## 3. X15: nonlinear and formal conclusions

The exact embedded `N_L` gives the characteristic-zero upper rank bound
`rank J<=n-(3L+14)`. If equality holds, select this many independent rows.
Their zero set `M` is a manifold of dimension `3L+14` containing both
`Z_L` and `N_L`. The inclusion `N_L -> M` has invertible derivative,
so after shrinking it fills `M`. This proves `Z_L=N_L` without assuming
smoothness of the full zero set in advance.

For actual germs, `chi in C^L` and `u in C^(L-1)` suffice: translated
stage-`L` jets stay in the same open neighborhood, giving `S_u(x)=0`
at every nearby point. Differentiated Euclidean Killing equations then
make `u` affine with skew linear part. It is nonzero because `u.B=1`.

For formal germs, choose analytic coordinates in which the selected rows
are the transverse graph coordinates. Each strain component vanishes
on their common zero set, so analytic Hadamard division places it in
the ideal of those rows. Substituting the formally translated jet is
legitimate: its constant term is the finite base jet, and convergent
coefficient functions have well-defined formal expansions there. Every
selected row is formally zero by the full differential system. Thus all
coefficients of strain vanish. Equality of real zero sets alone would
not establish ideal membership; the explicit smooth graph does, which
is the extra fact correctly used by the proof.

The stage-10 derivative rank follows from the extension exact sequence:
`dim T Z9=41`, `dim T Z10=44`, and symbol kernel 15 give image dimension
29 and obstruction derivative rank `41-29=12`. Since `dim Sym9=24`,
its normal quotient has a five-dimensional kernel. At stage 11 the
analogous rank is `44-(47-16)=13`. These are consequences of the
certified full Jacobian ranks and compatibility completeness, not
numerically estimated ranks of a reduced map.

The five surviving directions are finite tails. A harmonic planar
stream polynomial gives an exact affine stage-`L` branch after one
linear correction; its degree-`L-2` witness term is not affine Killing.
This is consistent with germ rigidity because the base strain stays zero.
The stronger magnetic-asymmetry example in `tail_example.md` correctly
uses the distinct Hessian eigenvalues to force any low-order magnetic
Killing symmetry to be a multiple of `(1,0,1)`; its supplied correction
then excludes that last generator. The next-stage obstruction is a
coefficient identity, not a small residual. Its arithmetic is separable
from the geometric theorem and is clearly identified in the source.

The linearization identities in `linear_modes.md` also check directly:
`grad(B.v)=[v,B]+2S_v B` and
`Delta(B.v)=2 div(S_v B)-B.grad(div v)`. Hence the full linearized
system is exactly `Delta f=0, div v=0, S_v B=0, Kf=-B.v`.
For a nonzero Lie-`K` eigenvalue, `f=-(B.v)/lambda` is harmonic and
gives the claimed bijection. If `Kf=0`, then `v` annihilates
`chi,F,G`, so `v=0` on `U`. This last statement concerns ordinary
zero modes; it does not discard the generalized zero modes used by X17.

## 4. X17: the exceptional translation family

For the inverse-Gaussian seed, differentiation of `q'=wq^2` gives
`partial_zeta(-i bar(w)/(2q))=i|w|^2/2` and
`partial_bar_zeta(-i bar(w)/(2q))=-i bar(q)/(2q)`.
These prove zero divergence and show that the planar strain term cancels
the mixed `z` strain when applied to `B=(Re q,-Im q,1)`. The remaining
component vanishes by the Cauchy--Riemann equations. Also `B.v=P/2`
and `Kf=-P/2`, with harmonic `f=-zP/2`. At the base the given strain
is nonzero and `G=2,W=4`; the exact all-order mode is therefore outside
`T N_L` for every `L>=6`. This proves the all-order rank defect,
independently of modular ranks.

For the family classification in the translation-invariant sector,
write `w=H+iPsi`, `q=dw/dzeta`, `a=d_w log q=alpha+i beta`.
The third strain equation forces `v_z=R(Psi)`. The planar equations
integrate to `V=-bR/q+C(w)`, and zero divergence is precisely
`Re(qC')=-bR alpha`. Local holomorphic solvability is equivalent to
`Delta_(H,Psi)(R alpha)=alpha R''+2alpha_Psi R'=0`.
Because `alpha!=0` on `U`, either `R'` vanishes identically (Killing)
or never vanishes locally, giving `alpha=P(H)Q(Psi)`,
`R'=cQ^-2`, and the separation equations `P''=kappa P`,
`Q''=-kappa Q`. Thus both directions of Proposition 1 are valid.

Proposition 4's seven profile parameters are recovered from
`q0,a(0),a'(0),a''(0)` exactly as stated. In particular
`Re a''(0)=kappa A`, and the degree-four magnetic-potential jet
suffices to compute these derivatives. Since `A!=0,q0!=0`, this is
an analytic local inverse, not just an independent-parameter count.
Three independent translation components give total dimension ten.
The frame can be chosen real analytic locally in the nonzero generator,
so the construction supplies the analytic family required downstream.

Its map to stage-1 data is surjective on tangents: arbitrary `K0` gives
three parameters and complex `q0` gives the two transverse components
of `B0`; the remaining component follows from `K0.B0=1`. This is
the rank-five submersion needed in `tail30.md`.

The specified mode's stage-9 quadratic obstruction follows from
`rank J9=552`, `rank[J9,Q]=553`. It is correctly distinguished from
unrestricted nonlinear rigidity: adding a symmetric tangent changes
the quadratic forcing.

## 5. X17: the persistent family and division argument

Subtract a tangent to the ten-dimensional exceptional family with the
same first-level components as the extra mode. This preserves the full
linearized equations and the nonzero base strain, while making `e1=0`.
This subtraction is possible by the preceding rank-five submersion;
it is not a normalization available for an arbitrary exceptional family.

At level 9, stream plus A has dimension `10+2=12`. Its transfer is onto
the fixed seven-dimensional `P6(x,y)`, so the kernel `H_s` has dimension
five. Do not add the two B directions: their transfer acquires components
outside `P6` under nonzero-strain variation. For each such `h`, use the
exact X15 construction to add its level-10 correction and arbitrary
15-dimensional top-symbol element `k`. The resulting
`z=s+h+q_s(h)+k` is a zero. The base family's parameters are recoverable
at level 4, then `h` at level 9, then `k` at level 10, proving an embedded
manifold `D` of dimension `10+5+15=30` inside `N10`.

At every point of this `D`, the only retained interaction of the
normalized extra mode with the tail is `e2` paired with `h9`, at
equation level 10. Interactions with level-10 tails would need `e1`,
which is zero. Its obstruction is `(delta T_s[e2])h`. Since stream
plus A stays in `P6` for all valid second jets with the first jet fixed,
this derivative also stays in `P6=im T_s`. A level-9 stream correction
cancels it; compatibility completeness supplies a level-10 correction.
Pairings of either correction with background tails have level above 10.
Thus the cancellation is exact for finite tails, not merely first order
in their size. The corrected mode still has nonzero base strain, so it
is transverse to `T_z N10` at every `z in D`. This completes the
geometric hypothesis which a dimension count alone would not establish.

For clarity, here is an independent derivation of S5's nonlinear step.
At a corank-one point with `dim N=d`, select `n-d-1` equation rows.
Their zero set `M` has dimension `d+1`. Put `N={a=0}` on `M`.
Every remaining equation has analytic factorization `E_j=a h_j`.
At the base `h=0`; modulo `im J`, the derivative of `h` consists of
the mixed Hessian `H(e,TN)` and half the pure Hessian `H(e,e)`.
Second derivatives of the graph parametrization only add `im J`.
Also `H(TN,TN) subset im J`, obtained by differentiating curves in
the exact zero manifold. Consequently replacing `e` by `e+t`,
`t in TN`, does not change the total mixed/pure quotient rank.

At a point of `D`, an extra Jacobian kernel vector transverse to `N`
forces `h=0`: all tangent derivatives of `E|M` along `N` already
vanish, and the only remaining derivative is `h da`. If `rank Dh=r`,
choose `r` independent components. Their common zero set has dimension
`d+1-r` and contains the embedded `D` of that same dimension; inverse
function theory makes the two equal locally. Thus every `h`-zero lies
in `N`, and an `E`-zero off `N` would be impossible. For X17,
`d=44`, `r=750-735=15`, giving precisely the dimension 30 just proved.

The formal claim is stronger than equality of real zero sets and is
also justified. In analytic coordinates given by the independent
`h` components, `a` vanishes on their common zero set `D`, hence
`a=sum c_j h_j`. Multiplying gives `a^2=sum c_j E_j` on `M`.
The selected rows eliminate the transverse coordinates to `M`, so
this is an identity in the local analytic equation ideal modulo those
rows. Formal spatial translation of a full solution gives `a^2=0`;
the formal power-series ring is an integral domain, so `a=0`.
Every strain component vanishes on `N`, and therefore vanishes
formally as well. The theorem excludes arbitrary contact order.

The family-extension theorem uses the same construction wherever its
rank tests hold. Its modular tangent-basis lifting justification is
valid: a good maximal minor of `[J;base strain]` permits rational
Gaussian elimination with denominators invertible at the chosen prime.
Thus modular mixed columns lift to genuine rational tangent columns.
The explicit `D` supplies the characteristic-zero upper bound 750;
modular vanishing is not used as an upper-bound argument. This proves
the logic of the certificate method, without re-running all 31 cases.

## 6. X17: finite type, spectra, and rotational quadratic obstruction

The scalar reconstruction from `h=B.v` is correct:
`v=2B(h)E_F+(grad F.grad h+2B^2(h))E_G+h E_chi`.
Its residual `[v,B]-grad h` annihilates `chi,F`, so its only independent
component is the scalar third-order operator `P`, whose principal
symbol is `-2(B.xi)^3`. The harmonic contraction identity gives the
necessary scalar system `Delta h=0,P h=0`.

Taking three commutators with `Delta` yields a degree-six principal
symbol which on `B.xi=0` is `-96(Hess chi(xi,xi))^3`: each Poisson
bracket differentiates one of the three factors `B.xi`; all other
terms still contain such a factor and vanish on that hyperplane.
The two complex null lines in `B`-perpendicular avoid the Hessian
quadric exactly when its real transverse tracefree part is nonzero.
The symbols of degrees 2,3,6 therefore form a regular sequence.
The quotient Hilbert series `(1+s)(1+s+s^2)(1+...+s^5)` has length
36 and top degree 8. This proves finite type at order 9 and the
dimension bound, without an assumed complete Fourier decomposition.
For translation backgrounds, `G!=0` forces the required transverse
Hessian condition by the explicit null-line calculation in the source.

Solving the ninth derivatives gives an analytic first-order complete
system for derivatives through order eight. Its radial analytic ODE
has the unique formal recursion of an existing formal solution, proving
convergence. It does not assert that arbitrary initial data satisfy all
compatibilities. The resulting finite-dimensional Lie-`K` action has a
Jordan decomposition, which justifies including every generalized mode.

Every `v in V(B)` lifts to a full linearized pair: integrate
`Kf=-B.v` along Killing flow; its Laplacian is then invariant, and
a transverse elliptic analytic/formal solve removes that Laplacian.
Thus the stage-11 ranks 953 (Gaussian) and 951 (rotation), combined
with X15 tails and the explicit one/three modes, leave no further
witness eight-jets. Finite type upgrades this to full germ classification.
The invariant rotation calculation is independently reversible: with
metric `d rho^2+rho^2 sech^2 t(dt^2+dphi^2)`, the strain equations give
`Q_t=0`, `V_t=P_rho`, `V_rho=-Q_rho-P_t/m`; divergence gives
`P=(2 tanh(t)I(rho)+A(t))/rho^2`. Compatibility yields the stated
Euler equation for `I` and two-dimensional ODE for `C`. Its solutions
are exactly two axial Killing directions plus three non-Killing modes.

The rotational second-order argument correctly quotients by ALL mixed
terms `H(e_i,TN)`, not just by `im J`. If its six displayed pure
quadratic columns are independent in that quotient, the coefficients
`a^2,ab,ac,b^2,bc,c^2` must all vanish. Over either R or C this forces
`a=b=c=0`. The tangent `TN` must be selected using strain through
degree one, as the source does; base strain alone would miss one mode.
This proves the stated transverse-first-variation obstruction, and
does not by itself decide higher-contact branches.

## 7. X16 Theorem 5: rederivation of the angular contradiction

Put `ell=k^2`, `s=cot theta`, `p=f'`. Harmonicity gives
`p'=-sp-[m(m+1)+ell(1+s^2)]f`. The weights of `F,G,H` under dilation
and rotation give `HF/G^2` weight zero. Their action on `(F,G)` has
determinant `2kFG`, nonzero wherever `G!=0`. Since the witness
annihilates `F,G,H` and is nonzero, it is independent of these two
similarity generators. Thus all three independent derivatives of
`HF/G^2` vanish: it is a constant. The resulting identity is the
denominator-free analytic ODE identity `VR=cT^2`, which continues
on the entire ordinary interval `0<theta<pi`. Only this scalar identity
is continued, not the witness or its coordinate chart.

For an independent check of the crucial formula, at `f=0` write
`M=m^2+ell(1+s^2)` and `A=2m^2-2m+2ell(1+s^2)`.
Then `R=p^2`, `R'=-2sp^2`, and
`R''=2(1+3s^2-m)p^2`. Consequently
`T=-2sp^3` and
`T'=[A+2-2m+8s^2]p^3`, giving
`V=2[(ell+4)s^2+ell+(m-1)^2]p^4`.
The ratio at such a zero is therefore exactly
`(ell+4)/2+[ell+(m-1)^2]/(2s^2)`.

With `tau=log tan(theta/2)`, the angular equation becomes
`f_tau_tau+[k^2+m(m+1)sech^2 tau]f=0`. A nontrivial real solution
has nonvanishing phase-space radius. Its Prüfer phase derivative is
bounded below by `|k|/2` sufficiently far toward either pole, hence
there are infinitely many simple zeros with distinct unbounded `s^2`.
The preceding ratio cannot be constant because
`ell+(m-1)^2>0`. If `G` vanished identically on an initial open patch,
analyticity would force `T` identically zero on the interval, also
contradicted by the same zero formula. This excludes every open patch.

At an ordinary spherical point the formal angular ODE converges;
on `U` the witness reconstructs rationally from the convergent potential
with unit denominator `W`. Thus a formal solution there would produce
the excluded analytic solution. Realness of `m,k` and `k!=0` are
essential for positivity and oscillation, and are explicitly stated.

## 8. X16 Theorem 9: compact regular flux surfaces

For a spatial similarity `L_K g=2lambda0 g`, the cross-product tensor
has Lie weight `lambda0`. The asserted brackets of `B,u` give
`[K,B cross u]=-lambda0(B cross u)`. Comparing with
`[K,grad psi]=grad(Kpsi)-2lambda0 grad psi` yields
`Kpsi=lambda0 psi+c`, with a single constant on the connected
neighborhood.

For `lambda0=0`, apply the divergence theorem to the globally defined
Killing field on the bounded region enclosed by the embedded surface.
Its normal component is the constant `c` times the fixed-sign positive
factor `1/|grad psi|`, so `c=0`; therefore `K` is tangent. Compactness
makes its restricted flow complete. Translation/nonzero-pitch screw
orbits are unbounded. A pure rotation has a common period, after which
the ambient flow and its differential are the identity; nonzero real
character `a` would nevertheless multiply `B` by a nonunit exponential.
That contradicts `u.B=1`.

For `lambda0!=0`, translating to the unique zero gives
`K=lambda0 x+Omega x`. If tangent to the surface, its noncentral
exponentially growing/decaying radial orbit contradicts compactness.
Otherwise it is everywhere transverse and the center is excluded.
The map `P(x)=exp[-log|x| Omega/lambda0]x/|x|` has kernel exactly
`span K` and maps the compact surface locally diffeomorphically to
the sphere. A proper local diffeomorphism is a covering; its image is
open and closed, hence all of `S^2`. Connectedness and simple
connectedness imply that the surface itself is a sphere. But the
tangent field `B` is nowhere zero because `u.B=1`, a contradiction.
This argument requires no global extension of `B,u,psi` to the enclosed
volume, only the globally defined spatial similarity `K` and the
stated neighborhood hypotheses.

## 9. Scope corrections in the report, not errors in these proofs

1. `reports/quasisymmetry.tex` in round 4 says that solutions invariant
   under homotheties have no Euclidean symmetry. X16 Lemma 11 proves
   this for the multiplicative homogeneous character `m!=0` on `U`.
   Degree-zero homogeneity is instead rigid/symmetric, and the separate
   additive-character branch even contains the explicit symmetric
   harmonic potential `log(r+z)+b phi`, `u=(1/b)partial_phi`, `b!=0`.
   The phrase “degree-zero homogeneity ... excluded” should mean
   “excluded as a source of non-symmetric germs on U,” not nonexistence.
2. “Every non-zero first variation is obstructed” should be “every
   nonzero transverse first variation,” allowing arbitrary symmetric
   first-order additions in the rotational quadratic theorem.
3. The report's open-dense wording can be justified beyond the referee's
   component-qualified wording: the entire nonvanishing-Killing
   `Sym_m` is connected, being an affine bundle with connected fibers
   over `(R^3\{0}) x R^3`. A minor nonzero at a seed is a nonzero
   analytic function on that connected manifold; its nonvanishing
   set is dense, and remains dense on the open subset `U`. This
   connectedness argument should be supplied if global open density
   on all of `Sym_m cap U` is intended. The local rigidity theorem
   itself does not need the density assertion.
4. Lines 1135--1137 say that all higher-contact normal directions except
   two were excluded. For unrestricted finite-stage curves, X19 leaves
   THREE directions: pure log, pure P2, and the zero-base-strain
   combination `[2/3:40/9:1]`. Only `blowup_geometry.md` Corollary B5
   removes that third direction, under the extra assumption of a jointly
   analytic parameter/spatial family of actual germs, or a formal
   parameter series whose spatial coefficients are analytic on a common
   neighborhood. Its fixed spatial dilation evaluates coefficients away
   from the original base point. It therefore does not establish the
   reduction from three to two for arbitrary finite-stage branches or
   wholly formal spatial germs. The report should state this restriction.

All corrections can be made in the report by the orchestrator. This
referee has not edited `reports/` or any other lane's directory.

## 10. Independent exact finite-tail data audit

The follow-up script `swarm/X21/tail_data_audit.py` reads ONLY the saved
ordinary Cartesian polynomial coefficient arrays `chi0,u0,chi1,u1` from
`swarm/X15/runs/tail_example.json`; it imports no old equation assembly.
Its own sparse-polynomial differentiation and multiplication use Python
`Fraction`, with the amplitude as a fourth independent variable. The run

`SW_TIMEOUT=60 swarm/sw run X21 swarm/X21/tail_data_audit.py`

completed successfully well under 60 seconds. Exact outputs are
`runs/tail_data_audit.json` and `runs/tail_data_audit.txt`.

The independently verified identities are:

- Full polynomial harmonicity is exact, and every amplitude coefficient
  of stage-10 divergence/bracket/dot residuals is zero.
- `G0=-2`, `W0=-24`.
- The degree-seven coefficient of `Delta(u.grad |B|^2)` at `y^6 z`
  is exactly `-20160*t`; every nonzero degree-seven term is linear in
  amplitude. A separate assembly from
  `Delta(B.grad(u.B-1)+B.[u,B])` gives the identical whole polynomial.
- `[y^8 z]((partial_x+partial_z)chi1)=-9`.
- The background Hessian has trace zero, squared trace 12, rank two,
  and kernel `span(1,0,1)`, hence characteristic polynomial
  `lambda^3-6lambda` with distinct eigenvalues. This verifies the
  low-order step forcing a possible magnetic Killing generator to be
  a multiple of that translation; the coefficient `-9` excludes it.

This upgrades the finite-tail arithmetic from reviewed source-certificate
logic to an independent characteristic-zero reproduction within X21.
