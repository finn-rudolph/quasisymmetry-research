# X226, algebraicity of the transverse path

Work at the formal center of X204, with K=k² and E=D/(p-X).
The real series condition is used for the coefficients in the forced
rotation and for the speed when the components are algebraic. Only K
and the real norm G need positive constant terms.

## Leading coefficients

See [NOTES](NOTES.md) and the proofs in TransverseAlgHead, Rows, Modes,
Project, Tilt. Both a free X over a field and a pole of X over a ring
of integral elements support the same leading coefficient operation.
The key is to allow the specialization to kill some coefficients.
All three rows are read on their original corrected definitions.

When p,T are algebraic and X is free, the speed identity and reality give
Dp=DT=0. The constant coefficient in Q is a quadratic in r=1/K with
nonzero leading coefficient, whose other coefficients are killed by D.
This contradicts DK≠0 by differentiating twice.

When the norm is forced and p is algebraic over the field of K,X,
consider a pole of X over generic K at which p is bounded. Then T is
bounded too. E K and E log X are bounded. The estimate PairPlace.rate of
X201 applies to algebraic elements over this pair. It descends E to the
residue field. The leading tilt calculation gives zero squared speed
over this field, where reality of the two components is unavailable.
But Q, after forcing, determines both the quadratic coefficient d−3
and the linear coefficient of rotation. If the latter is nontrivial,
its derivative gives a real linear constraint on the residue velocities.
Together with zero squared speed this makes both vanish, contradicting
the forced change of the norm. If the linear constraint is trivial the
rotation itself vanishes, also impossible.

## Normalized signed pole

Use X199/signed to obtain the forced norm from a signed end at K=∞.
On that end B=4E(G/K)+8G/K+2 has positive order or is zero, and
E B=−wB where w has nonpositive limit. For a nonzero algebraic f at
ord K=−1, E log f has residue −2 ord f. This uses power rule data for
the finitely generated field of J,K,f only. Taking f=B forces B=0.
Then G=H−K/4 with H real and nonzero. The full signed table
below uses two valuations.

If X,p are independent, pick a tilt pole over K with ord p=−3 by keeping
p/X³ a unit. Exchange in the algebraic matroid verifies that X is free
over the required field. In the dependent case the remaining comparison
of sizes gives m=−ord p>1 whenever p has a pole, as ord X=−1.
Take j²=−1 with T/p near −j. Put R=p Dp+T DT and S=p DT−T Dp.
For the corrected transverse equation,

    R = −K(p−X)/4
    S = (d−3)K²X²/4 + K[(I²−H)p+bT]X
        + (I²−3G−dK)T − b p + F(K)

where d=2−e and b is the profile field named j in Lean, equal to 3 b₁₁.
In the dependent case E log X is bounded and PairPlace.rate gives
Dp=O(p²), so S=O(p) follows from G Dp=R p−S T. At the auxiliary pole
m=3 the comparison of C on scale ρ=pX gives the same conclusion.
Indeed let L=K(I²−H−jb). On this scale S/ρ has residue L. Dp X/ρ²
and DT X/ρ² have residues j L/G and L/G. Therefore DS/ρ² has residue
j L²/G. The second component derivatives times X, divided by ρ³,
give −2L²/G² and 2jL²/G². Thus D²S/ρ³ has residue −2L³/G².
Only this term survives in C/ρ³. This proves L=0.

In either case comparison of Q divided by pX gives I²=H and b=0.
Now S=(d−3)K²X²/4+(-2G+(1/4−d)K)T+F(K). In the remaining
calculation the natural error has order m−1 after normalization.
Set a=4G/K, u=−j(d−3)K X²/(4p). Use the C comparison of X199/joint
with n=1. The derivation only acts on exact identities before taking
the comparison. Up to a unit the result is

    (2d−1)(d+u)(4d+2u−1)+2au(a+1−4d−2u) = O(X/p).

Here O(X/p) means order at least m−1. Its linear coefficient in u is
nonzero by differentiating twice in the curvature field. If u has
positive order, the constant term must vanish identically. This rules
out d=3. Thus u has order m−2, contradicting the accuracy m−1.
If u is a unit then m=2 and p is algebraic over K,X. Descend E again.
The residue satisfies E a=−2(a+1), a E u=4u(a+d+u). Differentiate
the displayed equation once and eliminate a between two quadratics.
The determinant, after removing the derivative factor −4u, is

    (d+u)²(2d−1)² last(d,u),

where last has degree four in u with leading coefficient 128. The
identity in TransverseAlgResultant uses the two-by-two elimination
formula for simultaneous quadratic roots. Since E u cannot vanish,
the quartic is impossible by four differentiations. At d=1/2 the
first equation gives a=1+2u, also impossible. This replaces the
boundary slope classification in the joint-pole case.

## Bounded p/X with both coordinates divergent after forcing

Here Q and C suffice. See the 08:16 entry in NOTES and the proof
from AlgPoint to AlgEqualC. Use D/X throughout. The case d≠3 makes
p/X a unit. The case d=3 requires the more precise Q comparison at pX,
which fixes the two real coefficients without using m=1. In either
case C is read on the scale KpX². Thus m<1 works in the same argument
as m=1. The residue exclusions in AlgBalance use differentiation and
ordinary polynomial arithmetic. After this step no further comparison
of sizes is needed on the forced locus.

## Before forcing the norm

Suppose G is algebraic, p and X transcendental over the curvature
field, and A=4U+2K nonzero, U=EG, V=EU, E=D/(p−X). Take a pole of p
over the curvature field. If X is independent use a pole of p over K,X.
Choose W=p when X=O(p), W=X otherwise. Give W order −1. The angular
equation is

    A Dp + Γ X² − H₁ p X + 4b T X + (4V−8U)p² − 4r S + lower = 0
    Γ = 4V−2U+dK,   H₁ = 8V−6U+4G−4I²+6K

where lower is O(p) and TS=pU(p−X)/2−G Dp. The coefficient AT+4rG
after multiplication by T has the same order as p. This proves closure
of the algebraic field over K,X,p under D, and Dp=O(p²) for W=p.
The estimates of X201 on independent coordinates now show D/W preserves
order in this field. Here use K and W as coordinates in the dependent
case and K,X,p otherwise. For W=X the Riccati equation suffices to
apply this estimate. It gives Dp=O(pX), hence S=O(X). Compare the
angular equation on scales X² and pX to get Γ=0 in the coefficient
field and A w=H₁−4bs below.

Pass to the differential residue field. Write x=X/W, y=p/W, w=Dp/(pW),
l=DW/W², s=T/p for the residues. Then s²=−1. Lift s by a choice of sign
of J. Use the jets

    uᵢ = Dⁱ p/(p Wⁱ),    vᵢ = p Dⁱ(p+sT)/(G Wⁱ).

The initial values are 1 and 1/2. With δ induced by D/W the next terms
are obtained by applying δ+w+i l and δ+δG/G−w+i l respectively.
A dot or area product of the jets at indices i,j divided by Wⁱ⁺ʲ has
residue G(vᵢuⱼ+uᵢvⱼ) or Gs(vᵢuⱼ−uᵢvⱼ). Grouping these products
in Q,C,M,N gives the signed initial forms in AlgLaws with parameters

    G, dK, Ky, (I²+sb)y.

This is a direct check in the original rows. For the first residue
the curvature remains transcendental, G is algebraic over it, and x
is algebraic by X201's Units.algebraic (zero if X independent).
In particular δK=2(y−x)K, δx=x(x−l). If y=1 then l=w. For x=0 put
B=(4δG+2K)/K. Then B≠0 and Q gives δB=−wB. Thus w is algebraic
even here. With y=0 we have l=x=1. Here Γ=0 and the linear comparison
give

    δA = −A/2−(3−d)K,    δ(Aw−3A/2−(3−d)K)=0.

For the second comparison put ord K=−1. Rescale by L=1 for bounded x
with y=1, L=x otherwise. The derivation δ/L preserves order on the
algebraic curve of K and induces the zero derivation at infinity, since

    δf/(Lf) has residue −2 ord f times the residue of (y−x)/L.

This includes the case y=x, where δ vanishes on the curve. Divide the
jets by Lⁱ and use the same recurrence with δ/L, w/L, (δL/L+l)/L.
Scale x,y by 1/L. Normalize the four parameters by the largest of
G,dK,Ky/L after dividing the last two by L. The fourth then vanishes.
AlgMap checks this transport by weight. It covers the escaping case
G/K and y/L simultaneously small.

For finite x with y=1, either G dominates or we can normalize by K.
In the first case the indicial equations would give x=−2, δG/G=2
when x has nonzero limit, contradicting ord G < −1. At x tending to
zero the Q,C,M equations exclude dominance. In the second case a
linear combination of all four rows forces x⁴=0 at the limit. At
x tending to zero, Q and C force 4G/K+1 and w(w+1)(w+2) to vanish
in the residue. But w has positive limit, either 2 ord x for x nonzero
or 2 ord B otherwise, as B then has positive order.

In the remaining chart y/L tends to zero. The limit of w/L is
1−2 ord L when y≠0 and 1−2 ord A when y=0 by the rate identities
above. In both cases this is a rational r>1. For the tie of G and
Ky/L with d=0, δG/(LG) has limit r−3. The three equations through M
exclude it by the factor 2r²+2r−1 or the exceptional value r=3.
The remaining cases use the same rows. See AlgEdges. These order
arguments avoid expansions of the orbit, and use no power rule over
the whole orbit until after both algebraicity steps.


## The fast point

Work with the Laurent series z of [X157/fast](../X157/fast.md). Use
the locally nilpotent operator L on coefficients directly, so that
differentiating a slot a at exponent i by Δ gives i a + L a. No
choice of logarithm or division by a logarithm is needed. The orbit
map need only be defined on the seven-generator field. AlgEmbedding
first checks the product rule by Hahn series antidiagonals (the
support of Δ f is contained in the support of f). Reflect all six
disk rows along the orbit inclusion, then transfer them along the
differential embedding and apply the corrected-rows proof.

At the leading orders use finite products of four slots, with a
variable pole bound m, i.e. slots of zᵐ f. For derivatives the bound
increases by one and the new slots come from −V(Δ−m). With A=x₁,
N₁ gives V₁=0. The Riccati equation makes x₂=−A² and L x₃=0.
C₂ gives U₂=0 by the three factors L+1, L−1, L−2. Q₂ gives
L V₂=(d+4) A²/2. Whenever a shift L+i with i≠0 vanishes on a
slot, so does the slot, by local nilpotence. This works also on a
log derivative and on a shifted slot. Apply it to L Q₃ for
2 L V₃=A L V₂. Now N₂=16 d A²/5 and L N₃=32 A L V₂/3 imply A=0.
The remaining comparisons through order three are V₃=0, D₄=0,
and L U₃=h_* as in X157.

There is a simplification of the last two comparisons. At each of the
two admissible profiles, solve for R using J₇ and then for Z² using
M₅. Keep M₆ as the bound on H. With weights (1,2,−1) on (t,Z,H)
let the top of the second equation be Z²=p t²Z+q t⁴. Suppose the
reduction of M₉ has top a t³Z+b t⁵. Use that row multiplied by t²
and by Z, reducing by the quadratic one more time. The determinant is

    a² q − b (a p + b).

Its nonvanishing alone suffices. This avoids N₈ entirely and needs
only N₄ and N₆ beyond the first three slots of N.


The rational data for this test (in columns a, b, p, q, determinant)
computed by late.py and checked in AlgEliminate are

    d=0     21953159/245760     23776247/491520        −13/576   323/1152    −241919263/47185920
    d=−7/8  484605371/8192000   2066017649/49152000    −197/320  977/1920    145772818786871/94371840000

Use d=2−e, h_*=(4−9d−8H₂₂)/8. The second generator fast_higher.py
computes the rows using independent high slots and logarithmic
derivatives, then checks the formulas against vfast.py, including
all 14 eliminations. No bound on the log degree of an unknown slot
is used in the proof. The solved candidates are killed by L³. At
order four in C the free constant is kept, with L U₄=0.

## Passing from bounded ratios to a surface

In AlgDimension the order used in (P) lives on the full formal field.
If a function y vanishes at all such poles, it is algebraic over
ℝ(J,K,G). Otherwise exchange G and y over ℝ(J,K). Extend the pole of
G fixing ℝ(J,K,y) with order zero on all its nonzero elements. This
contradicts the vanishing of y. If y is bounded at every such pole,
apply this to y/G, then multiply by G in the algebraic closure. In
particular p⁻¹, X/p, DG/(2Gp)
are algebraic. Hence p, X, DK, DG are algebraic and so is T by the
norm equation. The derivation preserves the relative algebraic closure
by the minimal polynomial argument in TransverseInvCurve. It follows
that the entire seven-generator field lies there. This replaces the
dimension count via the principal section in X157/algebraic. The
principal directions themselves remain a separate problem. This
form of the argument only needs dominance of p, before either the
conic or the isotropic boundary restriction.

The invariant section target Fast.Center is parametrized by a curve.
Use its uniformizer at F after linearizing the nonzero speed of Δ.
If n is the leading exponent of T/p on this curve and r=1 or 3 its
eigenvalue, then Δ acts on exponent i by ri/n. In the completion
take θ to be coefficient n upon restriction to the curve. It suffices
to extend this additive map by linearity, without imposing any rule
on its extension off the ring. Every normalized graded piece of U
has generalized eigenvalue i. Its image under θ vanishes if i≠r,
by induction on the exponent of nilpotence of L. Only a finite sum
is needed since positive grading makes the higher pieces vanish in
this finite quotient. Since U=(z/c)(T/p) with z/c one at the point,
θ(U) is nonzero. Thus zt and z³R cannot both be multiples of z in
the graded ring. AlgProjection gives this last implication.


AlgAxis takes the two specializations without a choice of residue
fields. Use the graph of evaluation on all elements agreeing with
an element of the unit field modulo the maximal ideal. Uniqueness
of such a residue makes this the graph of an algebra homomorphism
on its domain. At the norm pole take ℝ(J,K) as the unit field.
Use direction (P), Y=K/G, ℓ=1/K and the additional regular function
K(X/p)³(1/p)Y, i.e. the W of S before multiplication by Π. Even
when Π=0 this coordinate vanishes at the generic point. For later
use one can forget that additional coordinate if Π=0. Now compose
with the evaluation at a pole of K over ℝ(J). This puts the point
with ℓ=0 in the closure by ordinary polynomial relations. No
power rule, nor any prior extension of the vector field to that
point, is used for these two specializations.


## Remaining projective tests

AlgProjective uses the normalization u=1 whenever p has maximal
size. The list of X153 P has the conic and the two isotropic
families there after applying N at the exceptional stationary
points. In the smaller-p case choose W among X,T,α,β. The
isolated point, tilt and vertical directions, or the conic at u=0
are the remaining possibilities. A point with only Dβ in the
leading form is ruled out by the quartic. This classification is
proved as Path.projective given Path.polar_rows and
Fast.Projective.curves. The first supplies two identities on the
disk for the weighted chart, described below. The second is the
homogeneous degree bound of X153 and uses no information about
the disk. The motion
there is a formal series in one time variable over an arbitrary
characteristic-zero field containing the reals. The given initial
point is the constant term. All comparisons on the resulting list
use strict order inequalities on the polynomials themselves.

AlgMotion defines the class of weighted-homogeneous expressions along
this formal motion. Differentiation increases the weight by one, and
at an equilibrium the initial derivative multiplies the initial value
by the product of the rate and the weight. Thus D₀ⁱ on u,t gives
i! times the i-th power of the rate times u,t respectively.
AlgFamilies translates this into the input to AlgStill, where the
N row specializes at weight seven. Its value for (x,a)=(0,2/3) and
(1,1) is respectively −4096(1+t²)/243 and −36t⁴−420t²−384, as
expected. AlgStationaryList excludes both points and classifies
the remaining equilibria with explicit univariate Bézout identities
from AlgQuartic and AlgSmallP. This calculation only needs the
leading jets through i=5. In particular the N row is required
only when p is maximal and b=0.

The other open local targets are Path.no_other (rule out the smaller-p
cases) and Path.iso_limit (rule out nonzero x on the isotropic
family). They involve the exceptional lifts of H and L as in
X157/algebraic. The remaining implications are elementary. On the
conic, 1+t²=0 implies (b+2t)²=0 and s=−2b. On the isotropic family,
x=0 implies 4a=0, b=j(a+2) and s=j(D₀a−4)=−4j. In both cases
the vanishing relations hold together for one sign of j.
Path.conic_limit below proves the conic restriction.


## Nonstationary angular directions

It is enough for the exchange proof of the surface bound that
1/p, X/p and α/p are bounded on every norm end. This holds also on
the angular conic before ruling out any of its points. Apply the bound
first to see that the whole orbit is algebraic over ℝ(J,K,G). On
the conic E K and E log G are bounded, so E preserves the order
filtration on that relative algebraic closure by X201. Work with
the subfield z.orbit and descend E there. The exact identities for
E t and E b give t'=b(1+t²) and b'=b(bt−2) on the conic. Thus if
1+t² is a unit, either t is transcendental over ℝ in the residue
field or t=±1 and b=0.

For transcendental t, use the following replacement for the
implicit function step of X153. Set c=1/p, z=c/K, B=b+Ic and
q=((B+2t)²−2(1+t²))/(2(B+2t)). Use W any largest of x,a,q,s+2b−2q,z.
Write X,A,B₁,S,Z for their ratios to W in the residue, and Yᵢ for
the derivatives of the five coordinates divided by W. Then
Yᵢ=Xᵢ'+kXᵢ with common k=EW/W in the residue. Here the rate
D/p=(1−x)E gives the same residues since x vanishes. The choice
of W makes at least one ratio equal to 1.

A Slice of degree n for f retains a reference u, its residue and
the residue of (f/pⁿ−u)/W. This description is closed under
weighted polynomial operations. Use the actual t,b as reference
variables. Their D/p rates are exactly b(1+t²) and
b(tb−2) + (s+2b−ab). Thus the latter rate differs from the
reference field by W times a regular quantity. For the next jet
differentiate the reference at these rates, add n(a−tb)u, and
differentiate the first difference with the common correction k.
See AlgDifferentiate and AlgVelocity. This avoids a lift of the
residue field and avoids building a separate polar vector field
in a localization.

AlgLifted applies Slice to the V polynomials. The references
for Q,C vanish. That for M is
4r(1+t²)(bt+4)((b+2t)²−2(1+t²)). Its quotient by W cancels the
I/p column in the first variation of M, leaving the B₁ column.
The result is the system Variation in AlgVariation. Just the
first linear constraint is needed. After substituting
w=3b/(t−1)+4, Δ=w²+4w−14, take 6Δ² times the residue derivation.
The differentiated constraints are the rows of AlgJacobian.
Their normalization in row i, starting at zero, is Δ^(2i+3)/2^(i+3)
relative to the X153 angular calculation. The constant term at
w=0 (t=1/7, b=8/7) is invertible by an integer matrix certificate.
As w is transcendental this contradicts the nonzero first variation.
All arithmetic in this argument is in Lean, including the link between
the X153 columns and the corrected V definitions. Generator commands
and hashes are in [checks.txt](checks.txt).


## Stationary angles without the section at K = 0

The same first difference argument also applies at b=0, t²=1.
Three derivatives of its first linear constraint give precisely
X₀=−4A, Z=0, Y₁=0, with A≠0. In particular X (the unnormalized
tilt here) has a pole, since 1/p is smaller than W, whereas x=X/p
has order w=ord W>0. Put L=EG/G. Then L has order w, EL has order
strictly greater than w, and x+2L has order strictly greater than w.
This is proved in AlgFixedAngle and AlgSlow.

Here is how to account for the lower Riccati term 2rt, r=1/K.
Modulo order w the equations are

    E r = −2r,     E t = b(1+t²),     E b = b(bt−2).

The b coordinate vanishes. On r bⁿ P(t) the Euler operator is
−2(n+1) times the identity plus a term r bⁿ⁺¹ Q(t) modulo order w.
Thus a finite recursion gives a bounded primitive h of 2rt to
order w. This works with no lower bound on the order of b except
positivity. Taking U=X−h, the Riccati equation gives EU+2LU
of order strictly greater than w+ord X, which is less than w.
So Z=UG² is a pole, with EZ/Z of order strictly greater than w.

Exchange G with Z on the algebraic surface over K. At this pole
use the Puiseux coefficients of MomentFieldDependenceSeries, with
K as coefficient variable and Z as the pole variable, rescaling
all orders so that Z has order −1. Take the coefficient at
q=ord(EG)=ord G+w in original units. If g and u denote this
coefficient for G and EG, then u≠0 and u=2K ∂g/∂K by the chain
rule. Indeed the term containing EZ is of strictly higher order.
The same argument on EG gives ∂u/∂K=0 since E²G has order above q.
This is the excluded algebraic logarithm. AlgNoLog isolates the
argument for possible reuse. AlgCancelRate completes the proof.
This bypasses the local branch and implicit function steps at
K=0 in X153. It is specific to the angular points where 1+t²
is nonzero. None of these calculations presupposes the final
one-variable algebraicity.


## The compact chart and the polar row calculation

Write a=DG/(2G), b=(p DT−T Dp)/G and s=Db, all unscaled in this
section. Give X,p,T,a,b weight one and s weight two. The coefficient
ring contains K,r=1/K,1/G and all real parameters. Term n is the
space of polynomials of weight at most n. Lower n consists of a
Term n plus 1/G times a Term (n+1). It is negligible at weight
n+1. At the chosen generic pole of G this remains true when p² and
T² cancel to high order. Set

    A=(Xp+Xa+4pa−4a²)/2,    B=rate(X,p,T,a,b,s)/2,
    L=Da−A,    E=Ds−B,    H=D²a−D₀A.

Here D₀ is the principal field, applied to the unscaled variables.
The Q row after dividing by 4G gives 2L in Lower 1.
The remaining conditions are 2E in Lower 2 and the doubled
quartic in Lower 3. All three are conditions on the original
differential field, independent of any valuation.

For the two remaining conditions see [polar_rows.py](polar_rows.py)
and its [output](polar_rows.txt). This is a separate exact calculation
in the X204 corrected convention. The transfer to Lean is still
required. Give Dⁱp and DⁱT weight i+1. For C use d=3 and for M
use d=4. Divide each row by G. Everything of ordinary weight at most d
is automatically negligible at weight d, since the terms in this
range need only derivatives up to the second. Use the exact rates

    Dp=ap−bT,   DT=bp+aT,
    D²p=cp−fT,  D²T=fp+cT,   c=Da+a²−b²,  f=s+2ab.

Da is a Term 2 from Q. For the parts at d+1 and d+2, use also
the rates at third order. The two multipliers then are

    D²a+3a Da−3bs+a³−3ab²,    Ds+3as+3b Da+3a²b−b³.

After substitution both parts are divisible by G as an ordinary
polynomial identity. At d+1 the quotients have weight at most d−1
and are independent of D²a and Ds. At d+2 they are

    C₅/G = −E+(4T−2b)L,
    M₆/G = r (quartic/2+4aH+4bE+4L²+L P),
    P = −15X²+10Xa+4Xp/3+4a²−40ap+4b²+32bT+20p²+124T².

This proves the assertion on E first. Then D respects the weight
filtration on the entire coefficient algebra. In particular DL and
H=DL+DA−D₀A are in Lower 2. Thus all the remainders in the M formula
are in Lower 3. Multiplication by K finishes. There is no need to
differentiate any leading equality at a place.

With these three inputs the weighted chart can be formed.
Choose a largest weight-one component W, preferring p in a tie.
If s were larger than W², compare at half its order instead.
All other components would be strictly smaller, leaving just 8s²
in the quartic. In the resulting chart the formal series for a
Term n element f has coefficient

    [tⁱ] = residue(Dⁱf/W^(n+i)) / i!

and zero series for a Lower (n−1) element. This is compatible with
addition in equal weights, multiplication with weights added, and
differentiation with weight increased by one. The last property uses
the ordinary derivative of the series. W is held fixed throughout.
Thus the principal field and its quartic hold as series, and the
jet hypotheses of AlgFamilies hold at every order.
