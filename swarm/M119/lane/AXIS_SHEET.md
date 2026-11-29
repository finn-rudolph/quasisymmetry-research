# The subfamily in which the axis condition persists along the symmetry line

Suppose in addition that the Taylor series of \(H(x,0,0)\) vanishes through the available degree \(L-3\). For an exact field this extra condition is equivalent to \(u=B/F\) all along the symmetry line near the origin. Indeed, \(G=0\) and \(\nabla F\) points along the line there, while \(B\) is transverse. Thus \(H=0\) is equivalent to \(B\) lying in the common kernel of \(dF,dG\). This is an extra hypothesis beyond (N4), which imposes the alignment at the origin.

Write \(h,g,s\) for the three parameters. This subfamily has \(s=h-g/4\). In fact, differentiating \(u=B/F\) along the line gives \(\partial_xu_z=-h\) at zero. Also \(G=(B-u)F\) as a directional derivative and \(B-u=0\) at zero, so \(-g=G_z=2(-h-\partial_z u_x)\). These first-order identities only require the extra line condition to first order.

## A generic stage-9 obstruction

For a nonempty Zariski-open subset of the \((h,g)\)-plane, the subfamily is empty at stage 9. This subset contains \((1,1)\). Here and below, emptiness only concerns jets with the extra line conditions just specified.

Use the harmonic Cauchy recurrence of [alg_jets.py](alg_jets.py), with the option `--axis-sheet`. At degree \(k\ge5\) the extra row is the coefficient of \(x^{k-3}\) in \(B\cdot\nabla G\) on the symmetry line. Linear elimination over \(\mathbb Q(h,g)\) leaves seven necessary polynomial equations involving only three jet coefficients. In ordinary monomial notation they are
\[
  X=[xyz^2]\chi,\qquad Y=[z^3]\chi,\qquad Z=[yz^2]\chi .
\]
Here \([M]\chi\) denotes the coefficient of the monomial \(M\). The Cauchy generator calls these variables \(a4k1,a3k0,a3k1\), respectively. There is one residual equation from stage 8 and six from stage 9.

Give \(X,Y,Z\) weights \(3,2,1\), and homogenize each residual using a new variable \(w\) of weight one. The seven degrees, in the order of elimination, are \(6,8,7,6,9,8,10\). Direct substitution in the highest-weight terms shows that the homogenized equations have the common solution
\[
 (X,Y,Z,w)=\bigl(4/h^2,\;2/(3h),\;1,\;0\bigr).
\]
In weighted degree 13 there are 123 monomials. At \(h=g=1\), reducing the equations modulo 32003 gives a quotient of dimension one in this degree, with basis the class of \(Z^{13}\). Thus the matrix of monomial multiples of the seven equations has a nonzero minor of order 122 over the finite field. The corresponding rational minor is nonzero at \(h=g=1\) in characteristic zero and remains nonzero on a nonempty Zariski-open set. The elimination pivots and the displayed point at infinity are also defined at this specialization.

If an affine solution existed on this open set, evaluate degree-13 forms there with \(w=1\), and also at the displayed point with \(w=0\). These two evaluations are linearly independent on the quotient. The form \(w^{13}\) distinguishes the two, and \(Z^{13}\) evaluates to one at infinity. This contradicts the dimension bound of one.

The exact regeneration, substitution and graded quotient checks run with `python check_sheet_generic.py`. The script uses Python's standard library and Singular. [Verification script](check_sheet_generic.py)
## The entire line \(g=h\ne0\)

On this line \(s=3h/4\). Every triangular pivot used in the generic calculation specializes to a nonzero rational constant times a power of \(h\). Specialize the seven residuals and set
\[
  X=h^2x,\qquad Y=hy,\qquad Z=h^2z,\qquad t=h^2.
\]
After extracting a nonzero rational multiple of a power of \(h\) from each equation, its coefficients are integer polynomials in \(t\). The transformed point at infinity is \((x,y,z,w)=(4t,2t/3,1,0)\), using weighted scaling to set \(z=1\).

Form the same degree-13 matrix, a \(135\times123\) matrix in this case. Discard its column for \(z^{13}\). Two square minors of the resulting matrix have respective degrees 313 and 324 in \(t\). Their primitive greatest common divisor, computed over the integers, is \(t^{149}\). Thus at least one minor is nonzero at every nonzero \(t\), and the degree-13 quotient has dimension at most one. The two evaluations from the preceding proof exclude every affine solution.

Run `python check_sheet_diagonal.py` for this calculation. It constructs both integer polynomial matrices and computes their determinants and greatest common divisor with FLINT. [Verification script](check_sheet_diagonal.py)

## All critical-sheet jets with \(h_0=0\)

For every \(g_0\ne0\), no stage-9 jet over \((0,g_0,-g_0/4)\) satisfies \(H(x,0,0)=O(x^7)\). This is an additional condition on the symmetry line. It holds for any formal solution with a critical sheet through that line.

Use the harmonic Cauchy coefficients of the jet generator and put \(g=g_0\), \(q=a_{3,1}\). After the first linear reductions, stages 7, 8 and 9 contribute equations in nine remaining Cauchy coefficients. Further linear reductions divide only by nonzero rational constants, powers of \(g\), and the factors \(16q+1\), \(24q+1\), \(32q+1\).

First assume the three linear factors are nonzero. Put \(A=g a_{3,0}\) and \(S=g^2\). Clearing denominators and removing common powers of \(g\) gives seven necessary polynomials in \(A,S,q\). Their degrees in \(A,S\), in the order used by the verifier, are \(4,6,5,4,7,6,8\). Homogenize in \(A,S\) by adjoining \(U\). Multiply each polynomial by every monomial in \(A,S,U\) that raises its degree to eight. This gives 56 rows on the 45 monomials of degree eight. At any solution \((A,S,1)\), the vector of monomial values is nonzero and is in the matrix kernel. Every maximal minor must therefore vanish at \(q\).

Four explicit maximal minors have greatest common divisor in \(\mathbb Q[q]\), up to a nonzero constant,
\[
q^{29}(8q+1)^{23}(16q+1)^{34}(24q+1)^{30}(32q+1)^{61}(14q^2-21q+5).
\]
The three factors allowed by the pivot assumptions are \(q\), \(8q+1\), and \(14q^2-21q+5\). For each, adjoining that factor and \(tS-1\) to the seven polynomials gives the unit ideal over the rationals. At each excluded pivot \(q=-1/16,-1/24,-1/32\), specialize the original equations before the division and adjoin \(tg-1\). These three ideals also have Gröbner basis \(\{1\}\).

The verifier generates the stage equations, computes the four determinants over \(\mathbb Z[q]\), and checks all six Gröbner bases. Run `python verify_sheet_zero.py` with Singular, FLINT 3 and a C compiler. [Exact verifier](verify_sheet_zero.py)

## A criterion for a continuous similarity

An exact aligned solution is determined by its terms of transverse degree at most three along the line. To see this, compare two such series and suppose their first difference in powers of \((y,z)\) has degree \(d\). Reflection symmetry gives odd \(d\ge5\). Its coefficient \(P_d(x,y,z)\), homogeneous in \((y,z)\), is harmonic in these two variables. The terms of degree \(d-4\) in the difference of the equations \(T=0\) give
\[
 (B\cdot\partial)^4 P_d=0
\]
with \(B\) evaluated on the line. Indeed, the fourth-order symbol of \(T\) is \(2(N\cdot\xi)(B\cdot\xi)^3\), and \(N\) is a nonzero multiple of \(B\) there. A fourth directional derivative is injective on two-dimensional homogeneous harmonic polynomials of degree \(d\ge5\). In coordinates with that direction horizontal this follows by differentiating the real and imaginary parts of \((y+iz)^d\). Consequently \(P_d=0\), proving uniqueness. The argument applies also to formal series, using the common power series in \(x\) as coefficients.

In fact the two normalized parameters \(h,g\) must vary as a pair along the line. Let \(b=|B|\), \(D_1=b'/b\), and let \(\theta\) be the angle of \(B\) in the \(yz\)-plane. Normalizing at a line point rotates by \(\theta\), scales lengths by \(1/D_1\), and multiplies the potential by \(D_1/b\). At each normalized point, with \(c=D_1'/D_1^2\),
\[
 h=-\theta'/D_1,\quad
 [yz^2]\widehat\chi=(1+h^2-c)/2,\quad
 [z^3]\widehat\chi=(h'/D_1+g/2+hc)/6 .
\]
These follow by differentiation of \(B_y+iB_z=b e^{i\theta}\), harmonicity, and the already fixed cubic coefficients \([y^3]\widehat\chi=-1/3\), \([y^2z]\widehat\chi=h-g/4\).

If the normalized values of \(h,g\) are constant, the stage-5 conditions give
\[
 8 c^2+\tfrac14(-3g^2+48gh-96h^2-72)c
       +g^2/2-14gh-8h^4+22h^2+10=0 .
\]
Here is a direct way to check the identity. Write \(q=(B_y,B_z)\) along the line, and multiply out the conditions of constancy as
\[
 \det(q,q')+h F_x/2=0,\qquad
 B_yG_z-B_zG_y+gF_x^2/4=0.
\]
Use their available coefficients, \(H|_\ell=0\), and the linear terms of \(T,D\) on the general odd harmonic 5-jet. Nine linear pivots are, in one elimination order, \(-6,-3,4,12,480g,96g,-96g,20,-12\). The sole remaining equation, after substituting \([yz^2]\widehat\chi=(1+h^2-c)/2\), is the displayed quadratic. The Cartesian verification uses ordinary coefficients and the original determinant equations. [Stage-5 identity check](check_sheet_similarity.sing)

The coefficient of \(c^2\) is eight. Thus, if \(h,g\) were both constant, \(c\) would be constant too, and all normalized third jets would agree. At the original normalization this gives \(D_1=(1-cx)^{-1}\) and \(\theta=-h\log b\).

Consider the one-parameter similarities generated by
\[
 K=(1-cx)\partial_x-c(y\partial_y+z\partial_z)-h(y\partial_z-z\partial_y).
\]
Their time-\(t\) maps carry a line point to one whose \(b,D_1,\theta\) are \(e^t b,e^{ct}D_1,\theta-ht\), respectively. The derivative of the map is a length scaling \(e^{-ct}\) and a rotation through \(-ht\). Hence equality of normalized third jets says the pulled-back potential and \(e^{(1-c)t}\chi\) agree to transverse degree three at every line point. Both are aligned solutions, so uniqueness gives \(K\chi=(1-c)\chi\). The real screw-similarity obstruction of [check_homogeneous.sing](check_homogeneous.sing) excludes this case. Thus a zero-dimensional bound for the projection onto the normalized parameter pair would already rule out a branch of aligned formal solutions.
