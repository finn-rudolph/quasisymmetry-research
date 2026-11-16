# Independent audit of the pressure line model

This note audits `line_model.py` against the accepted X32 finite-stage
model and M24's pressure normalization. No computational check is claimed
until its output is recorded in `runs/`.

## 1. Polynomial line constraints

Put `F=B.B`, `N=C(p) B+grad p cross B`, `u=N/F`,
`kappa=(C'-D)/C`, and take `a'/a=kappa`, `a(0)=1`.
For `v=u/a`, direct differentiation gives

    2 C F^2 a (S_v)_ij
      = C{F(partial_i N_j+partial_j N_i)
           -N_j partial_i F-N_i partial_j F}
        -F(C'-D){N_j partial_i p+N_i partial_j p}.             (1)

This is exactly `strain_numerator()`. At the base point `F=1`,
`C=c!=0` and `a=1`; thus its multiplier is an invertible formal
series. Its vanishing coefficients through any fixed degree are
equivalent, by triangular elimination, to the vanishing coefficients
of the normalized strain through that degree. This uses no variable
localization beyond the already fixed nonzero scalar `c`.

Stellarator parity makes all entries of `S_v` zero on the line except
`xy,xz` and their transposes. Retaining both components therefore
imposes precisely zero normalized strain along the line to the visible
order. The code does not rely on a truncated version of `S_v B=0`
to delete the second component.

## 2. Truncation

At stage `L`, the original unknowns have `p` degree at most `L`,
`B,C(p)` degree at most `L-1`, and `D(p)` degree at most `L-2`.
Formula (1) through spatial degree `L-2` needs `N` through degree
`L-1`, `F` through degree `L-1`, and `C'-D` through degree `L-2`.
`raw(L)` constructs these orders, including the otherwise symbol-free
profile coefficient `C_(L-1)` and `D_(L-2)`. In particular the model
does not reuse X32's residual-only `N`, which is one degree shorter.
All products prior to differentiation are retained to degree `L-1`,
so no missing higher coefficient can influence the retained constraints.

`line_step(L)` performs a full symbol solve even at the last stage,
then appends the line equations and applies only constant pivots.
Using X32's final-cokernel shortcut here would omit new line equations;
the default implementation correctly avoids it. Assuming X32's accepted
symbol and syzygy equivalence, the resulting model is equivalent to
the original invariant stage `L` plus the degree `0..L-2` line strain
conditions, with all higher coefficients at that stage retained.

The later `--compat-final` option intentionally uses the full MHS
cokernel at its final stage, with line constraints only through `L-3`.
This is a weaker finite model: every actual field with zero strain on
the line still projects into it. Consequently a target-vanishing result
for this weaker model is sufficient for the field base case, while a
nonunit result cannot be reported as a completion with line strain
through `L-2`. Its full final-level coordinates are existentially
quantified by the cokernel; saved high `X` placeholders are not zeros
imposed on the unknown jet.

## 3. Targets

Along the line, write a prime for `d/dx`. Since `p'(0)=1`,
`p''(0)=r`,

    v''(0)=u''(0)-2 kappa(0) u'(0)
      +[kappa(0)^2-kappa_p(0)-kappa(0) r]u(0),
    kappa(0)=(c1-d)/c,
    kappa_p(0)=(2 c2-d1)/c-(c1-d)c1/c^2.                    (2)

The coefficients `c2,d1` are ordinary power-series coefficients,
not derivatives; the factor `2 c2` is necessary and is included.
`targets()` computes (2) correctly from the complete stage-three
data. Parity makes `v_x` identically zero on the line, so its two
targets are all components of `v|_line''`.

For an actual equilibrium whose line strain vanishes, M24 Proposition
2P gives `v|_line''=0` iff `S_v=O(rho^2)` iff the quadratic part of
the witness at each line point vanishes. For finite jets, using the
two explicit targets is the primary algebraic statement; equivalence
with the entire quadratic witness requires the corresponding low
identities `div v=0` and `S_v B=0`, which hold at the required orders
once the original equations are prolonged sufficiently. All proposed
base-case applications concern stages at least six, where those
identities are available.

## 4. Export detail and scope

The Rabinowitsch equations test nonvanishing of each target separately.
A unit ideal for both tests implies both targets vanish on every jet
over the algebraic closure of the chosen field. A nonunit ideal alone
does not supply a rational or real jet. If `--rank` is passed, `W!=0`
is an additional restriction; a result from that run must state it.

The original exporter wrote literal `-1` in the saturation equations.
This is mathematically harmless, but the lane's strict input policy
requires all modular coefficients to be reduced. It was changed to
`+(p-1)` for positive characteristic, retaining `-1` over Q.

The inherited export `stats` contain the counts immediately before
the line equations are appended. The actual `equation_count`, saved
equations and separate `line=True` log record contain the post-line
data. This does not change the equations; summaries should use the
post-line record to avoid a misleading equation count.

## 5. Exact rational counterexample at stage six

**Computer-assisted proposition.** In the real second-jet slice
`(c,alpha,delta,d,c1,r,q)=(1,0,1,0,0,0,0)`, the stage-six base-case
assertion is false, even with `W!=0` and nonzero total-pressure
gradient. There is an exact rational invariant stage-six MHS jet
whose normalized strain vanishes along the line through degree four,
but `v|_line''=(-120,6)` in its `(y,z)` components. Its `W` is `24`
and `(p+F/2)'(0)=beta=2`.

**Finite proof and certificate.** `low_stage_counterexample.py`
constructs X32's complete constant-symbol model over Q and appends
the polynomial line conditions (1) at each stage three through six.
The final second retained compatibility equation is

    a c+5 b c-7 c^2+a+19 b-42 c-63=0,
    a=k3v1, b=k3v2, c=k3v3.

Here the temporary scalar `c=k3v3` is unrelated to `C(0)=1`.
Choose `k3v1=63`, `k4v3=54171/59`, and all other remaining free
coordinates zero. Direct rational evaluation makes every retained
compatibility equation zero. Substitution in the rational reconstructed
jet gives the complete coefficient list in
`runs/Bbasic_Q_L6_counterexample.json` (ordinary Taylor coefficients).

For an independent residual check, the script converts this list into
M19's original `Cart` system with `ExactRing` rational coefficients;
it does not use the cleared or reduced rows for this check. All 231
original stage-six rows vanish exactly. It separately constructs
`u=(CB+grad p cross B)/F` and `kappa=(C'-D)/C` in the original series
ring and checks all ten coefficients of

    partial_i u_j+partial_j u_i
        -kappa(u_i partial_j p+u_j partial_i p),
    (i,j)=(x,y),(x,z), degree x^0 through x^4.

Each is exactly zero. Since `a` is a formal unit, these are precisely
the desired line-strain coefficients. Finally formula (2) gives
`v_yxx=-120`, `v_zxx=6`, and the independent original-series construction
of `1/a=1-kappa(0)p+(kappa(0)^2-kappa_p(0))p^2/2+O(p^3)` gives the
same two numbers. The cross-product definition gives `W=24`.
These finite rational substitutions certify every assertion; no
floating-point tolerance or modular-to-Q inference is used. QED.

This is a finite jet, not a formal or analytic field. In fact the
specific third and fourth jet just displayed has no stage-seven
extension: with all those low coefficients fixed and every level
five through seven coefficient free, the exact model reduces to the
constant equation `1=0` (`low_stage7_probe.py`,
`runs/low_stage7_probe.txt`). That stronger nonextension claim is
restricted to the full specified low jet, not to its second jet.

**Stronger stage-seven counterexample.** Keeping the same third jet
(`k3v1=63`, other surviving `k3v*=0`) while leaving the fourth jet free
does admit stage-seven continuations. Exact constant-pivot elimination
leaves no retained equations and seventeen free coordinates. Setting
those seventeen coordinates to zero gives the rational coefficient list
`runs/Bbasic_Q_L7_counterexample.json`. The command

    swarm/sw run X36 swarm/X36/low_stage_counterexample.py --stage7

independently verifies all 364 original M19 rows, the twelve line-strain
coefficients through degree five, both target values `(-120,6)`, and
`W=24`, all over Q. Thus the same finite proof establishes that
`B_p(7)` is false, and any valid universal base stage must be at least
eight. The fourth jet differs from that in the preceding stage-six
example, so this does not conflict with its fixed-fourth-jet obstruction.

## 6. Stage eight survives; the fixed cubic branch ends at stage nine

**Computer-assisted proposition.** There is a rational, rank-two,
invariant stage-eight MHS jet with zero normalized strain along the
line through degree six and nonzero normalized-witness quadratic part.
The entire third-jet branch containing this example has no stage-nine
completion with the corresponding line-strain conditions.

The fixed third jet in physical Cartesian coefficients is

    p = x-z^2+63*x*y^2+6*x*y*z+4*x*z^2+O(|x|^4),
    Bx = 2*z-6*x*y-6*x*z+O(|x|^3),
    By = -x-(61/2)*x^2+6*y*z+4*z^2+O(|x|^3),
    Bz = 1+x-3*x^2+3*y^2+6*y*z+O(|x|^3),
    C(p) = 1+O(p^3), D(p) = 57*p+O(p^2).

Here `|x|` denotes the norm of the three Cartesian coordinates in the
remainder notation. All coefficients not displayed through the stated
orders are zero. The next orders of all fields and both profiles remain
free for the nonextension assertion.

**Proof.** Construct the stage-six line model over Q, specialize all
surviving cubic coordinates to zero except `k3v1=63`, and apply only
the recorded constant-pivot substitutions. Continue the full model
through stages seven and eight. Both stages retain zero equations;
there are nineteen free coordinates after stage eight. Their zero
specialization gives `runs/Bbasic_Q_L8_counterexample.json`.
`low_stage_counterexample.py --stage 8` independently verifies every
one of the 540 original M19 rows and all fourteen line-strain
coefficients through degree six, with `v_yxx=-120`, `v_zxx=6` and
`W=24`. The same original-series `1/a` computation described above
checks the normalized-witness quadratic target independently.
Thus `B_p(8)` is false even on the real rank-two locus with `P'(0)=2`.

For nonextension, continue the unspecialized fourth and higher jet
through stage nine. The complete symbol solve and the line conditions
leave five polynomial equations in only `k4v1,k4v2`; all other remaining
coordinates are unconstrained or rationally reconstructed by constant
pivots. The equations have 46 monomial terms in total, degree at most
four, and are saved verbatim over Q in `runs/low9_free4.ms.part0`.
The complete elimination and pivot history is in `low9_free4.json`.

`low9_certificate.py` computes five rational polynomial multipliers
using Singular and independently multiplies them by those five saved
equations using python-flint. Their sum is exactly `1`, not merely
zero modulo a prime or small in a floating-point norm. The multipliers
are saved in `runs/low9_certificate.singular.txt`; their term counts
are `3,3,6,6,6`. Thus the remaining ideal is the unit ideal over Q,
and therefore over every characteristic-zero extension, including R.
Since all prior substitutions divided only by nonzero rational
constants and every original higher coefficient was kept, no
completion of the displayed third jet was omitted. This proves the
stage-nine nonextension. QED.

The generator command is

    swarm/sw run X36 swarm/X36/low_stage7_probe.py --free4 --stage 9

and the certificate command is

    swarm/sw run X36 swarm/X36/low9_certificate.py

The generator skips its optional linear solve when the remaining
equations are nonlinear; the complete stage-nine export is already
written before that diagnostic. The certificate does not treat that
diagnostic as an exclusion.

Consequently the universal pressure base-case stage, if one exists,
cannot be below nine. The example does not establish `B_p(9)` for its
entire second-jet slice or for all second jets: it excludes only the
displayed fixed non-Killing third jet and all its higher completions.

## 7. The cylindrical pressure R statement fails at stage twelve

**Computer-assisted proposition.** There exists an exact rational
invariant stage-twelve MHS jet in the slice

    (c,alpha,delta,d,c1,r,q)=(1,2,1,1,2,1,3)

such that `dG=0` along the symmetry line through degree nine and
the normalized strain is nonzero (`t=3`), but

    alpha^2+(delta+1)q=10 != 0.

Every circular-cylinder pressure family has that expression zero.
Consequently the stage-twelve version of a pressure R statement
forcing those cylindrical second jets is false over R and Q. This
does not refute a broader R statement forcing `G=0` in a germ.

**Proof and reproducible certificate.** Use the complete `WLineModel`
with the stated fixed second jet. At stage three prescribe

    k3v0=0, k3v1=225/4, k3v4=0, k3v5=178/11.

The remaining stage-three coordinate is retained and is subsequently
determined by the genuine equations. Every stage through twelve has
a full symbol solve, then both components of `dG` on the line are
imposed through degree `L-3`. This is the full-final model, not the
weaker compatibility-only shortcut. Constant-pivot elimination leaves
zero retained equations and thirty free coordinates at stage twelve.
Set these thirty coordinates to zero. The complete rational coefficient
list is `runs/RQ_L12_counterexample.json`.

Run

    swarm/sw run X36 swarm/X36/r_q_counterexample.py --audit

It reconstructs every field and profile coefficient over Q and checks
all 1794 original M19 rows with the independent `ExactRing` evaluator.
It separately constructs `G=B.grad F` in that evaluator, differentiates
in `y,z`, and checks all twenty pure-x coefficients of degrees zero
through nine. All vanish exactly. Direct differentiation of the original
algebraic witness gives the normalized strain `t=3`; the second jet
gives the cylindrical-cone residual `10`. The denominators are all
nonzero rational constants. This proves the proposition. QED.

The third jet in physical coefficients has

    p3=(225/4)*x*y^2-35*x*y*z,
    Bx2=35*x*y,
    By2=(185/22)*x^2-(29/2)*y^2+6*y*z-2*z^2,
    Bz2=-(1/2)*y^2-6*y*z-3*z^2,
    C2=0, D1=178/11.

The suffixes denote homogeneous spatial degrees for p and B and
ordinary profile powers for C,D. The proof uses the exact rational
jet and original equations, not the two-prime reconstruction that
suggested the choice of low numbers.

The R implementation is also correctly truncated: `raw(L)` gives
`F` through degree `L-1`, so `grad(B.grad F)` is valid through degree
`L-3`. Both transverse components are imposed. Parity gives `G=0`
on the line, hence its tangential derivative vanishes automatically.
At `delta!=0` this is equivalent to `W=0` on the line, using `u(G)=0`
for an actual solution; the explicit `dG` formulation used here
does not require dividing by delta in a finite jet.

For completeness, the additional cylindrical targets in the code are
correct. Let `H_ab=p_ab/p_x` on the line for `a,b in {y,z}`. At the
normalized point, `H=[[q,-alpha],[-alpha,-beta]]`, so
`det H=-(alpha^2+beta q)`. Along a circular cylinder,
`H_x+H^2=0` and
`B_ab=H_ab(B_x-H B0)` in the normal block. Differentiating the quotient
at `p_x=1` gives `H_x=p_xab-r H`, exactly the code's formula. All
these targets depend only on the stored third jet.

### Extension through stage fourteen and the isodynamic alternative

The same exact low data survive the full stage-fourteen line model.
`r_q_counterexample.py --stage 14 --audit` leaves no retained equations;
the zero specialization of its remaining free coordinates gives
`runs/RQ_L14_counterexample.json`. The independent original-series
audit verifies all 2835 M19 rows and twenty-four `dG` line coefficients
through degree eleven, with the same `t=3` and cone residual `10`.
Therefore a cylindrical R assertion is false through stage fourteen,
not just twelve.

This stronger example is isodynamic to every reliably determined
order: `G=0` and `dF wedge dp=0` through bulk degree twelve, and

    F=f(p)+O(|x|^14),
    f(p)=1+2*p-(1735/33)*p^3-(338885/968)*p^4+... .

Every coefficient of `f` through degree thirteen is saved in the JSON.
The audit recovers them triangularly: since `p_x(0)=1`, after removing
the first `n-1` profile powers, the pure-x degree-n coefficient is
exactly the next candidate profile coefficient. It subtracts that
coefficient times `p^n`, then verifies that **every** residual spatial
coefficient of degrees at most thirteen vanishes. This is an exact
bulk check, not merely matching on the line. Degree thirteen is the
reliable order of `F` for stage-fourteen magnetic data; degree twelve
is the corresponding reliable order of `G` and `dF wedge dp`.

These observations support retaining `G=0` (isodynamic behavior) as
the pressure R alternative, without narrowing it to circular
cylinders. They do not establish an infinite formal extension, an
analytic isodynamic germ, or global compact surfaces.

The generic unspecialized stage-twelve Groebner calculation over Q
timed out at sixty seconds (`RgenericQ_probe.txt`). It was followed
by exact reconstruction and direct verification of the rational
specialized jets above. The timeout is not evidence of nonexistence.

## 8. A broader finite R target: the first nonzero normal part of G

For an actual stellarator-symmetric equilibrium, `G=B.grad F` is
odd in `(y,z)`, `u(G)=0`, and on a `dG=0` symmetry-line segment the
normal linear part of G vanishes identically. Its first possible
normal part is therefore cubic. At the normalized point
`u0=(0,-1,c)`. The normal-degree-two part of `u(G)=0` is

    (-partial_y+c partial_z) G3=0.

Thus `G3=gamma*(c*y+z)^3`, and `gamma` is precisely the ordinary
coefficient `G003=[z^3]G(0,y,z)`. This is a complete elementary
proof of the target choice; no cylindrical geometry is assumed.

`r_cubic_g_probe.py` tests this target on the complete invariant
pressure model with `dG=0` along the line. Since G is first order in
B, its spatial cubic part needs B through degree four, or weighted
level five. The subclass therefore retains **level five** when using
the final MHS-cokernel shortcut. A shorter retained jet would silently
set genuine target terms to zero. Its metadata records this retained
order and the exact line-condition order: `L-4` in compatibility-final
mode, or `L-3` in full-final mode. All third and higher coefficients
are free; optional `--free` arguments additionally free selected
second-jet parameters.

A unit ideal after adjoining `T*G003-1` would prove that the cubic
part vanishes on the tested finite jet variety, over that arithmetic
field and with any listed guards. This does not by itself prove
`G=0` for an analytic field: a pressure analogue of the vacuum
continuation argument, or further finite conditions controlling the
higher normal parts, is still required. A nonunit ideal alone also
does not establish a real jet or a field.

**Computed evidence on the generic fixed second jet.** For
`(c,alpha,delta,d,c1,r,q)=(1,2,1,1,2,1,3)`, the complete stage-ten
compatibility-final model (all higher jets free, `dG` line coefficients
through degree six) gives identically

    G3=gamma*(y+z)^3,
    gamma=-32*k3v1/15+120.

The ideal obtained by adding `T*gamma-1` is the unit ideal at both
primes 32003 and 65521. This is an exact modular CLAIM, on that fixed
second jet. It is consistent with the rational isodynamic stage-fourteen
jets above, whose `k3v1=225/4` makes gamma zero.

The unspecialized characteristic-zero model is exported in
`runs/RcubicG_p0_L10_G003.input.json`. The bounded sixty-second
Singular lift in `r_cubic_g_certificate.py` timed out before producing
a basis or certificate; `runs/RcubicG_certificate.json` records
return code 124 and the exact input hash. Consequently no rational
or real target-vanishing theorem is claimed from this computation.
The same script can run a longer lift and verifies a resulting literal
rational Bezout identity independently with python-flint. Its output
is streamed into chunks of at most 1.5 MB.
