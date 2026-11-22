Last updated 2026-11-22 17:20 by X41 (Codex), structural assistant

# The conditional cover on g=-6h

Evidence: exact polynomial identities with a written proof, unrefereed. This is a classification of the explicit conditional F/G cover on this parameter line, not a necessity theorem for every normalized resonance. The original parameter guard D restricts on g=-6h to a nonzero rational multiple of h^6, so the retained hypothesis is exactly h!=0.

All computations use `guard_minus6.py`; the complete specialized coefficients, resultants, factorization checks and Bezout certificates are in `runs/guard_minus6.json`, with the short execution record in `runs/guard_minus6.txt`. The run is light polynomial arithmetic, under 0.1 seconds and 36 MB, with no Groebner solver.

## 1. The true eliminant has degree eight

Put X=a2,Y=a3 and specialize the stored F,G at g=-6h. Exactly,

    F=b(X)Y+c(X),
    G=e(X)Y^2+f(X)Y+l(X),

where all coefficients are in Q[h]. In particular,

    b=384*(350544h^6+52116h^4+6392h^3X
           -3023h^2-870hX-64X^2),
    e=1769472h*(X-x_e),
    x_e=(297h^3-35h)/4.

The complete c,f,l are stored in the JSON. Their X degrees are at most 3,2,4, and the leading X^4 coefficient of l is 22118400h^2. No leading coefficient of c or f is inverted.

The linear/quadratic resultant is

    R8=e*c^2-f*b*c+l*b^2.

Two identities were checked exactly:

    R8=b^2*G-(e*b*Y+f*b-e*c)*F,
    [old quadratic/quadratic resultant]_(g=-6h)=e*R8.

Thus the old degree-nine resultant has an extraneous linear factor e on this line, caused by retaining degree two in Y for F after its Y^2 coefficient vanished. R8 has degree exactly eight in X for every h!=0, with

    leading_X(R8)=13359066277478400*h^2.

The polynomial R8 itself can still have a spurious root when b and e vanish simultaneously. That case is classified below; it must not be silently counted as an affine solution.

## 2. The infinity exception and a finite locally free rank-eight chart

Define

    Delta=314876h^4+9833h^2-207.

Exact evaluation and resultant identities give

    b(x_e)=576h^2*Delta,
    Res_X(b,e)=1803473947459584*h^4*Delta.

**Theorem.** Over T=Q[h,1/(h*Delta)], the algebra

    B=T[X,Y]/(F,G)

is finite locally free of rank eight. Every characteristic-zero geometric fibre on h*Delta!=0 has length eight, without a reducedness assumption.

**Proof of finiteness.** The ideal identity for R8 makes X integral of degree at most eight over T, because its leading coefficient is a unit. Since Res_X(b,e) is a unit, there are u,v in T[X] with u*b+v*e=1. This can also be seen by dividing b by the linear polynomial e: its remainder is b(x_e), a unit. The equation

    u*Y*F+v*G = Y^2+(u*c+v*f)Y+v*l

is monic of degree two in Y. Thus Y is integral over T[X], and B is finite over T.

**Proof of fibre length.** Homogenize F and G to degrees three and four in [X:Y:Z]. As in the generic calculation, their only common point at infinity is [0:1:0], because the highest background-degree part of G is 22118400h^2*X^4. In the chart Y=1, let x=X/Y,z=Z/Y. The initial quadratic forms at infinity are

    F_initial=b2*x^2+b1*x*z+b0*z^2,
    G_initial=e1*x*z+e0*z^2,

where b=b2*X^2+b1*X+b0 and e=e1*X+e0. The coefficient b2=-24576 is nonzero and e1=1769472h is nonzero. The two initial forms have no common projective zero precisely when Res_X(b,e)!=0: the factor z of G_initial is excluded by b2!=0, and its other line gives b(x_e)!=0. Hence their local intersection multiplicity is 2*2=4. This is the usual initial-form intersection formula for coprime homogeneous initial forms, or equivalently the length of the associated homogeneous complete intersection.

The finite local intersection excludes a common curve component at infinity; any projective common curve would meet the infinity line there. Thus there is no common component. Bezout gives projective intersection length 12 and affine length 12-4=8.

Finally, the generic fibre also has dimension eight. At each maximal localization of the domain T, a lifted basis of the eight-dimensional fibre gives a surjection T_m^8 -> B_m by Nakayama. Its kernel has rank zero and is a submodule of a free module over a domain, hence is zero. Therefore B is finite locally free of rank eight. QED.

## 3. Every Delta=0 fibre has length seven

Delta is squarefree and has four distinct nonzero roots over Qbar. At such a root, b and e vanish together at x_e. Put

    C8=38064000252h^8+857191440h^6-142015345h^4
       +966666h^2+9055,
    T8=3888627431152h^8-75457728016h^6-15750211733h^4
       +66240447h^2+2286320.

Exact identities are

    c(x_e)=-24h^3*C8,
    e1*c(x_e)-f(x_e)*b'(x_e)=-1769472h^4*T8.

The stored Bezout certificates verify gcd(Delta,C8)=gcd(Delta,T8)=1. They also verify that Delta is coprime to Res_X(b,c). Thus, at every root of Delta:

- c(x_e)!=0, so X=x_e gives no affine solution to F=0;
- R8'(x_e)=c(x_e)*(e1*c(x_e)-f(x_e)*b'(x_e))!=0, so this spurious root of R8 is simple;
- b and c are coprime as polynomials in X.

Consequently the true eliminant on this parameter stratum is the degree-seven quotient

    R7 = R8/(13359066277478400*h^2*(X-x_e)).

This expression is interpreted modulo Delta. `R7_monic_mod_Delta` in the JSON is an explicit monic polynomial of degree seven with only fifteen terms, with h degree at most three. The exact identity

    R8=13359066277478400*h^2*(X-x_e)*R7 modulo Delta

was checked by synthetic division and polynomial remainder arithmetic.

**Proof that this is the whole affine fibre.** Since b,c are coprime, a Bezout identity alpha*b+beta*c=1 and F=bY+c imply that b is invertible in the fibre algebra. Hence the fibre is its graph Y=-c/b and has presentation k[X,1/b]/(R8), where k is the chosen algebraically closed characteristic-zero residue field. If b vanishes at a root of R8, the equation R8=e*c^2 modulo b and coprimality of b,c force e=0. The unique such root is x_e. It occurs once in R8, as just proved. Localizing at b therefore removes exactly that single linear factor and gives k[X]/(R7), of length seven. This includes all multiplicities of its other roots. QED.

The same graph argument works over Q[h]/(Delta): every denominator asserted nonzero has a stored Bezout inverse against Delta, and h is automatically a unit since Delta(0)!=0. Thus the exceptional family is finite free of rank seven over this finite etale parameter algebra. No root of Delta is left untreated.

## 4. All graph-coordinate guards

The only loss of fibre length on h!=0 is Delta=0, as the two preceding sections cover every h. A separate polynomial marks failure of the graph coordinate Y=-c/b on the length-eight stratum:

    Q16=6230157771823186894848h^16+170157950741406290496h^14
        -2336201655754660576h^12-4463396482292606h^10
        +864437942957504h^8-9723992009542h^6
        -239333439728h^4-308876257h^2-851706.

The exact resultant is

    Res_X(b,c)=3206175906594816*h^6*Q16.

For h*Delta*Q16!=0, b is invertible modulo R8 and the rank-eight algebra is exactly T[X]/(R8), with Y=-c/b. Indeed, modulo b the eliminant is e*c^2, so the resultant Res_X(b,R8) is a nonzero rational multiple of

    h^16*Delta*Q16^2.

The usual fixed-degree leading-coefficient correction here is just b2=-24576, a rational unit. No additional parameter factor appears. At Q16=0 and Delta!=0 the algebra remains finite locally free of rank eight by Section 2; only this particular graph coordinate fails. The gcd(Delta,Q16)=1 certificate shows the two exceptional sets do not overlap. On Delta=0, the graph of the corrected degree-seven eliminant is valid by Section 3.

Thus the complete list of parameter guards used in this presentation is: h=0, excluded by originalD; Delta=0, treated by the rank-seven presentation; and Q16=0, a graph-only exception inside the rank-eight finite-flat chart. Vanishing leading coefficients of intermediate c or f introduce no guards because they were never inverted.

## 5. Descent of the four-core ideal across 6h+g=0

This line calculation also removes the remaining 6h+g localization from the conditional four-core ideal equality in `conditional_hensel.md`. Define

    R0=Q[h,g,1/D],
    A0=R0[X,Y]/(F,G),
    L=6h+g.

**Lemma.** Multiplication by L is injective on A0.

**Proof.** The ambient R0[X,Y] is a regular domain of dimension four. F and G are coprime over Q(h,g)[X,Y] by the already established generic Bezout calculation. No parameter-only factor divides F, since its X^2*Y coefficient is the nonzero rational constant -24576. Consequently they are coprime in the ambient localized polynomial UFD. Thus F,G form a regular sequence: F is a nonzerodivisor and G avoids every prime factor of F. The quotient A0 is a complete intersection, has no embedded associated primes, and all its irreducible components have dimension two.

On L=0, originalD is equivalent to h!=0. Sections 2 and 3 show that every characteristic-zero geometric fibre over h has finite length eight or seven. The finite-type scheme Spec(A0/(L)) therefore has dimension at most one. No dimension-two associated component of A0 can be contained in L=0. An element of a Noetherian ring is a zero divisor exactly when it belongs to an associated prime, so L is a nonzerodivisor on A0. QED.

The earlier graph/finite-flat argument proves that every conditional residual other than F,G,H1,H2 has zero class in A0[1/L]. Injectivity of A0 -> A0[1/L], supplied by this lemma, implies that these classes already vanish in A0. Therefore, on the ORIGINAL parameter chart alone,

    I_all=(F,G,H_D[0,0,7],H_D[6,0,1]) in R0[X,Y].

No E41 guard or 6h+g guard is needed for this conditional ideal equality. This conclusion is about the imposed low-formula family and does not prove necessity of those formulas for the entire normalized incidence. Nor does it classify which points of the rank-eight or rank-seven line fibres satisfy the two remaining stage-11 equations.
