# Intermediate affine profiles at \(p=1\)

Write \(U=\overline{tDc},\ V=\overline{tDd}\). These are constants of the residue derivation \(\partial\), with \(\partial c=U,\partial d=V\). When \(F_0=0\), \(16UV=U+V\) and neither rate can be zero. Put \(r=16U-1\), hence \(U=(1+r)/16,V=(1+r)/(16r)\). The nondegenerate normal chart below requires \(r\ne1\) and \(r^2+4r+1\ne0\), as well as \(r(r+1)\ne0\), which the nonzero rates supply. The determinant is \((r-1)^2(r+1)^2(r^2+4r+1)/(65536c^3d^2r^3)\).

Use the raw affine expansion with frozen speed and \(L=1\) after differentiation. With \(n=F-(U+V)+16UV\) and \(z=e^2D^2c\), the two \(W\) rows give the normal graph. For arbitrary rates and speed, its nonradial rows \(H_{41},H_{42},D_eW_{30},D_eW_{31},D_eH_{41},D_eH_{42}\) have zero coefficients at \(1,A,T,A^2\). Thus their next potentially leading terms are \(AT,T^2,A^3\). These statements hold identically before restricting the rates to the residue curve, which permits arbitrary higher corrections to \(U,V\). [Free affine certificate](affine_vanish_review.txt).

**The regular chart is excluded for every \(0<m<1/2\)**, at all profiles. Here \(A=tx\) has valuation \(1-m\), strictly between \(1/2\) and 1. In each of the six nonradial rows the \(AT\) term is strictly earlier than \(T^2\) and \(A^3\). Its coefficient must vanish. Substitute \(A=T c V x_*\) into the full quadratic graph and extract the coefficient of \(x_*\) in degree \(T^2\); the extra factor \(cV\) is a unit. After clearing unit denominators, the resulting equations are homogeneous in \(c,d\) and profile independent. The gcd of all their position coefficients is \((r+1)^3\). If all position coefficients vanish at the actual \(r\), this is already impossible. Otherwise \(d/c\) is algebraic over the differential constants containing \(r\) and so is itself constant. Then \(\partial(d/c)=0\) implies \(d/c=V/U=1/r\). Substituting into all six gives common numerator gcd \(2(r+1)^3\), again impossible. This uses no constancy assumption on the initial \(r\) over the complex profile field. [Full quadratic coefficients](critical_graph_review.txt), [two exact gcds](critical_mixed.txt).

With \(m>1/2\) the original critical face requires \(o=4\). On the regular chart the radial Laurent term \(-4K_0 A^3/(3T)\) would have strictly lower valuation than either \(A^2\) or \(T\), while its regular part has zero linear \(A\) term. Hence \(K_0=0\). Now \(A^3\) is strictly earlier than both \(AT\) and \(T^2\) in the nonradial rows. Their cubic numerators are homogeneous in the position pair, with the sole additional profile combination \(\chi=\beta(\omega_G^3+3\omega_G\ell_{GG}+m_{GGG})\). Applying the same two possibilities for \(d/c\), exact elimination in either case gives
\[
 9r^4-192r^3+806r^2-192r+9=0,\qquad
 13200\chi+3204r^3-67029r^2+261916r-9111=0 .
\]
These conditions put \(r\) in the complex constants. The case of constant \(d/c\) now contradicts independence of the positions. The alternative with all position coefficients zero remains on these rates, subject also to the regular radial \(A^2\) coefficient. These polynomial conditions alone give no count of lifted descendants. [Exact cubic row computation](critical_jets_review.txt), [profile elimination](critical_elim_review.txt).

The singular normal loci and the intermediate half-wall require separate tests. The older intermediate classification, accepted in outline, is the input for these local claims. [First review](REVIEW.md).

For \(1/2<m<2/3\) the four regular upper candidates also fail their next transverse test. Work in the actual critical field \(E=tD\) with \(U=(1+r)/16,\ V=(1+1/r)/16+n\), and \(F=0\) identically. Put \(\tau=T/A^2\). On the two-normal graph, \(H_{30}/A^2\) and the nonradial rows divided by \(A^3\) are regular in \(r,A,\tau\). This follows directly from their vanishing at the lower orders, using \(T=A^2\tau\). Their leading radial coefficient fixes \(\eta=\ell_{FF}+h_F(\omega_G^2+\ell_{GG})\) at
\[
 -\frac{3r^4+385r^3+1532r^2+385r+3}{96r(r^2+4r+1)}.
\]
Take the two linear columns in \(r-r_0,\tau\) at \(A=\tau=0\), differentiating before substituting the values of \(\eta,\chi\) at a prospective quartic root \(r_0\). At the rational position point \(c=2,d=3\), the gcd of their two-by-two minors with the quartic is one. The position residues are independent over the complex field containing \(r_0\), so the matrix has rank two there as well. In this interval \(v(\tau)=2m-1<v(A)=1-m\), which contradicts the least valuation of the two linear columns. [Actual field](critical_actual.py), [exact rank tests](critical_transverse_review.txt). The separate fixed-valuation referee chart reproduces the mixed and pure cubic \(H_{41}\) coefficients at \(m=1/3,2/3\), respectively, for \(r=2\) with the positions and leading centre free. [Second-field checks](intermediate_second.txt).

The \(A\) column closes the rest of the regular upper chart, including \(m=2/3\). In the same physical field take the coefficient of \(A^3\) in the radial row and \(A^4\) in each nonradial row at \(T=0\). They provide the third linear column for the regular normalized equations. Evaluate the three columns after imposing all three scalar constraints (the quartic, \(\eta\) and \(\chi\)). The quartic is coprime to the numerator of \(\chi(r)\), so every candidate has \(\beta\ne0\); this permits elimination of \(m_{GGG}\) using \(\chi\). At each of \((c,d)=(2,3),(3,5),(2,5)\) the radial and first nonradial rows give a two-column pivot invertible on every quartic root. If the full matrix had rank below three over the actual position field, all of its minors would vanish identically in the independent positions, hence at each of these three points. After reducing modulo the quartic and clearing unit denominators, the collected minors involve only \(r,\beta,h_F,\ell_{GG},\omega_G\). Together with the quartic they generate one over \(\mathbb Q\). Thus the full linear matrix has rank three at every profile. The least of the valuations of \(r-r_0,\tau,A\) gives a contradiction for every \(1/2<m<1\), irrespective of how they compare. This carries the four algebraic roots one complete transverse layer beyond their creation and eliminates all of them. [Checked quartic-order eliminant](critical_refine_review.txt), [exact construction](critical_refine.py).

## The second singular factor

At a root of \(r^2+4r+1\), the regular radial row restores the time variable as a third normal. For \(W_{30},W_{31},H_{30}^{\rm reg}\) the determinant in \((n,z,T)\) on \(F_0=0\) is
\[
 -\frac{(r-1)^2(r+1)^6}{1048576c^3d^2r^4}.
\]
The first displacement in \(A\) solving all three rows with \(T_1=0\) has only \(192UV-16(U+V)+1\) in its denominators. That factor is nonzero here. Use the three-normal implicit graph with the radial right-hand side \((4/3)K_0 S\), \(S=A^3/T\). Its \(S\)-linear coefficient in \(T\) is proportional to the two-by-two \(W\) determinant; its residue is zero on this second singular factor. For \(m\le1/3\), \(A^2=o(T)\), \(S=O(T)\), and every term of degree at least two involving \(S\) is \(o(T)\). This contradicts the \(T\) equation for every \(K_0\). If \(K_0=0\) the same contradiction applies for every \(m<1/2\). [Exact augmented determinant and denominators in the lane](critical_augmented_lane.txt), [referee rows](critical_augmented_review.txt).

For \(o=4,K_0=0\), the coefficient \(T_2\) of \(A^2\) on this augmented graph extends from the ordinary chart. There it equals minus the ratio of the regular radial \(A^2\) and \(T\) coefficients. Its value at \(r^2+4r+1=0\) is \(-68r^2/(3(r+1)^4)\), independently of \(\eta\). Thus \(v(T)=2v(A)\) at this second singular factor, excluding every \(m>1/2\) with \(K_0=0\). For any critical affine rate, at \(m\ge2/3\) a nonzero \(K_0\) is impossible because the regular radial part tends to zero whereas \(A^3/T\) is a unit or diverges. These last observations do not classify the \(r=1\) singularity. [Radial coefficient pair](critical_coeff.txt).

The remaining cases at this singular factor also close. Write \(S=(4/3)K_0 A^3/T\) for the radial right-hand side. On the augmented three-normal graph the nonradial rows vanish through constant, linear and pure quadratic-in-\(A\) order, identically in the base rates. This follows on the dense ordinary chart from the free coefficient identities and extends through the unit augmented determinant. There the regular radial coefficient of \(T\) is \(H_T=-(r+1)^4/[16r(r^2+4r+1)]\). If \(M_{AT},M_{TT}\) are the ordinary nonradial coefficients of \(AT,T^2\), then the coefficients of \(AS,S^2\) on the augmented graph are \(M_{AT}/H_T,M_{TT}/H_T^2\). This division takes place before specialization. Both quotients extend regularly to the singular factor. In \(H_{41}\) they are
\[
 -\frac{3(45cr+161c+45dr+19d)}{256cd},\quad
 -\frac{9(4c^2r+15c^2-cdr-2cd+4d^2r+d^2)}{cd}.
\]
Both are nonzero at either fixed singular root because \(c,d\) are algebraically independent. If \(K_0\ne0\) and \(m<1/2\), then \(A^2=o(S)\) and \(S=o(A)\), so \(AS\) is uniquely first. For \(1/2<m<2/3\) the uniquely first term is \(S^2\). At \(m=1/2\) the two columns have a two-row minor \(-27(44cr+163c+44dr+13d)/(128cd)\). Hence these cases are excluded for arbitrary profiles, even when the individual rates have further corrections. For \(m\ge2/3\), use the radial valuation obstruction above. [Six augmented rows and minors](critical_singular_forcing.txt), [exact coefficient extraction](critical_singular_forcing.py).

When \(K_0=0,m=1/2,F_0=0\), necessarily \(o=4\). The regular radial equation on the augmented graph fixes \(T/A^2=-17/3\) at the singular rate. To compute the next nonradial coefficients, first solve the regular radial equation for \(T_2(r,\eta)\) on the ordinary chart and substitute that function into the full physical cubics. A higher coefficient of \(T\) is irrelevant because the lower coefficients in these rows vanish identically. The resulting coefficients extend through the augmented determinant and have denominators coprime to \(r^2+4r+1\). Since \(r\) is a fixed complex root, equate every homogeneous position coefficient to zero. The cubic coefficients, including those of \(E H_{30}\), together with \(r^2+4r+1\), have Gröbner basis \([1]\) over \(\mathbb Q\) in \(r,\eta,\chi\). This finishes both roots throughout \(0<m<1\). The complete physical field, the ten raw rows used, and their first derivatives agree between the two raw generators through the orders used here and in the ordinary transverse test. [Singular cubic certificate](critical_second_factor.txt), [full raw-field comparison](critical_rows_audit.txt).

## The intermediate half-wall

For the ordinary \(F_0=0,m=1/2\) chart, \(o=4\), \(K_0=0\) and \(\tau=T/A^2\) is a unit constant in the residue derivation. In both alternatives for the homogeneous cubic position equations (all coefficients vanish, or \(d/c=1/r\)), elimination gives
\[
 (r-1)^2(23r^2+42r+23)\tau+9r^4-192r^3+806r^2-192r+9=0 .
\]
The quartic has no common root with the coefficient of \(\tau\). The radial equation then expresses \(\eta\) as the following nonconstant rational function,
\[
 -\frac{111r^6+17710r^5-4063r^4-31036r^3-4063r^2+17710r+111}
 {192r(r-1)^2(23r^2+42r+23)}.
\]
As \(\eta\) is a complex profile scalar, \(r\) is algebraic over the complex constants and belongs to them. Algebraic independence of \(c,d\) now forces the full set of position coefficients to vanish. The two independent cubic columns fix \(\chi\) as recorded in the transcript, and the cubic of \(E H_{30}\) then imposes
\[
 81r^6-1041r^5-2425r^4+5010r^3-2425r^2-1041r+81=0 .
\]
The rank-drop factor for the two columns has no further admissible roots. These six algebraic rates are candidates from a solved normal layer. [Two positional alternatives](critical_half_four.txt), [radial equation, rate and profile functions](critical_four_rate.txt).

For \(F_0\ne0\) one necessarily has \(m=1/2,o\ne4\). Write \(h=16V-1\), giving \(16F_0=1-rh\). On the ordinary chart with both rates nonzero the radial right-hand side would enter at order \(A\), where the regular graph has zero coefficient. Hence \(K_0=0\). Here all physical cubic calculations must impose \(T=(4-o)A^2/F\) with the full displaced \(F\). Freezing it at its residue can change the equations. On the two nonradial position alternatives the resulting cubic equations are affine linear in the two profile combinations \(o,\chi\). On the open set of the displayed nonzero two-column minor they have rank two and every augmented three-row minor vanishes identically. Thus the nonradial cubics determine these two combinations as functions of \(r,h\); their apparent multiplicity by itself gives no frontier count. The two ordinary normal factors here are \(3hr-h-r-1\) and \(4hr+h+r\). Vanishing rates and either singular factor need separate charts. [Physical half-wall graph](halfwall.py), [exact profile minors off their vanishing loci](half_rates.txt).

The six ordinary half-wall rates all fail the next transverse layer. Use three local variables \(r-r_0,\tau-\tau_0,A\), with \(\tau_0\) given by the ordinary eliminant. The radial row divided by \(A^2\) and the nonradial rows divided by \(A^3\), including \(E H_{30}\), have zero constant terms at the constrained profile. Compute their first three columns in the full physical weight-four field. Differentiate in \(r,\tau\) before imposing the profile constraints. The sextic is coprime to the numerator of \(\chi\), so \(\beta\) is invertible at every root and \(m_{GGG}\) can be eliminated. Reducing after every multiplication in \(\mathbb Q[r]/(Q_6)\) keeps both the profile polynomials and all six roots. At the position point \((2,3)\) the radial and \(H_{41}\) rows give a rate/time pivot invertible on every root. Four remaining distinct minors, stripped of invertible factors, and \(Q_6\) generate the unit ideal over \(\mathbb Q\). The only profile variables in those minors are \(\beta,h_F,h_{FF},\ell_{GG},m_{FGG},\omega_G\). A rank drop over the actual independent positions would imply a rank drop at this rational point at the same fixed complex profile. Thus the three columns have full rank. The least nonzero order of \(r-r_0,\tau-\tau_0,A\) contradicts the corresponding residue equations. At \(F_0=0\) only \(r=1\) now lies outside all of these exclusions. [Full physical fourth-order certificate](critical_half_fast_review.txt), [quotient arithmetic and guard checks](critical_half_fast.py).

In fact both rates are complex scalars on the **entire ordinary two-rate chart at \(F_0\ne0\)**. Eliminate \(\eta\) between the quadratic radial equation and the cubic of its physical derivative. After removing only the ordinary guards, the resulting \(R(r,h,o)\) has degree \((5,5,2)\) and 91 terms. Both position alternatives require the same two rational functions for \(o,\chi\) on the open profile minor. Substitution for \(o\) in \(R\), followed by removing only factors in the chart guards or that denominator, leaves one factor \(P(r,h)\) over \(\mathbb Q\), of degree 13 in each rate and multiplicity one. For the rational profile functions \(N/D\), the numerator of their derivative along the curve,
\[
 P_r(N_hD-ND_h)-P_h(N_rD-ND_r),
\]
is nonzero modulo \(P\), for both \(o\) and \(\chi\). As all polynomials are rational, this excludes constancy on each absolute component of \(P\). A fixed complex profile therefore has only finitely many rate pairs on this open chart. The separate elemental check at \((r,h)=(2,3)\) gives \(o=68363/14492\) and \(R=-266500693257120/13126129\) for either cubic alternative. [Radial polynomial](half_radial_quick_review.txt), [factorization and directional derivatives](half_rate_curve_review.txt), [second raw tables](half_rate_curve_lane.txt).

The only extra factor in the chosen cubic profile minor after the ordinary guards is a rational polynomial \(\Phi(r,h)\) of bidegree \((4,4)\). Here the regular radial eliminant \(R\) continues to hold independently of that minor. Compute \(J=\Phi_rR_h-\Phi_hR_r\) and eliminate \(o\) between \(R,J\). The resulting bivariate polynomial has degree \((25,25)\) and gcd one with \(\Phi\). A component of \(\Phi\) with fixed \(o\) on which \(R\) vanished identically would also annihilate \(J\) and their resultant. Thus only finitely many rates are possible at any fixed profile on the profile minor as well. In particular the diagonal position alternative is excluded at every ordinary rate, since now \(c,d\) are independent over the complex field containing the rates. These are necessary rate loci. Existence of a finite-order lift beyond the layer imposing the radial condition is open. [Minor and exact resultant test](half_minor_exception.txt).

## The equal-rate singularity

At \(r=1,F_0=0\), the two residue velocities are \(1/8\). Eliminate the first normal with \(W_{30}\). The only independent remaining linear equation is the regular radial term \(-t/6\). On the physical \(F=0,K_0=0\) chart suppose \(t/A^2, (r-1)/A, z/A\) are bounded, where \(z=t^2D^2c\). This includes the corresponding bounded-rate displacements for every \(m\ge1/2\) with these profiles. Set \(Z=z/A\). At order \(A^2\) the rows \(W_{31},H_{30}\) have a unit two-column minor in \((r-1)/A,t/A^2\). Their leading values are
\[
 128cZ-136c/5-24d/5+512Zh_F\omega_G/5+
 64\beta(\omega_G^2+\ell_{GG})/5-64h_F\omega_G/5,
 \qquad -24\eta-403/4 .
\]
Keep \(Z,c,d\) free while lifting both normals. At the following order the \(H_{41},H_{42}\) numerators, up to units, become \(c(M-3585)\pm d(M-3525)\), with the same scalar expression
\[
 M=3072Z\eta+12640Z+256\chi-864\eta.
\]
They are incompatible since \(c,d\) are units. Thus bounded displacements in this equal-rate chart are excluded uniformly, including either ordering of further corrections to the normalized displacements. [Raw linear and quadratic equations](critical_equal_review.txt), [third-order normal graph](critical_equal_bounded_review.txt), [second input](critical_equal_bounded_lane.txt).

There is a further obstruction when the displacements exceed \(A\). Continue on \(F=0,K_0=0,t=O(A^2)\), write \(v=r-1\), and solve only \(W_{30}\) for the normal displacement of \(V\); its derivative is a unit. For a bookkeeping scale \(s\) put \(z=sZ,v=sR,A=s^2X,t=s^4\theta\). The \(s^3\) initial form of \(W_{31}\) is, up to a unit,
\[
 \Gamma=8Z(R-128cZ)^2+[5(R-128cZ)-512h_F\omega_G Z]X .
\]
The combination \(J=E H_{30}+W_{31}/3\) vanishes through weight three, and its **entire** weight-four term is \(-64XZ^2/3\), for arbitrary \(R,Z,X,\theta\) and profiles. Both raw engines give these polynomials. [Raw weighted forms](critical_equal_angular_review.txt), [exact row combination](critical_equal_project_review.txt), [second raw input](critical_equal_project_lane.txt).

Let \(s\) have the lesser valuation of \(z,v\). The bounded chart disposed of \(s=O(A)\). If \(s\) exceeds \(A\) but \(s^2=o(A)\), the \(A\)-linear part of \(\Gamma\) forces \(z/s\) to be a unit. In this regime the next terms in \(J\) are \(o(As^2)\). Indeed a pure term in \(v,z\) has degree at least five, a term linear in \(A\) after the displayed term has at least three position-normal factors, and the terms in \(A^2,t\) require at least one such factor or a further \(A\). Their respective bounds \(s^5,As^3,A^2s,A^3\) suffice. This contradicts \(J=0\). When \(A/s^2\) is a unit, the two initial forms immediately contradict each other: the second requires \(Z=0\), and the first then requires \(R=0\).

If \(A=o(s^2)\), the two remaining leading roots satisfy \(Z=0\) or \(R=128cZ\). The first is simple, and it too is excluded uniformly. Take \(s=v\), \(\kappa=A/s^2\), and \(\tau=t/A^2\). The scaled \(W_{31}/s^3\) graph for \(Z=z/s\) is regular in \(s,\kappa\) at \(Z=0\) for all bounded \(\tau\). It has \(Z(s,0)=0\), from the exact affine base, and \(Z_\kappa(0,0)=-5/8\), from \(\Gamma\). On this graph \(J/s^4\) is regular as well. On the dense ordinary locus \(s\ne0\) the physical W graph gives zero coefficients in \(J\) through \(A^2\), identically in the rate, profile and \(\tau\). Therefore \(\kappa^3\) divides \(J/s^4\) in the regular scaled graph also at \(s=0\). Its quotient has constant term \(-(64/3)(5/8)^2=-25/3\), by the full fourth-weight identity. This excludes all these simple-root valuations, irrespective of the relative orders of \(s\) and \(\kappa\). [Dense-chart identity](critical_equal_dense_review.txt), [unit weighted coefficient](critical_equal_project_review.txt).

On the remaining double direction one can take \(s=z\), with \((r-1)/z\to128c\). The fourth-weight identity also gives \(A=O(z^3)\), since the competing pure terms are of fifth order and the mixed higher terms are smaller than \(Az^2\) when \(z^3=o(A)\).

Two further orders identify the double direction. Write \(u=(r-1)-128cz=o(z)\). At \(A=t=0,u=0\) the fourth pure coefficient of \(W_{31}\) and the fifth pure coefficient of \(J\) vanish. The first identity and the cubic \(\Gamma\) give
\[
 z u^2=O(Az+z^3u+z^5),\qquad
 u=O(\max(\sqrt A,z^2)),
\]
where the maximum denotes the larger magnitude in valuation. The prior bound \(A=O(z^3)\) controls the other terms. The second identity gives
\[
 J=-64Az^2/3+O(z^4u+z^6+Az^3+A^2z+A^3).
\]
If \(z^4=o(A)\) these bounds contradict \(J=0\). Hence \(A=O(z^4)\) and \(u=O(z^2)\). Now set \(X=A/z^4\) and \(Y=u/z^2\). Up through order seven of \(z\), the omitted time has higher valuation. The fifth-order \(W_{31}\) initial form is a unit times
\[
 (Y+8192c^2)^2-64Xh_F\omega_G .
\]
The sixth-order coefficient of the row combination \(J\) is a unit times \(X\). Consequently \(A=o(z^4)\) and \(Y\to-8192c^2\). These computations keep the two normalized displacements indeterminate before specialization. [Fifth-order pure coefficients](critical_equal_deep_review.txt), [shifted normal coefficients](critical_equal_double_review.txt), [second raw input](critical_equal_double_lane.txt).

This last repeated root has an exact base at \(A=t=0\). For an arbitrary constant \(k\), set \(c'=1/8+kc,\ d'=1/8-kd\). Then \(z=k(1/8+kc)\) and \(r^2=1+256cz\). Substituting its full ordinary jets annihilates all thirteen static rows in both raw generators, with the removed radial Laurent term zero at \(K_0=0\). This identifies the branch approaching the equal-rate locus when \(A=o(z^4)\). Its perturbation by the nonzero physical centre remains open. [Exact base](equal_base_review.txt), [second input](equal_base_lane.txt).
