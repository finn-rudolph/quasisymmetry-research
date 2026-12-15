# Equal-order shortcut for X153 G after the norm is forced

This concerns a place of the germ field over generic k, trivial on the
algebraic base K, with X and p poles of the same order. Assume p is
algebraic over K(X). Here K is the relative algebraic closure of ℂ(k).
This is a direct way to use C₃₂ without a second passage to k=∞.
No global choice of a parameter on the generic fibre is needed.

## Bound the rotation

Take c=1/p, t=T/p, u=X/p. The residue of t is −j, with j²=−1.
Let A be generated over K by c, t, (t−j)⁻¹, u, u⁻¹. This is a
bounded ring. Write J=p DT−T Dp and put β=J/G. First use Δ=D/p².
By (2), F=J/p² belongs to A. The expressions for Dp and DT from
the polar equations show that A is stable and so is (c).

In A/(c), with the same symbols for images, t=−j since
t+j=Gc²/(t−j). The induced derivation kills K. We obtain

    F=a u² + b u,    a=(d−3) k⁴/(4n),    b=(I²−H−3 j b₁₁) k²/n,
    w=Dp/p³=(j/G)F,   Δu=−uw.

Here d is the profile combination of the source. With derivative
weight two the highest part of 24C₃₂/p⁶ is just −24 D²J/p⁶.
This can be checked on BandC.regrouped with weights 1+2r on the
component jets and 2r on the determinants, retaining weight eight
because of the p² multiplier. The three terms are −24 times

    p²(p D³T−T D³p) + p Dp(p D²T−T D²p) − p D²p J = p² D²J.

Consequently (Δ+4w)(Δ+2w)F=0. We have (Δ+2w)F=buw. If b≠0 put
z=(j/G)bu, a unit, so Δw=w(z−2w), Δz=−wz. The equation becomes
w(w+z)=0. Differentiating it gives −2wz²=0 after reduction, hence
w=F=0. This uses no reducedness of the quotient. If b=0 and a≠0,
Δu is a unit, impossible by EndPoint.Horizontal.obstruction. Indeed u
is algebraic over K(c), and specialization at c=0 gives a nonzero
polynomial over K vanishing on u, which cannot be differentiated
repeatedly with Δu a unit. When a=b=0 we already have F=0.

It follows in all cases that J/p lies in A, since F belongs to cA.
This explains the benefit of taking the quotient by the principal
ideal instead of working only with the residue at the chosen place.

## Evaluate the same row with derivative weight one

Now δ=D/p preserves A and (c). Use y=k²/(4G), W=Dp/p², B=−jJ/(pG).
In the same quotient

    δu=u(u−W),   δy=2y(y+1)(1−u),    W=(u−1)y−B,
    I²−3 j b₁₁=G(1+y−(d−3)yu).

The last relation follows from a u+b=0. When d=3, reality gives
I²=H and b₁₁=0. Equation (2) gives B=2+11y, W=(u−12)y−2.
Otherwise u=L(1+1/y) for the nonzero constant
L=(H−I²+3 j b₁₁)/((d−3)H). Thus W=2−u by differentiation.

Put Q=δW+2W², S=δB+(W+2(u−1)y)B and N=δS+(2W+2(u−1)y)S.
After dividing by 12jG, the leading angular equation is

    y(−6du²+44u−16−20W+2uW+2Q)+5u²+4u+17uW+16W−8W²−8Q
    +(−5u²+10u−20W+16)B+(−5u−12)S−2N
    +(5u²−4u+3uW)(1+y−(d−3)yu) = 0.

For d≠3 this reduces, up to a nonzero scalar, to

    y(du³+4du²+4u³−11u²−24u+16) + 7u³+4u−32=0.

After substituting u and multiplying by y³ we have a polynomial
in y with constant term 7L³≠0. But y is transcendental over ℂ,
since G=H−k²/4 with H≠0 and k transcendental. Nonzero polynomials
in y over ℂ remain units in the quotient.

For d=3, cancelling 2y leaves

    R=(10y²+23y+4)u²+(100y²−416y)u−2640y²=0.

Differentiate to get δR=0. The resultant in u of R and δR is
nonzero, as is already seen by setting y=1. There R=37u²−316u−2640
and δR follows from δu=u(14), δy=4(1−u). Thus again a nonzero
polynomial in y vanishes. The resultant argument works in an
arbitrary commutative ℂ-algebra by the Bézout identity.
