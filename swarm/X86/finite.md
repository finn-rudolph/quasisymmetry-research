# The finite-forcing half-wall

Let \(r=16U-1,\ h=16V-1,\ F_b=(1-rh)/16\). In the following graphs \(r,h\) denote the full rate coordinates, with residue specialization only after normal elimination. The physical substitution is \(n=F-F_b,\ T=(4-o)A^2/(F_b+n)\), with \(F_b\) a unit. The other normal is \(z=t^2D^2c\). We work on the generic position prime. The frozen-speed solver differentiates with its speed retained before setting \(L=1\). Its differentiated undivided rows are constraints since a change to the physical speed adds multiples of the undifferentiated constraints. [Taylor graph and raw finite-field substitution](affine_graph.py)

## The factor \(3hr-h-r-1=0\)

On this factor \(h=(r+1)/(3r-1)\). Use \(z\) as the small parameter and solve \(W_{30},W_{31}\) for \(n,A\). Their determinant there is
\[
 \frac{r(r-1)(r+1)(2r^2+11r-3)(7r^2+4r+1)}
 {131072\,c^3d^2(3r-1)^3}.
\]
The two graph functions vanish at \(z=0\) for arbitrary nearby rates. On the displayed open set \(z\) is nonzero on any solution since \(A\ne0\). Its linear coefficient in \(A(z)\) has zero residue. The coefficients of \(z,z^2\) in the nonradial rows vanish identically in the unrestricted rates on this graph. Indeed on the dense ordinary chart this follows by inverting the change of clock in X84's identities at \(1,A,T,A^2\), and the present determinant is a unit. Thus no correction to an individual rate enters the cubic residues. In \(H_{41},H_{42}\) these are respectively
\[
 \frac{48(r-1)^2}{cd(3r-1)^2(7r^2+4r+1)}
 \left(2c+(3r-1)d\right),\qquad
 \frac{48(r-1)^2}{cd(3r-1)^2(7r^2+4r+1)}
 \left(-2c+(3r-1)d\right).
\]
Their difference is a unit. This closes this open part for arbitrary \(K_0\), even for rates depending on the position constants. The excluded values of the determinant must be examined separately. The value \(r=1\) already has \(F_b=0\). [Cubic coefficients](first_cubic.txt) [Graph calculation](half_probe.py)

## Changing the normal rows on the remaining strata

Here assume \(K_0=0\). Put \(J=(3D_eH_{30}+W_{31})/A\). It is a regular equation of the physical chart because its numerator vanishes identically at \(T=A=0\) by the static jet identity and \(T=(4-o)A^2/F\). At \(U=0\) the determinant of \(H_{30},J\) in \(n,z\) is \(h(h+1)/(192c^2d)\). At \(V=0\) it is \(-r(r+1)/(192c^2d)\). The first normal displacements on either graph are the same as on the ordinary \(W\) graph because on the dense ordinary locus both new rows vanish through order \(A\) there. Their formulas have only \(3hr-h-r-1\) as a rate denominator. In particular the first acceleration coefficient is
\[
 z_1=-\frac{hr^2-16hr+7h-3r^2-8r+19}{32(3hr-h-r-1)} .
\]
The coefficient of \(t^2D^2d\) is its rate interchange \(w_1=z_1(h,r)\). On \(4hr+h+r=0\) use \(W_{30},H_{30}\) instead. The position-dependent factor in their determinant is \(ch+dr\). If it vanished with nonzero rates, \(d/c\) would be a differential constant, giving \(d/c=V/U\). Then \(h(r+1)+r(h+1)=-2hr\ne0\) on this chart. [Normal minors](divided_review.txt) [First increments](transverse_coeff.txt)

There are angular equations on these graphs which allow arbitrary higher rate corrections. Let \(D_2=4hr+h+r\). Write \(a_i,b_i\) for the rational functions expressing the static \((n,z)\) linear part of row \(i\) as \(a_i W_{30}+b_i W_{31}\) at unrestricted rates. For the six nonradial rows \(i=H_{41},H_{42},D_eW_{30},D_eW_{31},D_eH_{41},D_eH_{42}\) the only denominators are position monomials. For \(H_{30}\) an additional factor is \(D_2\). [All covectors](covectors.txt)

On any of the preceding unit graphs the normalized expressions
\[
 P_H=D_2(H_{30}-a_H W_{30}-b_H W_{31})/A^2,\qquad
 P_i=(H_i-a_i W_{30}-b_i W_{31})/A^3
\]
are regular in the two **full** rates and \(A\). For \(P_H\) this follows from the common first displacement and the unrestricted first-row identities. For \(P_i\) the coefficient in degree two is independent of the second normal displacements by construction. Evaluating with the common first displacements on the dense ordinary \(W\) graph gives zero identically, hence also on the new graph. The leading coefficient of \(P_H\), \(f(r,h)\), is position-independent. If \(P_H=f+A g+\cdots\), its derivative on an actual solution, divided by \(A\), therefore gives a further angular equation
\[
 16(z_1-2U) f_r+16(w_1-2V) f_h+(U\partial_c+V\partial_d)g=0.
\]
The two \(-2U,-2V\) terms account for differentiating the physical speed \(e=t\). This argument differentiates a consequence regular on the chosen graph and takes higher rate corrections into account. [Construction](angular.py)

At \(U=0,\ h\ne0,-1\) the polynomial from \(P_H\) has constant term \(9\) as a polynomial in \(h\) for every fixed \(o,\eta\), with \(\eta=\ell_{FF}+h_F(\omega_G^2+\ell_{GG})\). Thus \(h\) belongs to the complex scalars, and independent \(c,d\) force every angular position coefficient to vanish. With the additional profile scalar \(\chi=\beta(\omega_G^3+3\omega_G\ell_{GG}+m_{GGG})\), the saturated angular ideal has a degree-ten univariate polynomial in \(h\) and fixes \(o,\eta,\chi\) over it. [Angular equations](zero_angular.txt) [Exact lexicographic basis](zero_lex.txt)

On the second normal factor, \(P_H\) similarly gives a nonconstant rational function for \(o\) in \(r\). Its leading and constant coefficient ratios differ, so it is a nonzero polynomial for every fixed profile. The entire coefficient equations are again necessary. [Angular equations](second_angular.txt)

At the rate pairs \((r,h)=(-1,0),(0,-1)\), \(W_{30},J\) give unit pivots in \(n,A\) with \(z\) as clock. Subtract the unrestricted linear covectors from \(H_{30}\). Both its static linear term and its first \(A\) term then vanish identically at nearby rates. On the two graphs the first quadratic \(z\) coefficients are \(-16/3,-64/3\). This rules out both points. At the intersection \(7r^2+4r+1=0\) of the two normal factors, use the \(W_{30},H_{30}\) pivot in \(n,A\). The coefficient of \(z\) in the resulting \(W_{31}\) vanishes identically in unrestricted rates, by the generic first-displacement identities. The coefficient of \(z^2\) on the intersection is
\[
 -8(r-1)^2/[(3r-1)^2(ch+dr)] .
\]
The position factor is nonzero, since \(r,h\) here are fixed nonzero algebraic numbers and \(c,d\) are independent. Both intersections are excluded at \(K_0=0\). [Alternative pivot calculations](first_points_review.txt)

## Spatial degree in a transverse rank test

At a fixed complex rate pair, rank failure over the actual positions implies that every minor vanishes identically in \(c,d\), also in its highest homogeneous part. To extract the latter, scale \((c,d,A,T,z)\) by \((s,s,s^{-1},s^{-2},s^{-1})\) and leave \(n,U,V\) invariant. A scaled position jet of index \(j\) has degree \(1-j\). In each of \(C_3,W_{11},H_{30},W_{30},W_{31},H_{41},H_{42}\) with \(K_0=0\), every term has degree at most \(2-j_0\), where \(j_0\) is its normalization order in \(e\). The terms of exactly that degree involve only \(o,\eta,\chi\), by direct expansion of the individual raw terms. The highest-degree field has the same static pivots in the two solving rows and in the normal graph. Consequently taking this homogeneous part commutes order by order with solving the graph, with \(T=(4-o)A^2/F\), and with the frozen differentiation used here. The three columns of the transverse matrix are the two rate differentials and the next \(A\) coefficient. For a row of spatial degree \(d_i\) after normalization the first two have degree at most \(d_i\), and the third has degree at most \(d_i+1\). Hence the determinant in the homogeneous system is the coefficient of degree \(\sum d_i+1\) in the full determinant. A nonzero homogeneous minor suffices at every choice of the omitted profile parameters. [Degree and profile audit](spatial_review.txt) [Homogeneous field](spatial.py)

At \(U=0\), take \(c=2,d=3\) in that homogeneous system. The determinant for \(P_H,P_{41},P_{42}\) is a unit in the rational quotient by the degree-ten angular polynomial. It follows that the actual linear equations in \(r-r_0,h-h_0,A\) have rank three at the independent positions. Their smallest valuation cannot cancel. A separate computation at \(V=0\) gives the same rate polynomial and rank result with its own profile values. The substitution using the first orientation's profile coefficients fails the cubic \(H_{41}\) check on reflection. The angular elimination and subsequent test here use the directly computed coefficients in each orientation. Together with the two points above, this excludes \(U=0\) and \(V=0\) throughout the stated finite-forcing problem. [Reflected angular equations](reflected_angular.txt) [Reflected ideal](reflected_lex.txt) [First rank test](zero_transverse_review.txt) [Reflected rank test](zero_transverse_reflected_review.txt) [Exact quotient algorithm](level4.py)

For \(4hr+h+r=0\) with \(r\ne0\), remove the zero-velocity cases, the first-factor intersection, and \(F_b=0\), already accounted for. The remaining angular equations determine \(o,\eta,\chi\) as rational functions of \(r\). Their remaining denominators can vanish only on \(39r^2+356r+89=0\) or \(13r^4+32r^3+24r^2+8r+1=0\), where the augmented angular ideal is the unit ideal over \(\mathbb Q\). On the rational curve compute all three transverse columns over \(\mathbb Q(r)\). In each position test retain also the zero of its specialized \(W_{30},H_{30}\) determinant, preventing a cancellation of a position denominator from discarding an exceptional rate. At \((2,3)\), the minors from \(P_H,P_{41},P_{42}\) and \(P_H,P_{41},P_{D H_{41}}\) leave only this position-pivot root, of degree one. At \((3,5)\) the first triple excludes it. Hence the full linear map has rank three at the actual generic positions for every permitted rate on this curve. [Angular parametrization](second_params.txt) [Pole check](second_param_poles.txt) [Transverse gcds](second_transverse_review.txt)

## Exceptional fibre on the first factor

Let \(g=3hr-h-r-1,\ p(r)=2r^2+11r-3\) and let \(x\) be either root of \(p\). Here \(r\) has residue \(x\), \(g\) has positive valuation and \(D_2\) is a unit. The \(W_{30}\) derivative in \(n\) is a unit at the generic positions. Subtract the two unrestricted static normal covectors from \(H_{30}\), so its full degree-one part in \(n,z,A\) vanishes. Its static quadratic coefficient on the \(W_{30}\) graph at \(g=0\) is
\[
 \frac{64(r-1)^2}{3(3r-1)(7r^2+4r+1)}.
\]
Indeed this follows on the dense part of \(g=0\) from the \(W_{31}\) solve in the \(z\)-clock, where \(A_1=0\). The covector correction and the one-row graph have no pole at \(p=0\). Thus \(z=O(A)\), since otherwise the \(z^2\) coefficient gives a contradiction, and \(n=O(A)\) follows from \(W_{30}\). [Radial quadratic before cancellation](first_factor.txt)

Set \(Z=z/A,\ N=n/A\). On division by \(A\), \(W_{30},W_{31}\) solve regularly for \(N,r\) using \(g,Z,A\) as coordinates. Indeed \(W_{30}/A\) has a unit \(N\)-pivot and the remaining first-displacement equation is a unit times
\[
 32g(3r-1)Z-4(r-1)p(r)+g(r^2-16r+7)=0.
\]
To see the unit, the generic coefficient of \(Z\) is the determinant in \(n,z\) divided by the \(W_{30}\) pivot, with exactly one factor \(g\). The other factors are units here. At \(g=A=0\) the \(r\)-pivot is nonzero by simplicity of \(p\). On this graph the \(A^2\) radial and \(A^3\) nonradial leading coefficients extend from the ordinary chart by density. To obtain them at a fixed \(Z\), take \(r=x+gw,\ h=(1+r+g)/(3r-1)\) in those coefficients and pass to \(g=0\). This gives a coordinate \(w\) affinely equivalent to \(Z\), with nonzero slope independent of the positions. It is an auxiliary coordinate on the exceptional fibre. The calculation permits every relative order of the physical \(g,A\).

The limiting \(A^2\) radial coefficient is a scalar quadratic in \(w\) with nonzero quadratic coefficient at both roots of \(p\). The unrestricted radial coefficient is position-independent and depends on the full profiles only through \(o,\eta\), as in X84's ordinary radial calculation. Thus \(w\) is a complex scalar as well. Setting all position coefficients of the leading homogeneous cubics to zero gives a degree-eight polynomial in \(w\) expressing \(x,o,\eta,\chi\) over it. [Exceptional limits](first_exceptional_review.txt) [Saturated lexicographic basis](first_exceptional_lex.txt)

For the full transverse layer set \(g=\delta_g A,\ Z=Z_0+\delta_Z A\) in the homogeneous field, retaining the previous scalar profiles. Solve \(W_{30}/A,W_{31}/A\) successively in \(N,r\) through the required orders. Subtract the unshifted column from the shifts \((1,0),(0,1)\) to obtain the two differentials in \(g,Z\). The unshifted column is the differential in \(A\). This computes all three columns before imposing any order between the true displacements. At \(c=2,d=3\) the three rows \(H_{30}/A^2,D_eH_{30}/A^3,H_{41}/A^3\) have determinant coprime to the entire degree-eight polynomial. The homogeneous argument therefore gives rank three in the actual positions and excludes the exceptional fibre. This completes \(3hr-h-r-1=0\) under the finite-forcing hypothesis \(K_0=0\). [Quotient and transverse computation](blowup4.py) [Exact rank test](first_exceptional_transverse.txt)

## The origin of the second factor

At \(r=h=0\) solve \(H_{30}=0\) for \(n\), with pivot \(1/(192cd)\). Put \(\widehat H_i=H_i-a_i W_{30}-b_i W_{31}\) for \(i=41,42\), using the unrestricted smooth covectors listed above. Their full degree-one terms in \(n,z,A\) vanish at every nearby rate, by the ordinary first-displacement identities. On the radial graph both start in \((z,A)^2\). At the origin their quadratics, written with \(Z=z/A\) and \(S=32Z-19\), are
\[
 \widehat H_{41}:\quad -A^2\,\frac{S(c+d)}{2048c^2d},\qquad
 \widehat H_{42}:\quad A^2\,\frac{S(Sd+4c-4d)}{8192c^2d}.
\]
These are homogeneous polynomials in \(z,A\), so they first apply also for an unbounded ratio. The unit \(z^2\) coefficient in the second equation gives \(z=O(A)\), and the first then gives \(\bar Z=19/32\). [Quadratic calculation](origin_chart.py) [Additional projected rows](origin_quadratic_ideal.txt)

Now \(H_{30}/A,\widehat H_{41}/A^2\) solve for \(N=n/A,Z\) as regular functions of the two unrestricted rates and \(A\). The second pivot after radial elimination is \(-(c+d)/(64c^2d)\). At \(A=0\) the standard first normal displacement is the solution for all nearby rates, by the unrestricted ordinary identities and the unit pivots. Hence \(W_{30}/A^2,J/A^2,\widehat H_{42}/A^3\) are regular on this graph. For the last assertion the quadratic in \(\widehat H_{42}\) only uses the first normal displacement, since its linear part vanishes identically. For the divided row \(J=(3D_eH_{30}+W_{31})/A\) the vanishing of its first coefficient on that displacement also follows directly from the unrestricted calculation. [First-displacement check](origin_symbols.py)

At the origin the position coefficients of these three regular equations include
\[
 48\eta+46o+45=0,\qquad
 192\eta-384o^2+5696o-15259=0,\qquad
 5376\eta+5214o+3733=0 .
\]
The first and third force \(62o=1307\). The second and first require \(384o^2-5512o+15439=0\), incompatible with that rational value. Since \(c,d\) have independent residues, all three equations are necessary. This excludes the origin and completes the second normal factor. [Angular rows](origin_angular.txt) [Lane table](origin_angular_lane.txt) [Exact elimination](origin_lex.txt)
