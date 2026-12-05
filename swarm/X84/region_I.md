# Uniform exclusion of region I and of the forced stationary-quadratic family

Use \(T=t,\ e=t^p,\ A=ex,\ L=e/t,\ F=(4-o)A^2/T,\ o=\omega_F,\ b=o-4\ne0,\ K=2\ell_{FG}+o\omega_G\). Let \(c\) be the stationary position and \(d\) the moving one. In region I, \(\delta=p-m\) satisfies \(1/2<\delta<1,\ 2\delta<p\). Thus \(F\to0,\ u=A/F\to0,\ l=L/F\to0\). On the forced stationary-quadratic family \(\delta=1/2\), \(F\) is a unit and \(u,l\to0\). The proof excludes both settings for every complex profile.

## Normal graphs and their domains

Freeze the auxiliary speed \(e\) when computing ordinary jets and substitute \(e=t^p\) afterwards. Put \(P=eDc,\ V=eDd,\ z=e^2D^2c\); \(c,d,V\) are units. Write \(D_e=eD\). The field on \(c,d,P\) is \((P,V,z)\), and \(C_3,W_{11}\) determine \(D_eV,D_ez\) with unit pivots \(8c,32d\). The scalar field is
\[
 D_eL=2L(A-e(c+d)),\quad D_eA=-A^2+e^2H_s,\quad
 D_eF=-2e(c+d)F-2bAT L^2H_s ,
 \qquad H_s=h_F+2\beta T(c-d)-\beta^2T^2 .
\]
Every row is normalized on its pure highest ordinary jets, as in [the original fast chart](fast.md). For a function determined by a normal solve, its derivative on the solved graph must equal its original field component. These tangency tests may use the frozen derivation. Indeed \(P,V,A,L\) have degree one under the scaling of \(e\), \(z,F\) degree two and \(T,c,d\) degree zero. The normalized rows are homogeneous in this grading and the selected normal graphs are unique; they respect the scaling. Differentiating \(e=t^p\) adds the same Euler term on the two sides of a tangency identity.

Here is the justification for a uniform Taylor expansion when \(F\) can have arbitrarily small positive valuation. Set
\[
 A=Fu,\quad L=Fl,\quad T=-bFu^2,\quad e=-bF^2lu^2.
\]
Use weights one for \(P,A,L,F\), two for \(z,e\), and zero for bounded \(T\). In the ordinary raw field each reduction \(TL=e,\ TF=-bA^2,\ eF=-bLA^2\) preserves or raises weight. The unit \(W_{31}\) pivot at the origin, \(-192V^3/d^2\), first gives \(z=O((P,F)^2)\) in this substitution. At \(F=0\), for arbitrary \(P\), the conic field \(c'=P,\ d'=V,\ P'=P^2/c,\ V'=-2PV/c-dP^2/c^2\) makes every row vanish. Thus the effective \(H_{30}\) after this normal solve is divisible by \(F\). It starts in weight three. At \(u=l=0\), the quadratic part after division by \(F\) is a unit times \(P(16P+F/V)\). Its \(P^2\) coefficient stays a unit for \(u,l\to0\). A smallest-valuation comparison gives \(P=O(F)\) and \(z=O(F^2)\) at every ramification. [Arbitrary-\(P\) check](conic_split.py), [weighted field](conic_weight.py).

Write \(P=Fw,\ z=F^2 y\). After the \(W_{31}\) solve the effective \(H_{30}/F^3,\ W_{30}/F^4,\ H_{41}/F^4,\ H_{42}/F^4\) are regular formal series in \(F,u,l\) and \(w\) locally at either candidate root. The required lower-weight cancellations are finite identities of the raw polynomials. For example, in \(w'=VP/F\) the numerators of the first two reductions at \(F=u=l=0\) are proportional to \(w'(16w'+1)\) and \(w'(16w'-1)(16w'+1)\). Both selected roots \(w'=0,-1/16\) are simple also for \(W_{30}/F^4\). Its degree-four symbol for general \(u,l\), and hence the limiting solution for \(w\) at \(F=0\), is independent of \(d\). These assertions follow by retaining full weights through four, with \(P=Fw\); the leading-polynomial calculation keeps \(w,u,l\) indeterminate. [Weight checks](angular_system.py), [two root polynomials](angular_region.txt).

We now use \(W_{30},W_{31}\) to determine both normals and impose the remaining rows on that graph. The unit pivots in the scaled variables give functions regular jointly in \(F,u,l\) on either local branch near \(F=0\). Consequently the four weighted quotients just displayed are regular there. The tangency defect \(J_P=D_e(P_{\rm graph})-z_{\rm graph}\), divided by \(F^2\), is also regular. In fact \(P_{\rm graph}=Fw(F,u,l,c,d,V)\) with \(\partial_d w=O(F)\); all the field components other than \(D_e d\) are \(O(F)\), and \(D_e F=O(F^3)\). These facts control remainders even when infinitely many powers of \(F\) can fall below a fixed order in \(u\).

Away from \(F=0\) use the ordinary normal variables \(P-P_0,z\), where \(P_0=0\) or \(-F/(16V)\) at \(A=L=0\). The determinants of \(W_{30},W_{31}\) are respectively \(-6VF^3/(c^3d^2)\) and \(12VF^3/(c^3d^2)\). This includes every point of the forced stationary-quadratic model, without a condition on its quadratic first integral. The Taylor coefficients in \(u,l\) for small \(F\) can therefore be computed in the ordinary chart with \(F\) indeterminate: uniqueness identifies them over the fraction field, and the scaled chart supplies regularity at \(F=0\). All coefficient comparisons evaluate the rational functions at the actual units. They need no differential lift of the residue field.

## Second order for unequal centre and speed orders

At \(A=0\) the axial model \(P=z=0,\ D_eV=(LV-F)/(8c)\) and the affine model \(P=(LV-F)/(16V-L),\ z=D_eV=0\) solve all rows exactly for indeterminate \(F,L\). The normal graph therefore has \(H_{30}=0\) identically along \(u=0\). Its second-order terms, after division by \(F^3\), are
\[
 \begin{array}{ll}
 {\rm axial}: & u(14u+(1/c+4K/b)l)/3,\\[2pt]
 {\rm affine}: & u(175u+72Kl/b)/54 .
 \end{array}
\]
Both first-order terms vanish, identically in \(F\). The general error is in \(u(u,l)^2\). For the affine root with \(K=0\) the error is in \(u^2(u,l)\): the coefficient linear in \(A\) of the regular \(H_{30}\) after the two \(W\) solves vanishes identically with \(L\) indeterminate. This is the augmented determinant of the earlier uniform affine calculation, evaluated at \(U=(LV-F)/(16V-L)\); its denominators are units in the fraction field and its zero identity descends to the scaled chart. [Free-\(L\) determinant](affine_uniform.py), [full \(F\) calculation](family_order.py).

If \(v(A)<v(L)\), the \(u^2\) coefficients are units. If \(v(L)<v(A)\), the axial \(ul\) coefficient cannot vanish because \(\bar c\) is transcendental over the complex profile constants. On the affine branch \(K\ne0\) gives a unit \(ul\) coefficient, and \(K=0\) gives the unit \(u^2\) coefficient for every \(l\to0\). This closes the strict comparisons.

## Cubic order on \(v(A)=v(L)\)

Let \(S=A/L,\ R=cS\); both are units, and \(S=tx\). The four rows \(H_{41},H_{42},J_P\) and their unneeded companion \(H_{40}\) vanish through degree two on both \(W\) graphs, identically in \(F\). The cubic coefficients below are for \(A=LS\), with the common \(L^3\) removed.

On the affine branch the coefficients of \(H_{41},H_{42}\) are
\[
 -\frac{805FS^3}{4608cdV}(16cV^2+dF),\qquad
  \frac{805FS^3}{4608cdV}(16cV^2-dF).
\]
After division by \(FL^3\) their sum or difference forces a unit to vanish. The error is of positive relative valuation: \(H_{4i}/F^4\) is regular in \(u,l\), its lower coefficients vanish identically and \(FL^3=F^4l^3\).

For the axial branch put
\[
 B=133R^2+(20b-21)R-1,\quad
 C=1176R^2+(192b-186)R-9,\quad
 G=22400R^2+(4096b-3552)R-176 .
\]
After multiplying the cubic coefficients of \(H_{41},H_{42},J_P\) by \(512c^3dV/(FS),-256c^3dV/(FS),384cVF/S\), respectively, one obtains
\[
 64cV^2B+dFC,\qquad 32cV^2B+dFC,\qquad cV^2G+dFC .
\]
The errors again have positive relative valuation by regularity of \(H_{4i}/F^4\) and \(J_P/F^2\). Subtraction gives \(B=G=0\) in residue whether \(F\) vanishes or is a unit. From \(B=0\), \(\bar R\) is a complex scalar. The second-order \(H_{30}\) requires \(14\bar R+1+4\bar cK/b=0\). Hence \(K=0,\ \bar R=-1/14\), and \(B=0\) gives \(b=33/40\). But \(G=-1728/35\) there. This excludes the last axial case. The reflected position calculation is obtained by exchanging the two jets. In the second and third coefficients used here the combinations \(o,K\) are the same under the exchange (or, equivalently, the raw \(W\)-odd rows change overall sign upon reflecting their odd constants). A reflected raw check is recorded with the certificate.

**Level.** Exact algebra and a uniform valuation argument, internally checked. This closes the two region-I roots, including both residue loci on \(m=1\), and the remaining forced-tie family. See the final report for the independent-chart sample checks, dependencies and grades. [Symbolic certificate](region_certificate.py).

## Reproduction

From the repository root run `swarm/sw run X84 swarm/X84/region_certificate.py review`, also with `lane` and `reflected`. Each verifies both branches symbolically. The reflected run swaps all ordinary position jets in the referee rows and verifies the same identities. The additional program `swarm/sw run X84 swarm/X84/region_second.py` uses the referee's separate fixed-valuation field. It checks the predicted coefficients on both branches at \((p,m)=(5/3,1)\) and the axial branch at the forced \((3/2,1)\), with sufficient normal precision and the exceptional profile \(b=33/40,K=0\). [Lane certificate](region_certificate_lane.txt), [referee rows](region_certificate_review.txt), [reflected rows](region_certificate_reflected.txt), [separate field](region_second.txt).
