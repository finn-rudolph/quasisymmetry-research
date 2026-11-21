Last updated 2026-11-21 15:02 by X39 (Codex)

# The crossing obstruction tower: what differentiation does

Evidence convention: hand proofs below are complete arguments but **unrefereed**.
The continuation in `allstage_work.md` and `allstage_symbolic.py` establishes the
canonical image for every L>=9 by an exact indeterminate-degree identity, with
a separate sliding-fibre proof for hg!=0. `finite_presentation.md` adds effective
generation/relation bounds; `moving_audit.md` treats the affine connection.
Rational samples remain CLAIMs about general parameters. No statement decides
(AX)(i), and the constant-coefficient conclusions concern a frozen low jet.

## 1. Three meanings of generation

Let V_L be the space of homogeneous polynomials of degree L-4, odd under
(y,z)->(-y,-z), with only terms containing z. Let I_L be the image of M63's five
fibre columns, and K_L=I_L^perp. Write pi for deletion of z-free terms. A derivative
D gives a dual lift lambda -> lambda o pi D.

There are different assertions:

1. **Weak containment:** K_L is contained in the span of all lower lifts. The
   span can contain functionals which do not belong to K_L.
2. **Generation by admissible lifts:** K_L equals the sum, over D, of
   `(lift_D K_lower) intersect K_L`.
3. **Nonlinear differential closure:** actual obstruction functions, including
   their coefficient derivatives and affine residuals, generate a differential
   ideal whose constraints are preserved by a specified motion.

The prior test measures (1). It does not measure (2) or (3). At a generic rational
background, its stage-11 span has dimension 13, while K_11 has dimension 12.
Requiring each derivative family to annihilate the fibre leaves dimension 10.
At stages 12--17 the admissible sum has codimension 1 in K_L. Two independently
written PDE engines reproduce these counts. See `runs/admissible.txt` and
`runs/independent_admissible.txt`.

This does not invalidate cancellation between different differential consequences:
such cancellation can be useful. It does invalidate treating the frozen K_L as
a module closed under the named derivative operations. Nor does a failure of (2)
prove that the nonlinear problem requires infinitely many independent functions.

## 2. A canonical form of the image

Set, for L>=9,

    m=L-7, r2=x^2+y^2, R_j=Re(x+iy)^j, S_j=Im(x+iy)^j,
    H=h+2s, P=5h+4s, v=g-4h+4s,
    E=(s-h)P, beta=3Pv, t=36h(2h+s)=12(H^2-E).

Assume hgs != 0. Let Omega be exactly M63's intrinsic polynomial (`result.md`
Sec. 5), and put

    alpha=-Omega/(17920hs) - 3H^2/2,
    c_m=(4alpha+30E+(m-3)beta)/(m+1).

The following four polynomials span the five-column image:

    A_m = z R_(m+2),
    B_m = z x^(m+2),
    C_m = -2H z r2 R_m + z^2 S_(m+1),
    D_m = z(t y^2 R_m + c_m r2 R_m) - 6H z^2 y R_m + z^3 R_m.       (CF)

**Evidence for (CF).** `canonical.py` proves equality of the coefficient
polynomials with h,g,s and all invariant free 3- and 4-jet entries symbolic, for
every L=9,...,19. It works modulo the harmonic and x-only z columns, which are
exactly A_m and B_m. Every coefficient is checked, not only the pivots. The
4-jet drops out. These original checks were finite-stage; the subsequent exact
indeterminate-degree proof is in `allstage_work.md`. The second PDE engine checks
the image spaces at specified rational backgrounds; its log states the stages
actually checked.

The formula also explains a failed intermediate guess. Initially D_m was guessed
with `12H^2 y^2 R_m+a_m r2 R_m` as its z coefficient. This fits stages 9 and 10,
but fails at stage 11 by `-16 E y^6/5`, modulo the chosen harmonic/x-only gauges.
The general missing term is

    12E/((m+1)(m+2)) (y d_y-4)(y d_y-2) R_(m+2),

modulo an x-only term. Using
`2y S_(m+1)=r2 R_m-R_(m+2)` reduces this correction to (CF).
The simple two-stage guess therefore would have missed the y-direction defect.
The failed test is retained in `runs/canonical.txt`; the corrected check is
`runs/canonical_corrected.txt`.

The originally conditional hypothesis below was equality of (CF) with the
actual five-column image. It is now established exactly at every L>=9 in
`allstage_work.md`, which also exhausts nonempty sliding fibres
Z_(L-1)->Z_(L-4), modulo the top symbol, when hg!=0. This includes s=0;
h=0 remains outside that fibre argument. It does not describe every later
fibre over a single fixed six-jet or supply nonlinear formal integrability.

## 3. All-stage derivative lemma (hand proof, using CF)

For the image (CF), let p_m=z r2 R_m. For m>=2, p_m is not in I_m=span(A_m,B_m,C_m,D_m).
Indeed its z^3 and z^2 coefficients force the D and C coefficients to be zero.
If p_m=a A_m+b B_m, applying Delta_2 to the z coefficient gives
`4(m+1)R_m=b(m+2)(m+1)x^m`, impossible for m>=2.

The recurrence `(m+1)c_m-m c_(m-1)=beta` gives, modulo the indicated target image,

    pi d_x D_m   = beta p_(m-1)                 mod I_(m-1),
    pi d_xx D_m  = 2m beta p_(m-2)              mod I_(m-2),
    pi d_yy D_m  = -6m g P p_(m-2)              mod I_(m-2).       (D)

The corresponding derivatives of A,B,C lie in the target image. All the axis
identities are exact:

    pi d_zz D_m = 6 A_(m-2),
    pi d_yz D_m = -3m C_(m-2)-6H(m+2) A_(m-2),
    pi d_yz C_m = 2(m+1) A_(m-2),
    pi d_zz C_m = 0,

and the projected yz/zz derivatives of A,B vanish.

Proof details. Use d_x R_j=jR_(j-1), d_y R_j=-jS_(j-1),
d_y S_j=jR_(j-1), and

    d_x(r2 R_m)=R_(m+1)+(m+1)r2 R_(m-1),
    2y S_(m-1)=r2 R_(m-2)-R_m.

Differentiating D_m in x gives m D_(m-1), a harmonic z term, and
`((m+1)c_m-m c_(m-1))p_(m-1)`. Differentiating again gives the first two
congruences. For yy, first compute Delta_2 D_m: its z^2 term is
`12Hm S_(m-1)`, and its z term, modulo harmonic polynomials, is
`-2m t r2 R_(m-2)`. Subtract `12Hm C_(m-2)` to obtain
`(24mH^2-2mt)p_(m-2)=24mE p_(m-2)` modulo the image.
Subtract the xx congruence: `24mE-2m beta=-6mgP`.
Direct differentiation gives the four axis identities. The same elementary
identities applied to C show its x/xx/yy derivatives stay in the target image;
this is immediate for A and B. This proves (D).

Each full-row derivative map is onto V_lower (integrate the desired monomial in
the named variables), so its dual lift is injective. Its failure to map K_lower
into K_high is dual to the image of `I_high` in `V_lower/I_lower`.
By (D) this failure has rank exactly one when the displayed scalar is nonzero,
and zero when it is zero. This proves the line/axis dimension statements without
counting unknowns. Use m>=3 for x and m>=4 for the second derivatives.

Consequences on hgs != 0:

| Motion | Transfers every functional precisely when |
|---|---|
| d_x or d_xx | (5h+4s)(g-4h+4s)=0 |
| d_yy | 5h+4s=0 |
| d_yz or d_zz | always |

These are all-stage identities using the now established CF. The factor
`g-4h+4s=2a'(0)` has an immediate geometric meaning. `plane_audit.md` gives a
geometric characterization of `5h+4s`, without explaining its ratio 5/9. It changes derivative
transfer, not the rank four of the original image.

## 4. Why one new admissible direction persists (hand proof, using CF)

Suppose hgs P v != 0. For each of x,xx,yy, a lower functional whose lift is
admissible must annihilate p_lower, by (D). But

    pi d_x p_m  = (m+1)p_(m-1)+A_(m-1),
    pi d_xx p_m = m(m+1)p_(m-2)+2(m+1)A_(m-2),
    pi d_yy p_m = -m(m+1)p_(m-2)+2(m+1)A_(m-2),
    pi d_yz p_m = pi d_zz p_m = 0.

Therefore p_m annihilates the sum of all individually admissible lower lifts.
Since p_m is not in I_m, some element of K_m does not annihilate it. The sum is
strictly smaller than K_m at every stage L>=11. This proves codimension **at
least one**, not the stronger sampled value of exactly one from stage 12 onward.
At stage 11 the actual computed codimension is two.

Thus simply taking admissible x,xx,yy,yz,zz derivatives never completes the
generic frozen tower in finitely many stages, if (CF) holds universally. This
does not rule out mixed derivative combinations, a moving connection, or finite
nonlinear differential closure.

## 4a. Mixed operators restore finite generation (hand proof, using CF)

There is a positive answer in the frozen model after choosing the operators
correctly. Define constant-coefficient operators

    Q = g d_xx + v d_yy,     R = (d_xx+d_yy)^2,     W = d_zz.

All three preserve the annihilator tower. For Q the defects in (D) cancel:
`g(2m beta)+v(-6mgP)=0`. For R, direct calculation gives
`Delta_2^2 D_m=8t z d_yy R_m`, which lies in the harmonic A-column;
`Delta_2^2 C_m=0`; A maps to zero and B to the lower B-column.
W was already handled. The yz operator can also be included.

Freeze the low jet over a characteristic-zero field k, assume hgs != 0 and
**h != s**, and identify coefficient functionals with polynomials in dual
variables xi,eta,zeta by dividing each monomial weight by its factorial. Then
derivative lift is ordinary multiplication. Let

    q=g xi^2+v eta^2,   r=(xi^2+eta^2)^2,   w=zeta^2,
    S=k[q,r,w].

The polynomial ring k[xi,eta,zeta] is finite over S. To prove this, adjoin
b=xi^2+eta^2, which is integral since b^2=r. Then

    xi^2=(q-v b)/(g-v),  eta^2=(g b-q)/(g-v),  zeta^2=w,

where g-v=4(h-s) != 0. Each dual variable is integral over S[b], so adjoining
them produces a finite S-module. The direct sum K of the homogeneous K_L for
L>=9 is an S-submodule of this finite module, by the three operator identities.
S is Noetherian, hence K is finitely generated over S.

This proves **finite generation of the canonical frozen model for hgs(h-s)!=0**,
without claiming six generators, a uniform degree bound, or nonlinear closure.
For the frozen sliding-fibre PDE tower, CF is now established at all stages
L>=9. The effective bounds and the h=s failure are in `finite_presentation.md`
and the last section of `allstage_work.md`; no moving closure follows.
The guard h=s belongs to this proof of finiteness, not to M63's image rank.

A small exact model experiment (`model_generators.py`, `runs/model_generators.txt`)
at h,g,s=(2,3,5), alpha=7 finds the following minimal graded counts **through
stage 30**. These are counts over the named fixed operator rings, not universal
counts of essential nonlinear conditions:

| Ring of lifts | New seeds at stages 9,10,11,12 | New seeds at stages 13--30 |
|---|---|---|
| Q,R,zz | 5,5,2,2 (total 14) | zero |
| Q,R,zz,yz | 5,5,1,1 (total 12) | zero |

All chosen lifts are checked to annihilate the model image. A degree bound or
a presentation of the module would be needed to certify that these lists are
complete beyond stage 30. This is a concrete finite algebra problem, much
smaller than the nonlinear common-zero question of AX.

## 4b. The zero-strain model has three minimal seeds (conditional hand proof)

On s=0, hg Omega0 != 0, the specialization of (CF) has image

    span { z R_(m+2), z x^(m+2), z r2 R_m, z^2 S_(m+1) }.          (CF0)

To see the specialization, use the surviving SH, SB and K columns, and multiply
the normalized D column by hs before taking s=0. Its limit is the nonzero
multiple `-Omega0/(4480(m+1))` of z r2 R_m. K's z part can then be removed.
This argument is exact at the checked stages; assume (CF0) for the all-stage
model, including the following explicit low-degree continuation: use (CF0)
also at m=0,1 (degrees 3,4), and use the entire row space as the image at degrees
below 3. This defines the model there; specialization of the checked m>=2
formulas alone does not certify the low-stage PDE image.

Over the parity-preserving derivative ring
`k[xi,eta^2,eta zeta,zeta^2]`, its annihilator is minimally generated by

    zeta^3,                         degree 3, stage 7;
    eta zeta^2 (xi^2+eta^2),        degree 5, stage 9;
    eta^2 zeta (xi^2+eta^2)^2,      degree 7, stage 11.            (G0)

Proof. Terms with z exponent >=3 are annihilated by the first generator and
its multiples. In the z^2 layer, the image is the one-dimensional odd-in-y
harmonic space; the dual condition is `eta (xi^2+eta^2)`, with all its
even-in-y multiples. This follows also by dimension: the Laplacian maps odd
homogeneous polynomials onto the two-degrees-lower odd space and has a
one-dimensional kernel. In the z layer, the image is the three-dimensional
space spanned by R_n, x^n, r2 R_(n-2), for n>=4. Each is killed by
`d_yy Delta_2^2`; multiplication by its dual polynomial
`eta^2(xi^2+eta^2)^2` is injective on even-in-y polynomials. Its homogeneous
cokernel has dimension three for n>=4, so it gives the entire annihilator
(for n=4,5 there is no condition). The lower degrees agree by direct dimension
inspection. This proves generation layer by layer. None of (G0) follows from
the other two: the new degrees and smallest z exponents separate them. QED.

Thus the prior count "five at stage 9 plus one at stage 11" is a count starting
at stage 9, not a minimal count for the zero-strain tower. This is a theorem
about (CF0), conditional for the full PDE tower, and says nothing about the
different rank-three locus Omega0=0.

## 5. The exact stage-9/10 defect

Let l5_10 be M63's fifth functional with its displayed normalization. The inverse
x lift is defined by dividing a row weight at (a,b,c) by a and moving it to
(a-1,b,c); this is possible for all invariant stage-10 monomials. Direct exact
symbolic evaluation gives

    inverse_x(2240hs l5_10)(G,SH,SB,K) = (0,0,0,0),
    inverse_x(2240hs l5_10)(X0_9)
       =4300800 h^2 s^2 (5h+4s)(g-4h+4s).                       (E10)

`defect.py` and `runs/defect.txt` contain the identity computation. The independent
engine evaluates the same identity on its own backgrounds (including a nonzero
control), and rejects the old assertion that the loss occurs everywhere on
hgs != 0. At the two planes in (E10), all five stage-10 functionals are x lifts
of stage-9 functionals. Away from them exactly four are.

## 6. Actual derivatives and the two proposed formulations of AX

Let R=Phi_5 and f=lambda(y)R on an ambient jet chart. Translation covariance gives

    V_x f = (V_x lambda)R + (lambda o d_x)Phi_6.

At a full stage-9 jet R=0. The first term vanishes even for a jet-dependent lambda.
This proves the derivative interpretation of the four existing symbolic
identities:

    F1=V_x f1, F2=V_x f2, F3=V_x f3, F4=(V_x f4)/3,

with the normalizations of X39's prior script. Every raw invariant stage-10 row
is an x derivative of a raw stage-9 row, because its x exponent is positive.
The fifth is new only **after fibre elimination**: generally its inverse lift
does not annihilate X0_9. Along z, the full stage-10 condition is the odd
stage-9 linearized system evaluated on the axis re-centring vector (M63's
refereed equivalence). The second-order zz/yz statements above concern frozen
row spaces; yz also differentiates in the transverse y direction.

An x translation preserves the half-turn but generally leaves the crossing:
M27's E0 gives a'(0)=2s-2h+g/2 at k=1,a=0. Therefore the proposed (T) is not a
vector field tangent to a subset of the crossing cover. Its correct reading is
an ambient contact-direction condition, with representative/fibre choices
quantified. On hgs != 0, the four derivatives plus F5=0 are equivalent to the
five M63 consistency conditions, hence to existence of the corresponding
stage-10 extension after those choices. This is a reformulation of the same
common-zero problem, with no autonomous motion on the cover constructed.

For repeated derivatives, terms such as `2(V_x lambda)(V_x R)` must also be
accounted for; frozen row multiplication is not the total derivative of a
reduced obstruction function by itself.

The proposed (F), stated for **full formal solutions** of L13, is implied by
finite (AX)(i). The converse needs a new extension theorem from finite jets to
formal L13 solutions. A genuine finite equivalent is: every finite line jet at
a=0,k=1,g!=0 satisfying **all** nominal-stage <=10 equations has s0=0.
For the real version of AX quantify over real jets; its complex version
quantifies over complex jets and is stronger. The equivalence is within the
chosen field, not between these two assertions.
Keep the polynomial L13 equations and their required x derivatives, plus all
level-5 equations seen at this stage (through x order one); never divide by a,
s, or h at the crossing. This is M25/M27's finite formulation and retains the
original algebraic difficulty.

M27's induction at j>=2 uses both nonzero indicial factors and strict remainder
order inequalities. At j=0,1 both arguments change. Factors 16h+g and 8h+g are
handled by combinations of equations in the j>=2 proof; they are not new
exceptions to (CF). A tangent-cone computation at the symmetric family is local
and does not exclude distant components with s!=0.

## 7. A positive finite-closure lemma away from the crossing (hand proof)

On M25's regular chart ashkg != 0, include 1+a^2 among the inverted factors over
C. Let q be its twelve phase coordinates and X its rational vector field. All
denominators of X and transverse reconstruction are powers of a finite list of
polynomials; choose their product G. Higher transverse constraints, after
substitution of determined derivatives, lie in

    R=Q[q_1,...,q_12,G^(-1)]

(or its harmless complexification). Differentiation by X preserves R: it sends
G^(-1) to -G^(-2)XG. For all reduced higher constraints f_j, form

    I=(X^r f_j : all j, r>=0) in R.

R is Noetherian, so this ideal is generated by finitely many of those elements,
say F1,...,FN. The ideal is X-stable, since differentiation of any finite linear
combination of generators in the defining infinite list remains in I. Hence
XF=A(q)F for a matrix with entries in R. Along a regular integral curve, this
is a homogeneous linear ODE for F. Uniqueness implies F(0)=0 => F identically
zero, and all original f_j vanish. Conversely any solution of all the
constraints lies in this invariant set. This is finite nonlinear constraint
closure on the regular chart.

This argument supplies no explicit generators, no order bound, no nonemptiness,
and no extension across a=0. It cannot be used to settle AX. Along the axis,
M37's count of newly introduced functions is heuristic and the available model
does not supply an analogous finite phase ring. It is not a proof that no
alternative finite axis formulation exists.

## 8. Finite generation does not bound the deciding stage (hand counterexample)

For the regular scalar flow t'=1 with one constraint f(t)=t^N=0, the point t=0
satisfies f,Xf,...,X^(N-1)f=0, but X^N f=N! is nonzero. Thus even one genuine
constraint generator can lead to incompatibility arbitrarily late under
prolongation. The generator count alone gives no stage bound. In the crossing
problem, frozen cokernel generation provides still less information. Formal
integrability would additionally require compatible affine equations and the
appropriate prolongation-surjectivity/rank statements. The claim in PRIOR_ART
that the measured six-generator pattern implies formal integrability after
stage 10 is therefore not justified.

## 9. Exceptional cases and limits

| Stratum | What follows here |
|---|---|
| hgs P v != 0 | rank-four model; x/xx/yy each lose one; valid-lift sum misses at least one |
| hgs != 0, v=0, P!=0 | all x/xx transfer, yy still loses one; sampled new direction at stage 11 only |
| hgs != 0, P=0 | every named derivative transfers; sampled K9 generates through stage 17 |
| hgs != 0, 2h+s=0 | original rank unchanged; t=0 in CF; generic derivative loss can remain |
| s=0, hg Omega0!=0 | M63's coordinate kernel; all sampled lifts transfer; a new generator at stage 11 when starting from K9 |
| s=0, hg!=0, Omega0=0 | five-column image rank drops; the all-stage sliding fibre still has five directions |
| h=0 | same warning: five columns have rank <=3; AX(i) still needs this locus |
| g=0 | outside AX and outside the present normalizations |

In the model continuation to earlier stages, the stage-7 obstruction on s=0
means that "five seeds at stage9 plus one at stage11" is not globally minimal;
Sec. 4b gives the three model generators. Identification with the actual PDE
at those earlier stages remains separate. The symbolic-degree proof now settles
CF for L>=9. None of the rational backgrounds in these tests is asserted to be
a stage-9 solution; the identities concern fibre images on low crossing jets.
