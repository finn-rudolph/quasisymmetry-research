# Reduced boundary of the fixed-profile velocity equations

**Exact over characteristic zero, internally checked.** Fix any positions \(t,c,d\) with \(tcd\ne0\) and all profile constants. Give \(a,u,v\) weight one and \(\eta=iJ/(cd)\) weight two. Write \(h\) for the homogenizing coordinate and use the ordinary double cover \(\eta=iz^2\) when counting degrees. Homogenize each output to its full velocity degree and each successive Lie derivative to one degree higher before specializing. On \(h=0\), the common zero set of the fixed \(\Xi_4\), all seven raw level-five equations, and all their Lie derivatives consists of

* two conics in the plane \(a=0\), with equations \(\eta=u(u+v)\) and \(\eta=-v(u+v)\),
* two weighted-projective points in \(a=1\), at \((u,v,\eta)=(y,0,y/2),(0,y,-y/2)\), where \(y=(\omega_F-4)/(12cdt)\).

The isolated directions give four distinct points on the ordinary cover if \(\omega_F\ne4\). If \(\omega_F=4\), their common support is the \(a\)-axis, and the isolated scheme has length four there. The undifferentiated equations already give the indicated reduced support and the exact isolated scheme. This describes the homogenized equations at infinity. Lifting a boundary point to a branch of the affine equations requires additional orders in \(h\).

## The principal equations

Set \(s=u+v\) and \(G=(\omega_F-4)/(16cdt)\). The highest velocity parts extracted from the X64 flow give

\[
\begin{split}
Dt&=-2at,\qquad Dc=cu,\qquad Dd=dv,\qquad Da=-a^2,\\
Du&=Ga^2-as/4+\eta-us,\qquad
Dv=Ga^2-as/4-\eta-vs,\\
D\eta&=5a^2(v-u)/4+5a\eta/2-\eta s .
\end{split}
\]

Here and below \(D\) is the velocity-principal derivation. It differentiates the positions even though the fiber is evaluated at one fixed position. The exact field raises the velocity degree by at most one, so the nominal highest component of each prolonged row is \(D\) applied to the nominal highest component of the previous row. Clearing a position monomial before taking derivatives only makes a triangular change since that monomial is a unit. The principal output \(\Xi\) has degree four, the two \(W\) outputs have degree five, and the five \(H\) outputs have degree six. [Flow extraction](velocity_ends_axial.txt) and [certificate](velocity_ends.py)

## The plane \(a=0\)

Here \(\Xi=16cdt^2(us-\eta)(\eta+vs)\). Both factors define invariant loci because differentiating either factor and substituting its own root gives zero. On the first, \(Du=0,\ Dv=-s^2\). The normalized Bishop quadrupole jets are

\[
 Q_n/Q=u^n,\qquad \bar Q_n/\bar Q=(-u)^n+n(-u)^{n-1}s\quad(n\ge1).
\]

The recurrence is \(r_{n+1}=(D+u)r_n\) for \(Q\) and \((D+v)r_n\) for its barred partner, starting from one. The second conic exchanges \(u,v\) and the two jets. Substitution into the raw \(W_{12},W_{21},H_{04},H_{13},H_{22},H_{31},H_{40}\) gives zero in each case. The program verifies equality of this list with the complete level-five input. Tangency now proves vanishing of every prolonged row. [Raw substitutions on both conics](velocity_ends.txt)

The two smooth conics on the \(z\) cover are generically reduced inside the section \(h=0\). For example, off \(s=0\), \(\partial_\eta\Xi\) on the first conic is \(16cdt^2s^2\) up to sign. The doubled conic of the positive \(D\Xi\) hierarchy moves \(\eta\) by \(a(7u+v)/4\) modulo \(a^2\). On this double \(H_{03}\) has linear coefficient \(-16cdt^2u^2s/3\). On the second the coefficient is \(-16cdt^2v^2s/3\). To see that the positive equation supplies a simple normal, differentiate \(\Xi|_{a=0}\) by the field above. Its derivative in \(\eta\) on the first conic is a nonzero multiple of \(cdt^2s^3\), and likewise on the second. Thus \(\Xi\) (equivalently the level-four \(H_{03}\) up to a position unit) and \(D\Xi\) have independent normal differentials generically. The third line present for positive derivatives alone, \(v=-u\), gives \(H_{03}=-8cdt^2\eta^2/3\), leaving only its intersection with the two conics. [Doubled substitutions](velocity_ends_double.txt) and [positive-derivative tangencies](orbit_closure.md)

## The chart \(a\ne0\)

Set \(Y=(u+v)/a,\ Z=(u-v)/a,\ b=\eta/a^2\), and \(\partial=D/a\). Then

\[
 \partial Y=Y/2-Y^2+2G,\quad \partial G=(2-Y)G,\quad
 \partial Z=(1-Y)Z+2b,\quad
 \partial b=(9/2-Y)b-5Z/4 .
\]

An exact calculation over \(\mathbb Q[Y,Z,b,G]\) gives the isolated scheme directly. Normalize each of the eight raw outputs by its power of \(a\) and its position unit. For \(\Xi\) the unit is \(cdt^2\). For the seven level-five outputs in the order listed above the units are \(icdt,icd,cdt^3,cdt^2,cdt,cd,cd/t\). The program groups by position monomial, so possible profile terms surviving only by cancellation are retained until each coefficient is summed. For each row it obtains a single position unit times a polynomial in \(Y,Z,b,G\). All four variables are polynomial indeterminates in the rational calculation.

The reduced Gröbner basis of the eight normalized polynomials is \(Z-2b,\ 3Y-4G,\ 9b^2-4G^2\). The certificate also forms lifts relating the raw generators to the generators \(3Y-4G,\ 2b-Z,\ Z^2-Y^2\) and verifies both matrix products exactly. The \(\partial\) derivative of each new generator reduces to zero. Thus every prolongation leaves the scheme in this chart unchanged, including after specialization in \(G\). [Generator and verified ideal membership](velocity_ends_finite.py) and [transcript](velocity_ends_finite.txt)

### A second derivation of the reduced isolated directions

Use a local parameter \(\xi\) with \(\partial=(\xi/2)d/d\xi\) and \(\xi=1\) at the prescribed position. Write \(S=cd\) and \(t=t_0\xi^{-4}\). Since \(\partial S=SY\), the first two equations imply \(\partial^2 S-\partial S/2=2SG=(\omega_F-4)\xi^4/(8t_0)\). Likewise \(S(b-5Z/4)\) and \(S(b-Z/2)\) are eigenfunctions of \(\partial\) with eigenvalues \(2\) and \(7/2\). The general solution is

\[
\begin{split}
 S&=A+B\xi+C\xi^4,\qquad C=(\omega_F-4)/(24t_0),\qquad S(1)\ne0,\\
 SY&=B\xi/2+2C\xi^4,\qquad SG=3C\xi^4/2,\\
 SZ&=P\xi^4+Q\xi^7,\qquad Sb=P\xi^4/2+5Q\xi^7/4 .
\end{split}
\]

This derives the Euler functions also found in the position-curve analysis from the principal field alone. It applies to every initial velocity in this projective chart. [Position-curve calculation](orbit_closure.md)

The polynomial \(F=\Xi/(cdt^2a^4)\) in \(Y,Z,b,G\) has total degree four. After the displayed substitution, \(S^4F\) has nineteen possible distinct powers of \(\xi\). They are \(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,22\). Vanishing through the eighteenth derivative at \(\xi=1\) makes every coefficient zero by the Vandermonde determinant of these distinct exponents. All changes of derivative and output prefactors are by local units, hence preserve this order of vanishing. The coefficients of powers \(4,22,14\) are respectively \(105B^4/4,-6C^2Q^2,-28A^2Q^2\). As \(S(1)\ne0\), these force \(B=Q=0\). Then powers \(16,8\) give \(3C^2(4C^2-P^2)\) and \(A^2(4C^2-P^2)\), forcing \(P=\pm2C\). With either sign, every coefficient vanishes. [All nineteen coefficients](velocity_ends_integral.txt)

Consequently \(Y=4G/3\), \(Z=\pm Y\), and \(b=Z/2\). These two loci are invariant under \(\partial\). On the branch \(Z=Y\), the normalized jets \(r_n=Q_n/(Qa^n)\) satisfy \(r_{n+1}=(\partial+u/a-n)r_n\). Since \(\partial Y=(2-Y)Y\), one has \(r_1=r_2=Y\) and \(r_n=0\) for \(n\ge3\). The barred jets vanish in every positive order. The opposite branch exchanges the two jets. These substitutions kill all seven original level-five outputs, and invariance kills every positive derivative. [Raw checks on the isolated directions](velocity_ends_integral.txt)

Finally treat \(G\) as a parameter, freely equivalent to \(\omega_F\) over the localized position ring. The two isolated branches in the \(a=1\) chart form the reduced union

\[
 Y=4G/3,\qquad 2b=Z,\qquad Z^2=Y^2 .
\]

Its coordinate algebra is free of rank two over the parameter ring, with basis \(1,Z\). After adjoining \(z\) with \(iz^2=b\), the rank is four. Consequently the isolated scheme of every fixed-profile fiber at \(h=0\) has length four, including the case \(G=0\). It is disjoint from the plane quartic formed by the two conics. Their combined contribution to the projective Hilbert polynomial is at least \((4n-2)+4=4n+2\).

From the repository root, run the following certificate using the lane's workstation lock. The three arguments select the field listing, isolated-direction proof, and doubled checks. The invocation without an argument checks both conics.

~~~sh
flock -w 3000 swarm/X75/scratch/workstation.lock swarm/sw run X75 swarm/X75/velocity_ends.py
flock -w 3000 swarm/X75/scratch/workstation.lock swarm/sw run X75 swarm/X75/velocity_ends.py --axial
flock -w 3000 swarm/X75/scratch/workstation.lock swarm/sw run X75 swarm/X75/velocity_ends.py --integrate
flock -w 3000 swarm/X75/scratch/workstation.lock swarm/sw run X75 swarm/X75/velocity_ends.py --double
flock -w 3000 swarm/X75/scratch/workstation.lock swarm/sw run X75 swarm/X75/velocity_ends_finite.py
~~~
