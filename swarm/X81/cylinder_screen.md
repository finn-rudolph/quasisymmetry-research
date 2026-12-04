# A symbolic angular screen from the geometric cylindrical axis

Evidence level: written argument and exact characteristic-zero polynomial computation, internally checked. The cylindrical axis here is R=0, away from the circular magnetic axis at R=1. Complex continuation enables this test even if the physical plasma occupies a much smaller annulus.

## A boundary test for even normalized fluxes

Suppose the meridional coefficients of a class-T member continue on a connected complex surface to a generic smooth point of R=0 with

    s_z=h(z)+O(R²),             s_R=R(Q(z)+O(R²)),

where s is analytic and even in R there, h is nonconstant and h≠0 generically. Assume the continuation is through the ordinary meridional domain apart from proper divisors. It suffices that the coefficients are algebraic on a connected cover, as in the application below. The meridional flat solution bundle from X79/modes/continuation.md, Section 1, is defined over this meromorphic field: the finite linear algebra and differentiations can be performed over the field. Thus its dimension and all formal necessary identities can be tested at the generic point of this divisor. Equivalently an analytic germ can be transported to the universal cover of a generic punctured normal disk, avoiding the proper polar and basis divisors. A strict or first generalized eigenmode is enough by sectors.md.

Write a,b,c for the physical radial, toroidal and vertical mode components, and L for their angular derivative. It is lambda, or acts on a vector of coefficients with the first Killing-source term retained. Write D=R∂R, t=s_z, q=s_R. The exact equations multiplied by appropriate powers of R are

    2t Da+(D-1)b+La-q(R a_z+Dc)=0,
    t[(D-1)b+La]+2(a+Lb)-q(R b_z+Lc)=0,
    t(R a_z+Dc)+R b_z+Lc-2qR c_z=0,
    (D+1)a+Lb+R c_z=0.

There is no irregular exponential for the flat part here: in the first three contractions R∂R on (a,b,c) has invertible coefficient at R=0, since the radial component h of the direction is nonzero (normal principal map has determinant proportional to h³). All tangential derivatives carry a factor R, with holomorphic coefficients. For an exponential factor exp(F) of pole order k>0, D lowers the relative order by exactly k, while R∂z lowers it by at most k-1. This contradicts the normal equation for the lowest vector coefficient. The formal module and simultaneous-column justification is the one in straight_continuation.md. In particular its regular exponents are constant in z modulo the ramification lattice. It suffices to bound the simultaneous formal solutions; the flat part has a full formal horizontal basis after coefficient-field extension, and if the resulting bound leaves only Killing fields it applies to analytic germs.

Let n denote a lowest power, and use D=n+∂log(R) on its log-polynomial coefficient. The leading horizontal strain has zero trace and annihilates (h,1). Since 1+h²≠0 generically, a trace-free horizontal symmetric matrix with this kernel is zero. Thus Da=0, a+Lb=0, (D-1)b+La=0. Its possible horizontal terms are (i) n=0, a independent of log R, b=La, (1+L²)a=0, and (ii) n=1, a=0, b in ker L independent of log R. The vertical equation is (hD+L)c=0. For lambda≠0 its possible nonzero exponent -lambda/h varies with z, which is impossible. For lambda=0 its exponent is zero. The indicial recursions separate fractional classes (the coefficients have integral powers), so no other leading classes occur.

For lambda outside 0,±i there is no solution. At lambda=±i the only leading coefficient is the ordinary horizontal vector (a,b)=(A(z),lambda A(z)) at n=0. A Jordan source would have a nonzero horizontal leading Killing value of the form T+Sz, whereas this indicial vector lies in ker(L-lambda), so such sources are absent. For a strict mode, at n=1 the vertical equation gives c_1=-A' as h+lambda≠0; the horizontal coefficients vanish. At n=2 the source terms q(R a_z+Dc), q(R b_z+Lc) have cancelled by c_1=-A'. The corrections to t multiplying leading horizontal strains vanish too. The first two rows on (a_2,b_2) have nonzero determinant 4(h+lambda)²; the same conclusion holds on polynomials in log R since the constant part is invertible. Divergence then gives A''=0. Horizontal translations and rotations realize all affine A; subtract them, and no admissible positive leading exponent remains.

## Strict invariant sector

At lambda=0 the leading vertical coefficient is C(z), with horizontal order zero absent. Put a=R A, b=R B at order one, allowing log-polynomial A,B. With l=log R the three relevant equations are 2h(A+A_l)+B_l=0, h B_l+2A=0 and 2A+A_l+C'=0. The first two force A=0 since 1-h²≠0. Then C'=0 and B is log-free. Subtract the constant vertical Killing field. The only possible remaining initial function is b/R=B_0(z). All later coefficients are uniquely determined whenever consistent: above n=1 the indicial horizontal trace/strain map is injective, as is the vertical one. An inhomogeneous recurrence with log-free lower coefficients consequently introduces no new logs (use the highest log coefficient). By the parity of the equations, a,b are odd in R, c is even. This follows likewise from uniqueness after (a,b,c)(R) is replaced by (-a,-b,c)(-R).

Write w=R², a=R A(w,z), b=R B(w,z), c=C(w,z), h(w,z)=s_z and Q(w,z)=s_R/R. Denote ordinary w coefficients by subscripts. The equations become

    2(1+w∂w)A+C_z=0,
    2h(A+2w A_w)+2w B_w-wQ(A_z+2C_w)=0,
    2h w B_w+2A-wQ B_z=0,
    h(A_z+2C_w)+B_z-2Q C_z=0.

Here C_0=A_0=0 after translation. The first coefficients are B_0'=-2h C_1, A_1=-C_1'/4, B_1=Q C_1-3h A_1 and C_1'=L C_1 for L=8hQ/(1-3h²), with h,Q evaluated at w=0. If C_1=0, only the axial rotation remains. Otherwise divide all subsequent coefficients by C_1 and denote differentiation of such a coefficient *before* division by D_z=∂z+L. In the next formulas A_1,B_1,C_2,A_2 stand for these ratios. Then

    A_1=-L/4,                  B_1=Q-3h A_1,
    4h C_2=-h D_z A_1-2h_1-D_z B_1+2Q L,       A_2=-D_z C_2/6.

Eliminating B_2 between the horizontal rows at w² gives the necessary identity

    2(1-5h²)A_2+hQ(D_z A_1+4C_2)+4h Q_1
       -6h h_1 A_1+2h_1 B_1-Q D_z B_1=0.                    (*)

This is a one-variable identity along an open axial arc. It is already enough in the following application.

## X26's shaped polynomial equilibria

Use the notation of X26/examples.md. Its physical current satisfies I²=A-4d psi. For d≠0 put Delta=A-4d(1+2e). On the chart d Delta≠0 choose a complex square root of Delta and length unit ell=sqrt(Delta)/(2d). Up to an additive constant the normalized flux in these length units is -I/sqrt(Delta). With t=z/ell, w=(R/ell)² its square is

    1-t²-p(t)w-D4(t)w²-Ew³,
    p=a+b t²+8E t⁴,          D4=j-12E t².

Direct expansion of psi gives a=(-2-3e)/d, b=c ell²/d, j=ell²/d, E=e ell⁴/d. In particular j≠0. On the chosen sheet h=t/sqrt(1-t²), Q=p/sqrt(1-t²), h_1=Q'/2 and Q_1=[2D4+p²/(2(1-t²))]/sqrt(1-t²). The sheet exists by the original algebraic formula for I; changing sign can be handled by reflection of phi or by choosing the sign of the square root and the local branch consistently. This h is nonconstant. Substituting these functions in (*) and clearing the known t-denominator yields nine coefficient conditions in (a,b,j,E). Over Q their standard basis, computed by cylinder_obstruction.py, is

    7b²+120E,     bE,     E²,     4a+b+2E,     E+2j.

Thus E=b=a=j=0 would be necessary, contradicting j≠0. The strict invariant sector has only the two axial Killing fields, uniformly for every parameter on this chart.

Finally suppose an invariant Jordan source is alpha ∂phi+beta ∂z. Under one loop of R around zero its physical increment is a strict invariant solution (the source is single-valued). The preceding bound makes that increment an axial Killing field. At exponent zero the vertical term is C(z)-beta log(R)/h; hence beta/h must be constant, which forces beta=0. At exponent one the same calculation as for the strict mode has h B_l+2(A+alpha)=0 and divergence 2A+A_l+alpha+C'=0. The radial row is unchanged, giving A=-alpha/(1-h²) and B_l=2alpha h/(1-h²). Its monodromy changes b/R by 2 pi i B_l, which must be constant for an axial Killing field. The function h/(1-h²) varies, hence alpha=0. This argument can also be applied as formal log translation on a simultaneous basis with integral exponents; it does not require convergence of the formal series. This exhausts local angular sectors, including nonperiodic germs.

Reproduce (*)'s coefficient calculation by

    SW_MEM_GB=2 swarm/sw run X81 swarm/X81/cylinder_obstruction.py

The output cylinder_obstruction.txt records the characteristic-zero basis. The two exceptional parameter charts d=0 and Delta=0 do not meet the nonconstant-h hypothesis. The baseline positive Solov'ev family d=e=0 is covered by X79. This particular boundary proof does not transfer to an arbitrary local class-T member without the required continuation to the geometric axis.
