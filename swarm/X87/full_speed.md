# Bounded full-speed poles

Use X28's particular branch in the normalization of [the brief](BRIEF.md). Let a varying-curvature algebraic lower orbit have a place with bounded tilt, speed and spin and residue \(r=-1\). The accepted parity and integrality theorem makes the following series convergent in \(h=\kappa^{-2}\). Put \(J=x(0)\), \(J^2=-1\), \(l=\kappa'/(\nu\kappa)\), \(x=-\sigma\), \(z=(\tau-I_2)/\nu\), and introduce the local scalars
\[
 x=J(1+\textstyle\sum_{j\ge1}X_jh^j),\quad
 P/(J\nu)=\textstyle\sum_{j\ge1}P_jh^j,\quad
 T/\nu=\textstyle\sum_{j\ge1}T_jh^j.
\]
Then \(l=P/\nu-x, z=T/\nu-h, D_sh=-2\nu l h\). The new results below are exact arithmetic, internally checked, except where modular evidence is explicitly indicated. [Previous referee review](REVIEW_2.md)

## Five-power coefficient system

For a strength coefficient at odd v-degree, store its physical value divided by \(J\), denoted with a tilde. Let \(d=2j_2/\nu\), \(p=\mathrm{pp}\), \(i=\nu I_2\), and \(X=X_1\). The low equations give
\[
\begin{aligned}
 p&=\nu^2(P_1+dX-I_2^2)+2i,\qquad b_{20}=(d-p+\tilde b_{11}+1)/2,\\
 b_{02}&=b_{20}-\tilde b_{11}-1/2,\qquad
 c_{30}=c_{12}+\tilde c_{21}-\tilde c_{03}+1/6 .
\end{aligned}
\]
These relations can equivalently be solved for \(P_1,b_{20},b_{02},c_{30}\) using only \(\nu\ne0\). We use the flux-angle freedoms to set \(\tilde c_{21}=\tilde g_{23}=0\). Higher strengths remain free before imposing their equations. The physical angle shift adds the same multiple to \(c_{21},c_{03}\). [Gauge calculation, §2](../X31/fifth_theorem.md)

Write \(\bar R_m=h^m R_m\) for the scaled coefficients of X28 order \(m\). The first new step solves, in order, the \(h^2\) Riccati equation for \(X_2\) and the \(h^3\) rows \(Q_2,C_{32},Q_3,C_{42},C_{43},Q_4\) for \(P_2,T_1,I_4,e_{40},\tilde e_{31},e_{22}\). At this point all four level-6 rows are identically zero through \(\kappa^4\) for all complex parameters. From \(j=4\) through \(7\), the coefficients of Riccati at \(h^{j-1}\), of \(\bar Q_2\) at \(h^j\) and of \(\bar C_{32}\) at \(h^j\) solve successively for \(X_{j-1},P_{j-1},T_{j-2}\) by unit pivots. Division by a unit and substitution into every earlier pivot preserve the full solution set. The cut \(h^8=0\) is a differential ideal since \(D_sh\) is a multiple of \(h\). Every scaled row is regular in this ring. Thus the coefficients through \(h^7\) are exact. In a level-6 row the coefficients \(h^3,\ldots,h^7\) correspond to \(\kappa^4,\kappa^2,1,\kappa^{-2},\kappa^{-4}\). [Direct recurrence](full_jets.py) · [Term counts and pivots](full_jets.txt) · [Eliminator](full_elim.py)

M23's recurrence, with torsion computed directly from Riccati, agrees at two off-class Gaussian-rational Laurent germs. The test compares eight coefficients in each of ten rows, including their offsets. Both the generic leading slope \(X=2\) and the exceptional leading slope \(X=-1\) are represented. Every row comparison is exact. Only \(C_{43},C_{53}\) carry a factor \(J\) relative to the stored scalar. This is a second-engine test of the exporter on samples. [Comparison](full_m23.py) · [160 coefficient comparisons](full_m23.txt)

## How the upper constants enter

Use the seven coordinates and the row normalizations of [level6.md](level6.md). Set \(B=[h]x=JX\) and \(C=[h^2]x=JX_2\).

| Through curvature power | Upper rank |
|---|---|
| \(\kappa^4\) | 0 |
| \(\kappa^2\) | 4 |
| \(1\) | 5 if \(B=0\), 6 otherwise |
| \(\kappa^{-2}\) | 7 except at \(B=\pm J\), where it is 6 |
| \(\kappa^{-4}\) | 7 except at \(B=\pm J, C=0\), where it is 6 |

Indeed the four leading rows solve for \(a,b,e,f\) in terms of \(c,d,i_6\), with \(i_6=I_6/\nu\). After subtracting terms from earlier rows, the coefficients of their first derivatives in \(h\) are
\((\lambda-2i_6,2J\lambda,-\lambda-6i_6,\lambda+6i_6)\), where \(\lambda=B(-2Jc+5d)\). If \(B=0\), the next coefficient has minor 5 in \(c,d\). Otherwise the only kernel line is spanned by \((5J,-10/3,-5J,2,5J,5J,0)\). Its full image in the four normalized rows is
\[
 (-5JH,10H,5JH,5\dot H-(5J+10x)H),\qquad
 H=(x-J)^2+h^2,\quad \dot H=D_sH/\nu .
\]
The nonzero leading coefficient of \(H\) therefore determines exactly when the seventh upper coordinate is recovered. \(H\equiv0\) means \(x=J(1\pm h)\) on the germ. The finite condition \(B=\pm J,C=0\) only delays recovery beyond the five-power window. [Symbolic rank proof](full_rank.py) · [Minor and kernel checks](full_rank.txt)

## The generic moving-slope chart

On \(X(1-X^2)\ne0\) set \(v=\nu^2 X, R=I_2/(\nu X), U=(P_1+dX-I_2^2)/X, A=X^2\). Thus \(i=vR, p=v(U+2R)\). The remaining equations use \(b=\tilde b_{11},c=\tilde c_{03},d,v,R,U,A\). All other profiles and jets used by the finite system have been eliminated by divisions by units on this chart. The residual equations are even in \(X\) after removal of common unit factors. Each solution of these scalar equations lifts to a solution of the truncated system, by choosing \(X^2=A, \nu^2=v/X\) and substituting into the recorded pivots. Existence of an algebraic orbit requires the subsequent coefficients as well. [Scalar normalization](full_scalar.py) · [Exact compact system](pole_system.py)

There are six residual equations through curvature power zero, thirteen through \(\kappa^{-2}\), and twenty-one through \(\kappa^{-4}\). One of them is the following necessary relation involving only the profiles and the initial slope
\[
 15\nu^2 (d+4p)X+d(17p-18i)+36i^2+540ip-270p^2-16p=0. \tag{1}
\]
In the normalized scalar rows let \(D=(Q5_{h5}-C53_{h5})/(16A)\). Exact polynomial multiplication gives
\[
3D-(40d+120vR+180v-107)Q4_{h4}
=-10A\{16dR+17dU+15d+36vR^2-540vRU+120vR-270vU^2+60vU-32R-16U\}.
\]
Multiplying the brace by \(v\) gives (1). At \(X=\pm1\) direct characteristic-zero row reduction gives the same relation for complex profiles. If \(d+4p\ne0\), the pressure, current and transform profiles fix the first tilt correction at every pole with nonzero initial slope. For physical profiles that correction is real. The eliminated system and its guards impose no reality condition on the place itself. [Identity and guard checks](pole_system.py) · [Transformation to physical scalars](natural_scalars.py) · [Exceptional nonzero slopes](slope_signs.txt)

For real profiles \(b=0\) follows from the boundary equation for \(b_{02}\), since \(J=\pm\mathrm i\). The boundary equation for \(c_{30}\) gives equality of the two physical odd cubic coefficients, so \(c=0\) in the chosen gauge. These constraints follow from reality of the profiles at any complex pole.

### Recovery of the odd lower strengths

On the generic chart define
\[
 B_0=3U^2-4R-4U-1,\qquad D_0=(3U+1)A+U-3 .
\]
Direct differentiation of the compact rows gives
\[
 \partial_b Q4_{h4}=-9AB_0,\qquad
 \partial_c C53_{h5}=30A^2B_0,\qquad
 \partial_c(C42_{h5}+Q3_{h5})=96AD_0 .
\]
The indicated dependences are affine. **The whole divisor \(B_0=0\) is excluded in characteristic zero, even for arbitrary complex profiles.** At any candidate \(Q4_{h4}\) uniquely recovers \(b\), and \(C53_{h5}\) then uniquely recovers \(c\). This uses (1) and only one lower coefficient at \(h^6\), namely \(Q3_{h6}\), in addition to the rows through \(h^5\). The control uses the separate five-power certificate below. [Unit pivots and their exceptional intersection](generic_face.py) · [Checks](generic_face.txt)

To verify the divisor exclusion, set \(u=U,\ R=(3u^2-4u-1)/4\), and \(E_0=12u^2+u+11\).

* If \(D_0=0\), \(A=(3-u)/(3u+1)\) since \(3u+1=0\) would give \(D_0=-10/3\). The three remaining rows used in the elimination of \(b\) have degrees at most one in \(b\). On \(E_0\ne0\), (1) solves for \(d\). The pairwise resultants in \(b\), then the resultants with \(Q4_{h4}\) in \(v\), leave the gcd \(u-1\) after removing the original units. At \(u=1\) two scalar equations in \(v\) have degrees 4 and 1 and gcd 1. At \(E_0=0\), reduce modulo the quadratic after each resultant. The final gcd with \(E_0\) is 1. [Univariate calculations](generic_face.txt)
* If \(D_0\ne0\), the row \(C42_{h5}+Q3_{h5}\) solves for \(c\). Write \(Q4_{h4}=a_1A+a_0\) at \(B_0=0\). For \(E_0a_1\ne0\), use (1) to solve for \(d\), then solve for \(A\). Five pairwise resultants in \(b\) are now polynomials in \(v,u\). Three resultants in \(v\) have degrees 792, 808 and 1078 in \(u\), and their gcd has five distinct irreducible factors of degrees \(1,1,4,5,13\). For each factor \(f\) the verifier works in the number field \(\mathbb Q[u]/(f)\). From one nonzero polynomial in \(v\) it removes factors shared with the known units, with multiplicity. The remaining common gcd with the other equations is 1 in all five fields.
* At \(a_1=0\), the constant coefficient of \(Q4_{h4}\) forces \((9u+4)d=6u+3\). These two coefficients in \(u\) are coprime. After solving for \(d\), the coefficients of (1) as an affine equation in \(v\) are coprime as well. The condition \(a_1=0\) then gives one degree-13 field, in which the remaining polynomials in \(A\) have gcd 1 away from their units. At \(E_0=0,\ a_1\ne0\), (1) instead fixes \(v\) in the quadratic field. The polynomials in \(d\) after \(A\) is recovered have common gcd 1 there. [Exact projections and number-field arithmetic](generic_boundary.py) · [Degrees and rational gcd checks](generic_boundary.txt)

For \(B_0\ne0\), one can keep \(Y=1/A,\ s=p-2i,\ i=\nu I_2,\ N=\nu^2X\) and \(d\). The two eliminations use only \(N,\ Y,\ Y-1\) and \(3s^2-4(s+i)N-N^2\) as units. The four remaining equations through \(h^5\) have degrees \(3,3,2,0\) in \(Y\), respectively. [Reduced equations](generic_reduced.py) · [Degrees through the next power](generic_reduced.txt)

### A proper algebraic locus for the two profile ratios

Put \(u=U,\ e=15+17U+16R,\ y=1/A\), and retain \(v=\nu^2X\). On \(e\ne0\), (1) solves for \(d\) and the two preceding pivots solve for \(b,c\). Write \(q,g_1,g_2\) for the resulting \(Q4_{h5},Q3_{h5},C42_{h5}\), with the primitive normalizations of the attached verifier. Their degrees in \(y\) are \(2,3,3\). Use the ordinary Sylvester determinant to set
\[
 r_j(v)=v^{-2}\operatorname{Res}_{y}(q,g_j),\qquad
 \mathcal P(u,e)=\operatorname{Res}_{v}(r_1,r_2).
\]
Both \(r_j\) are in \(\mathbb Q[u,e,v]\) and have degree 15 in \(v\). In each five-by-five inner determinant the elementary degree bound before division is 19. Expansion over \(\mathbb Q[u,e]\) gives zero for the two lowest and two highest coefficients in \(v\). At \(u=2,e=3\) the undivided ranges are exactly 2 through 17. The two specialized degree-15 polynomials have gcd 1, so the outer determinant of order 30 is nonzero there. This proves \(\mathcal P\) is a nonzero polynomial over \(\mathbb Q\).

The \(Q3_{h6}\) equation gives a third polynomial \(r_3=v^{-3}\operatorname{Res}_{y}(q,Q3_{h6})\) of degree 21 in \(v\). Its undivided range is 3 through 24, verified by the same determinant calculation. The second outer polynomial \(\mathcal P_6=\operatorname{Res}_v(r_1,r_3)\) is also nonzero at \(u=2,e=3\).

Consequently **every unrestricted complex full-speed pole on the generic chart must satisfy \(e\,\mathcal P(u,e)=e\,\mathcal P_6(u,e)=0\)**. This restricts the two profile ratios to a proper algebraic subset. A common finite root makes the fixed Sylvester matrix singular even at parameter values where specialized degrees drop. Both tests use the upper rows only through \(\kappa^0\). [Determinant definitions and symbolic end coefficients](generic_projection.py) · [Exact nonzero evaluations](generic_projection.txt)

## Exclusion of stationary slopes

Assume \(H\equiv0\). Put \(a=\pm1, x=J(1+a h), w=P/(J\nu)\), and \(\partial=D_s/(J\nu)\). Riccati gives \(T/\nu=a w\). The first differential equation \(Q_2\) gives, after two invertible linear changes among the remaining lower constants,
\[
 \partial h=2h(1+a h-w),\qquad \partial w=3w+h(m+n w).
\]
The differential coefficient of \(Q_2\) before the change is \(-2\nu^2 h/3\). Both new constants \(m,n\) are kept free. After two lower boundary pivots and removal of the common factor \(a\nu^3h^2\), the next scaled row \(\bar C_{32}\) is
\[
 K w+Lh-2w^2-2w^3-3mhw-2nhw^2
       +m(a-n/2)h^2+(2-n^2/2)h^2w .
\]
Here \(K,L\) depend on the profiles. The argument can allow arbitrary \(K,L\).

If \(w=\sum_{j\ge1} c_jh^j\), comparison of the flow gives \(c_1=-m\) and
\[
 (2j-3)c_j=(n-2a(j-1))c_{j-1}
       +2\sum_{t=1}^{j-1}(j-t)c_tc_{j-t},\qquad j\ge2 .
\]
The cubic forces \(L=Km\) and \(c_2(K+1/2)=0\), with \(c_2=m(2m+2a-n)\). On \(c_2\ne0\) substitute \(K=-1/2\). The coefficients at \(h^3,h^4,h^5\), together with \(s c_2-1\), have Gröbner basis \([1]\) in \(\mathbb Q[s,m,n]\) for each sign. If \(m=0\), the unique series is \(w=0\). In the other case \(n=2m+2a\) and \(w=-mh\) solves the exact flow, so uniqueness gives this affine series. These exhaust the possible motions on the stationary-slope chart.

Substitute each of these motions into the full lower hierarchy and the four upper rows through \(h^7\). The remaining scalar equations, with inverse of \(\nu\), have a rational Bézout identity for each sign and each motion. The verifier multiplies the generated coefficients by their multipliers and checks that the product is 1. This excludes every identically stationary slope at such a place, including complex strength coefficients. [Flow](stationary_full.py) · [Cubic and four axis certificates](stationary_cert.py) · [Exact products](stationary_cert.txt)

## The zero-quadrupole control

On \(P=T=0\), \(l=-x, z=-h\), and Riccati integrates to \((x/J)^2=1-2\alpha h+h^2\). At either pole of M23's lower class \(\alpha>1,\ F_4=D_4=0\), the five local powers \(4,2,0,-2,-4\) imply X31's rational unit. This control passed level 5 and fails level 6 as required. [Five-power argument](g0_local.py) · [Accepted control](REVIEW_2.md) · [Rational certificate](../X31/fifth_theorem.md)

The same conic calculation also excludes the complex extension of this class. For \(\alpha(\alpha^2-1)I_2\nu\ne0\), the Laurent coefficients in \(1,x/J\) are independent. X31's elimination divides only by these units, and its Bézout product is an identity over the rationals. At \(\alpha=0\) and on the irreducible conic with \(I_2=0\), a direct two-component reduction gives two further rational Bézout products. At \(\alpha=\pm1\) the two factors give stationary slopes. The exceptional conic checks use all polynomial coefficients on the lower orbit. [Conic equations](full_g0.py) · [Exceptional guard checks](complex_g0.py) · [Rational products](complex_g0.txt)

## Reproduction

Run commands from the repository root with `SW_MEM_GB=4 swarm/sw run X87` followed by the script path and arguments. The three large tables belong in the ignored scratch directory.

| Script and arguments under `swarm/X87/` | Regenerated SHA-256 |
|---|---|
| `full_jets.py 7 --tag full7` | `1241708142652340bfee61fc4c2c4976fdc581ed1b6d7226ef28f6f83ddd4684` |
| `full_elim.py 7 --ix --disc --set c21=0 --tag fullg` | `d65280132786c85d265dc6238d8cb6fc908e447e040e92ad790cbd99bc75e02f` |
| `full_scalar.py fullg7` | `725d45bc7e06a16a80b2c10d57fefa0ba67bfb964646293e14e795c4db608894` |
| `full_elim.py 7 --set X1=0 --set c21=0 --tag exc0_` | `120c6007db90ec2ee12b02b3f7587f9bacb1d734d7501c836b8f34cc593d0d23` |
| `full_elim.py 7 --set X1=1 --set c21=0 --tag exc1_` | `bc31149f30d2005c50990dd748fcee3900e5c708c6868157bfb827907ee857dd` |
| `full_elim.py 7 --set X1=-1 --set c21=0 --tag exc-1_` | `a87ff8ae6d05297dfe2bf28d0063443f19e553a20090529f4ea5f63b8315b6d4` |

## Real profiles at a complex place

The order-three pivot gives the independent identity
\[
 4\nu I_4=-ip-2dp+6di+p-d\nu^2X .
\]
It holds at every initial slope. If \(d\ne0\), real profiles force \(X\in\mathbb R\). If \(d=0,\ p\ne0\), equation (1) does the same on the generic chart. The exceptional slopes \(0,\pm1\) are already real. If \(d=p=0\) and \(X\) were nonreal, (1) would give \(i=0\), and the generic real-profile \(Q4_{h4}\) becomes \(18N^3\), where \(N=\nu^2X\ne0\). Thus **every surviving physical full-speed place has real \(X\)**. Real here refers to the Taylor coefficient \(X\) in \(x/J\). The place is still a point on the complex normalization. [Universal \(I_4\) identity](reality.py) · [Coefficient checks](reality.txt) · [Degenerate row](real_pole_system.py)

For real \(X\), \(P_1\) is real by the pressure boundary equation. Riccati, \(Q_2\) and \(C_{32}\) determine the successive state jets over the reals once \(b=c=0\). Their remaining input profiles through cubic order are real, and their pivots are real after the fixed factor \(J\) is removed. The stored odd quartic and quintic strengths are purely imaginary. Every raw row in the five-power window has real coefficients in these stored variables and is jointly affine in them. Taking the real part therefore gives a necessary system with \(\tilde e_{13}=\tilde e_{31}=\tilde g_{05}=\tilde g_{41}=0\) in the chosen gauge. The affine assertion is checked term by term in all 76 nonzero raw coefficients. Thus this restriction applies also to orbits whose physical odd strengths are nonzero. [Verification](reality.py)

On the symmetric necessary system with \(X=0\), the ordinary characteristic-zero standard basis of the equations through \(\kappa^0\) is \([1]\). For \(X\ne0\), put \(A=X^2\) and \(N=\nu^2X\). In the following checks, the \(A=1\) equations are generated on the chart \(X\ne0\) without dividing by \(1-A\). At \(A=1\) polynomial row operations recover (1) with only \(N\) inverted. The square-slope change thus covers both signs. [Real systems](real_pole_system.py) · [Exact checks](physical_cert.py) · [Transcript](physical_cert.txt)

* If \(p=0\), (1) gives \(d=-36N\rho^2/(15-18\rho)\), with \(\rho=i/N\). At \(\rho=5/6\) the equation would give \(25N=0\), so that denominator is a unit. Substitute into the nine symmetric equations and, for \(A\ne1\), the six generic real-profile constraints. At \(A=1\), eliminating \(N\) by pairwise resultants gives gcd \(\rho^4(6\rho-17)\) up to a scalar. At both potential roots the original specialized polynomials in \(N\) have gcd 1 after removing powers of \(N\). On \(A\ne1\), eliminating \(A\) and then \(N\) gives gcd \(\rho^{24}\). At \(\rho=0\) one has \(d=p=i=0\), already excluded by \(18N^3\).
* If \(15N+17p-18i=0\), set \(u=p/N,\ t=(15+17u)/18=i/N\). Equation (1) gives \(NM=16u\), where \(M=60u+36t^2+540tu-270u^2\). At \(u=0\), \(M=25\), so \(uM\ne0\) throughout this case. Substitute \(N=16u/M,\ p=Nu,\ i=Nt\). At \(A=1\) the pairwise resultants in \(d\) have gcd 1 after removing the units \(u,M\). On \(A\ne1\) the same computation eliminates \(A\) first and again yields gcd 1. Each resultant is necessary even when the specialized degree in the eliminated variable drops. Every gcd and division is over the rationals. [Resultant construction and products](physical_cert.py)

These resultant checks restrict any real-profile candidate to \(X\in\mathbb R^\times,\ p\ne0,\ 15N+17p-18i\ne0\). In coordinates \(u=p/N,\ t=i/N\) it must have
\[
 d=\frac{16u-N(60u+36t^2+540tu-270u^2)}{15+17u-18t},
 \qquad A=X^2,\quad N=\nu^2X .
\]
The following rational identity eliminates this stratum as well.

### All physical profiles

**No varying-curvature algebraic orbit with real profiles can have a bounded \(r=-1\) curvature pole at level 6.** This holds at a complex place, for either \(J\). The upper coefficients through curvature power zero suffice.

For \(X\ne0\), take the nine real-part compatibilities through \(h^5\) obtained above and adjoin the left side of (1). Equation (1) holds at \(X^2=1\) by the separately verified row identity there. These ten polynomials are in \(\mathbb Q[A,d,p,i,N]\). Homogenize each to its own total degree with a new indeterminate \(H\). Their degrees are \(6,6,9,9,9,9,9,9,9,2\). Call the forms \(f_j\). Polynomial multipliers over \(\mathbb Q\) give
\[
                         \sum_j m_j f_j=N^5 H^9 .
\]
The verifier generates the forms from the raw equations. It reduces degree-14 multiples of each form modulo the quadratic form, then selects a nonsingular integer submatrix of order 2,721 using a prime. It solves that submatrix over the rationals, recovers the quadratic form's multiplier by exact division, and multiplies the original forms by all reconstructed multipliers over \(\mathbb Q\). The program checks equality of the complete polynomials. There are 3,157 nonzero multiplier terms. Set \(H=1\). A common zero would have \(N^5=0\), whereas \(N=\nu^2X\ne0\). No division by \(A-1\), by \(p\), or by either resultant denominator is needed here. A second exact product on the specialization \(A=1\) gives \(N^4H^6\). The separate zero-slope standard basis closes \(X=0\). [Rational multiplier construction and verification](macaulay_pole.py) · [Exact products and multiplier digests](macaulay_pole.txt) · [Zero-slope standard basis](physical_cert.txt)

The earlier accepted half-speed obstruction now combines with this calculation to exclude the bounded-tilt, bounded-speed, bounded-spin curvature poles on physical algebraic orbits. The new full-speed result is exact and internally checked, pending referee review. [Half-speed proof and review](REVIEW_2.md)

## Exceptional slopes and arithmetic evidence

### Zero slope with unrestricted complex profiles

**At \(X=0\), the coefficients through \(\kappa^0\) exclude every choice of complex profile constants over characteristic zero.** Put \(s=p-2i\), \(W=\nu^4\ne0\). The specialized equations contain only even powers of \(\nu^2\). The \(C42,C43\) coefficients at \(h^5\) determine \(\tilde e_{13},e_{04}\) with determinant \(-139968000W^2\). All calculations below start with the unrestricted exceptional rows.

* On \(s\ne0\), the \(C43,Q4\) coefficients at \(h^4\) determine \(c_{12},\tilde c_{03}\) with determinant \(864s^2\). The \(Q3\) coefficient at \(h^4\) has coefficient \(-3s\) on \(\tilde b_{11}\). Use \(t=i/s,\ w=W/s^2\). Five equations remain in \(d,s,t,w\). Polynomial row remainders and cancellation of powers of \(s,w\) give degrees \(3,6,8,8,11\). After ordinary homogenization with \(H\), the verifier reconstructs rational multipliers with product \(wH^{17}\). Taking \(H=1\) contradicts \(w\ne0\).
* On \(s=0,\ i\ne0\), the \(h^4\) row \(Q4-4C43\) determines \(\tilde b_{11}\). The next pivots determine \(c_{12},\tilde c_{03}\). Their respective three pivot coefficients are \(-72i,-576i^3,4320i^4\). The remaining five homogenized forms have a rational multiplier product \(W^4H^6\), which excludes this chart.
* On \(s=i=0\), \(Q3\) and \(Q4-4C43\) at \(h^4\) give \(3d-2=5d-4=0\) after cancelling \(W\) and numerical factors. Five times the first equation minus three times the second equals 2.

The exact checks run with `exceptional_core.py`, `macaulay_pole.py e0closed 'W^4*ht^6'` and `macaulay_pole.py e0open 'W*ht^17'`. The open-chart identity has 4,345 nonzero multiplier terms. [Specialized equations and elimination](exceptional_core.py) · [All three rational checks and digests](exceptional_core.txt)

### The nonzero exceptional slopes

The sign identity reduces \(X=\pm1\) to \(X=1\). Here \(N=\nu^2\ne0\). Set
\[
 S=(p-2i)/N-1/2,\qquad L=16i/N+9+4S-12S^2,\qquad
 E=15+17(p-2i)/N+16i/N .
\]
Thus \(2E=2L+24S^2+26S+29\). **Every point on these two exceptional slopes is excluded over \(\mathbb C\) in characteristic zero.**

The \(Q4\) coefficient at \(h^4\) is linear in \(\tilde b_{11}\) with coefficient a nonzero scalar times \(L\) after powers of \(N\) are removed. A constant linear combination of \(C42,C43\) at \(h^5\) has coefficient a unit times \(S\) on \(\tilde c_{03}\). At \(S=0\), a combination of \(C42,C52\) at the same order instead has coefficient a unit times \(L\). The rows involving \(e_{04}\) at \(h^6\) are affine in it. The verifier aligns powers of \(N\) in its coefficients, computes linear relations over \(\mathbb Q\) among them, and keeps those combinations of the original equations. Each retained row is necessary at every profile value, including where every coefficient of \(e_{04}\) vanishes. [Equations and exact eliminations](exceptional_unit.py)

* At \(S=L=0\), polynomial row operations and cancellation of powers of \(N\) give the constant 1. At \(S=0,\ L\ne0\), the two pivots above remove \(\tilde c_{03},\tilde b_{11}\). The rational multiplier verifier gives \(LH^{10}\) at degree 11. These cases use the upper coefficients through \(\kappa^{-2}\). [Two exact checks](exceptional_unit.txt) · [Rational verifier](macaulay_pole.py)
* At \(L=0,\ S\ne0\), (1) is linear in \(d\) with coefficient proportional to \(E_0=24S^2+26S+29\). If \(E_0\ne0\), eliminate \(d\), then \(\tilde b_{11}\) and \(N\) by resultants. The resulting two degree-137 polynomials in \(S\) have gcd 1 after cancellation of the units \(S,E_0\). On \(E_0=0\), reduce modulo \(E_0\) after each resultant. The last linear polynomial in \(S\) is coprime to \(E_0\). Both cases use the upper coefficients through \(\kappa^0\).
* At \(SL\ne0,\ E=0\), use \((S,E)\) as the two slope/profile coordinates. The coefficients of the flux equation as an affine polynomial in \(N\) are coprime polynomials in \(S\). Its leading coefficient must therefore be nonzero at a solution. Solve for \(N\) and eliminate \(d\). Two univariate polynomials of degrees 46 and 65 have gcd 1 after removal of the known units. This also uses coefficients through \(\kappa^0\). [Resultant constructions](unit_resultants.py) · [Exact gcds](unit_resultants.txt)

On the whole open chart \(SL\ne0\), use native scalars \(s=p-2i-N/2,\ i=\nu I_2,\ N=\nu^2\). Write \(B_1=12s^2-4sN-16iN-9N^2\), so \(s=NS\) and \(B_1=-N^2L\). The same two pivots remove the odd cubic and quadratic strengths. A rational multiplier identity for the homogenized remaining equations is
\[
                  \sum_j m_jf_j=s^3N^3 B_1^3H^8 .
\]
At \(H=1\) its right side is nonzero. This uses the coefficients through \(\kappa^{-2}\), and needs no division by \(E\). The full product was checked over \(\mathbb Q\) with 8,773 multiplier terms. Its degree is 20 and the selected integer system has order 2,517. In the verifier's command, `S` stores \(s\) and `L` stores \(i\). Run `macaulay_pole.py e1main 'S^3*N^3*(12*S^2-4*S*N-16*L*N-9*N^2)^3*ht^8' --depth 6`. [Native coordinate reduction](exceptional_unit.py) · [Rational product and digest](exceptional_unit.txt)

### Opposite residues on a complex orbit

Even allowing arbitrary complex profiles, **the same level-6 orbit cannot have two bounded full-speed poles with opposite values of \(J\)**. The boundary formula for \(b_{02}\) at the two poles gives \(b_{11}/J=-b_{11}/J\). The cubic boundary formula gives \(c_{21}=c_{03}\) in physical coordinates. Fixing one common gauge sets both odd cubic coefficients to zero. Both initial slopes \(X\) are nonzero by the zero-slope certificate. The common \(I_4\) identity gives equality of the two \(X\)'s if \(d\ne0\). If \(d=0,\ p\ne0\), subtract (1) at the two places. If \(d=p=0\), (1) gives \(i=0\), and the \(Q4\) row at \(h^4\) is a unit times \(N^3\) on every nonzero slope. [Three degeneracy checks](paired_poles.txt) · [Verifier](paired_poles.py)

With \(X\) equal, \(P_1\) and the successive scalar state jets through this window agree by their unit pivot equations. The fixed even strengths have the same values at the two poles. The stored odd quartic and quintic strengths change sign with \(J\). Adding the two sets of raw equations and dividing by 2 cancels all those odd terms by joint affinity. The nine symmetric equations and (1) therefore hold at the common \(A,N\), and the rational product \(N^5\) excludes the pair. This argument uses complex addition alone. [Joint affinity and jet equations](reality.py) · [Symmetric rational product](macaulay_pole.txt)

### Unrestricted modular systems

At each of 65521 and 49157 the following saturated ideals have reduced basis \([1]\).

| Initial slope and profile assumptions | Last upper coefficient used |
|---|---|
| \(X=0\), all complex profiles | \(\kappa^0\) |
| \(X=\pm1\), all complex profiles | \(\kappa^{-2}\) |
| \(X(1-X^2)\ne0\), \(b=c=0\), all other profiles complex | \(\kappa^0\) |
| \(X(1-X^2)\ne0\), all complex profiles | \(\kappa^{-2}\) |

The exceptional systems are generated by specializing the universal raw rows before pivoting. Their only nonconstant guard is \(\nu^2\ne0\). The two signs at \(X=\pm1\) have identical residual polynomials through the five-power window under \(\nu^2\mapsto-\nu^2\) in the normalized complex constants. On the generic chart the guard is \(vA(A-1)\ne0\). All modular runs used explicit weight-4 inverse variables. The cluster returned the unit in its first window at each prime. Both submitted generic inputs were regenerated from the scalar equations and matched the returned hashes. Together these modular results cover every slope and all complex profiles, giving a CLAIM for this broader characteristic-zero statement. [Exceptional and real-profile modular units](finite_mod.txt) · [Generic returned units and regenerated hashes](cluster_return.txt) · [Sign identity](slope_signs.py) · [Sign comparison](slope_signs.txt)

The direct rational cluster computation on the necessary real-profile locus timed out after 6,600 seconds. The rational multiplier identity above closes the physical case. Direct rational computations for unrestricted exceptional profiles were submitted separately. All three exceptional slopes have local characteristic-zero certificates above. [Commands, resources and decision criteria](cluster/README.md) · [Return audit](cluster_return.py)

To reproduce the real-profile certificates, set the odd coefficients \(\tilde b_{11},\tilde c_{21},\tilde c_{03},\tilde e_{13},\tilde e_{31},\tilde g_{41},\tilde g_{05}\) to zero with separate `--set name=0` flags. Run the following with the standard lane launcher, after the raw table has been generated.

| Script and arguments, with those seven flags on the first two lines | Output |
|---|---|
| `full_elim.py 7 --set X1=0 --tag sym0_` | symmetric zero-slope equations, SHA-256 `f5d7a32f1d05ab8f298688591b9bdb157568ac360da49ea9bf2b30eeb40a46b6` |
| `full_elim.py 5 --ix --tag symnonzero_` | symmetric nonzero-slope equations, SHA-256 `a4907b7b403462b74816d5fc6e08f10c55ebfa0e2bdf903caef9acb82c504cb7` |
| `full_scalar.py symnonzero_5 --keep-discriminant --out symnonzeroscalar` | normalized system, SHA-256 `395985c95f8d5fcb215d2c7af3424115732bc4fce0e65a79154f658a4065caf6` |
| `physical_cert.py` | rational standard basis and four resultant checks |
| `macaulay_pole.py real 'N^5*ht^9'` | complete nonzero-slope physical certificate |
| `macaulay_pole.py axis 'N^4*ht^6'` | separate certificate specialized at \(X^2=1\) |
