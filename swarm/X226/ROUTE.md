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
Then G=H−K/4 with H real and nonzero. The remaining input from X153 G
is the signed table with X/p vanishing. The table uses two valuations.

If X,p are independent, pick a tilt pole over K with ord p=−3 by keeping
p/X³ a unit. Exchange in the algebraic matroid verifies that X is free
over the required field. In the dependent case the remaining comparison
of sizes should give m=−ord p>1 whenever p has a pole, as ord X=−1.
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

## Fast point

The two geometric inputs are reaching the fast point over generic
curvature and the construction of a graded branch, with an angular
coordinate surviving on z=0. See X157/algebraic and X153 Lemma F.
On a graded frame, X157/fast gives three finite comparisons, through
N₃, then L₆, then N₈ and M₉. Their elimination leaves two linear
forms in t³Z and t⁵ with invertible coefficient matrix, each of weight
at most four. If t is transcendental, choose any pole with ord t=−1.
The monic quadratic gives ord Z≥−2, and M₆ gives ord H≥1. The
determinant forces ord t⁵≥−4, impossible. Thus t is scalar. The
formula for R is affine in Z over the scalars. Apply the angular
nondivisibility test of QS.ParticularAlg.Fast.Angular.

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

