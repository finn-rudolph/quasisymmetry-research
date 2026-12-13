# Counting material derivatives gives $C^9$

**CLAIM, internally checked.** In the [finite angular setting](../X165/REVIEW.md#scope-and-evidence), assume a circular magnetic core and zero transverse Hessian of the canonical primitive. **$B$ and the regular punctured label of class $C^9$ suffice for $K=R$ near the core.** This note replaces the derivative ledger of [the sixth-degree proof](six.md). It uses the same estimates with $m=6$, the same powers and the same two transverse degrees. It also suffices on the entire adjacent regular interval with $A\ne0$ by [X165 §3](../X165/rotation.md#3-regular-continuation-for-ane0).

The trace gain here is the one used at lower order in [M184 §§3.1–3.2](../M184/result.md#31-two-regularity-gains), [review §3](../M184/REVIEW.md#L82). I spell out its use with the two additional angular derivative losses below. The saving comes from forming the pressure rows by magnetic differentiation **before** prolonging in the transverse plane. We justify the enhanced spatial regularity of their coefficients, including a trace at the endpoint. The differentiated equations are identities between classical functions at the orders used. We only require derivatives at points of the punctured tube to be bounded uniformly where the proof uses such bounds.

## 1. Core and angular estimates at the endpoint

We have $B,p\in C^9$, $K,A\in C^7$ through the core and $C^8$ off it, $\Psi\in C^8$ through the core, by [X165 fields §§1–2](../X165/fields.md). As in the main proof work with dense nonzero speed. The finite induction [X154 (80)–(83)](../X154/circle.md) gives agreement of $K$ with the core rotation $R$ through degree five already. We need it through seven.

Here are details for those last two homogeneous degrees. Use the original cylindrical frame of $R$, radial offset $x=\rho-1$, height $y$, longitude $\phi$, distance $r_\perp$ and $W_0=K-R=(u_0,b_0,z_0)$ in physical components. The two meridional direction ratios of $B$ are $O(r_\perp^3)$ by the agreement through two, the squeeze and the opposite-ray argument for $\Psi$. The scalar defect $n_0$ of (80) is $O(d^2)$ where $d=|\nabla\Psi|$. Indeed by [the first recurrence in X154 flat orbit](../X154/flat_orbit.md#conventions-and-defect), using only bounded derivatives through two, its orbit norms satisfy $a_0\le C d a_1$ and $a_1\le C(d a_2+a_0)$ after absorption. Thus $n_0\,d\Psi=O(r_\perp^9)$.

Suppose $W_0$ starts in degree $j=6$ or 7. The right sides $T_1,T_2$ in (81) are $O(r_\perp^{j+2})$. The azimuthal row gives $u_0+\partial_\phi b_0=O(r_\perp^{j+1})$ since each mixed strain is multiplied by a direction ratio. The degree $j-1$ meridional rows first give $(b_0)_j=0$. The degree $j$ azimuthal row then gives $(u_0)_j=0$ even in distributions in $\phi$. The divergence gives $(z_0)_j=f(\phi)x^j$. The degree $j-1$ crossed equation (82) gives $f'=0$ distributionally. To read it, rescale $x,y$ by $\epsilon$, divide the equation by $\epsilon^{j-1}$, and pass each angular derivative onto the test function. The right side vanishes since a transverse derivative costs at most $\epsilon^{-1}$ in these rescaled distributions. The vertical return over one period now kills the constant $f$, since the initial transverse point changes by only $O(r_\perp^j)$ in bounded time. This proves the two steps with only $C^7$ regularity of $K$.

Also $[R,B]=[B,W_0]$ vanishes through seven. At the last degree, the angular derivative of $W_0=o(r_\perp^7)$ still has this order in distributions, and the meridional derivatives cost at most one power and multiply $O(r_\perp^3)$. The bracket on the left is $C^8$, so its degree-seven coefficient vanishes classically. This supplies the core convergence used for $M_7$ in [orbit.md](orbit.md).

For the angular and period estimates one coefficient simplification is useful. With $\mathbf J=\operatorname{curl}B$, Cartan's identity gives
$$
 \mathcal L_K B^\flat=dA+(\mathbf J\times K)^\flat,
 \qquad A\operatorname{div}U=K\cdot V-(\mathbf J\times K)\cdot U .
 \tag{N1}
$$
Thus the zero-order divergence uses no derivative of $K$. Its coefficients are $C^7$ through the core. In particular (O3) at order seven uses only seven derivatives of the flow and of these coefficients. In (O4) the extra initial $B$ derivative has already been replaced by $V+(\nabla B)W$ before the seven ordinary derivatives. That expression is $C^7$. The first-derivative strain kernel is within the available orders.

## 2. Magnetic differentiation and the trace

Use $C=\nabla H=DB$ for a vector in this section. All finitely many material derivatives $D^j B$ needed below are locally $C^{8,\alpha}$ for any fixed $0<\alpha<1$. To see this, take the coefficients $a_1=B$, $a_j=D^{j-1}B/j!$ of [X165's magnetic-time induction](../X165/disk_regularity.md#1-magnetic-time-for-c1alpha-0alpha1). That argument supplies the coefficients and their divergence and curl identities in distributions. Both right sides for $a_j$, $j>1$, are polynomials in $\nabla a_i$ for $i<j$. Start with $B\in C^{8,\alpha}_{\rm loc}$. By induction the right sides belong to $C^{7,\alpha}_{\rm loc}$. The same interior div–curl estimate applied to spatial derivatives through seven on successively smaller balls gives $a_j\in C^{8,\alpha}_{\rm loc}$. Equivalently one bootstraps one spatial derivative at a time, using mollification to justify each step as in [X165 fields §5](../X165/fields.md#5-a-simple-ambient-regularity-substitute). There is no need for an analytic bound in these stronger norms. Work on a fixed smaller tube by compactness.

It follows by $[D,\partial_i]=-(\partial_i B)\cdot\nabla$ that $D^j M\in C^7$ for $M=\nabla B$, and $D^j\nabla^2 B\in C^6$ for each required $j$. The fields $C,DC,D^2 C$ are $C^8$. Set
$$
       H_i=D^i H,\qquad G_i=\nabla H_i .
$$
Then $G_1=DC+M^\top C$ is $C^8$ (here $M$ itself is $C^8$), and $G_2=DG_1+M^\top G_1$ is $C^7$. We need
$$
                          \Delta G_2\in C^6.                 \tag{N2}
$$
It would lose a derivative to count $G_2$ alone. Write
$$
 L f=[\Delta,D]f=2 M:\nabla^2 f+(\Delta B)\cdot\nabla f,
 \qquad \Delta H=\operatorname{tr}(M^2)
$$
where $L$ here is a scalar operator, applied componentwise on vectors. The trace identity follows by taking the divergence of $DB=\nabla H$. Then
$$
 \Delta H_2=D^2\Delta H+D(LH)+L H_1 .
$$
The first term is $C^7$ by the material derivatives of $M$. The last is $C^7$ by $G_1\in C^8$. In the middle term $D\nabla^2 H=D\nabla C$ is $C^7$ and
$$
                  D\Delta B=\nabla\Delta H-L B\in C^7.
$$
All other factors there are at least $C^7$. This proves (N2) after taking a gradient. In particular the use of the endpoint trace did not require $D^j B\in C^9$.

## 3. The four reduced rows

The table lists a sufficient number of **bounded spatial coefficient derivatives**, for the exact transverse equations after eliminating longitudinal slots. It counts even the coefficients of the undifferentiated variations. The right column is what degree seven followed by the crossing (S3) requires. The separate trace read at degree eight uses only the specified earlier equations.

| row | differential order | available | required |
|---|---:|---:|---:|
| (49), divergence and transport | 1 | 7 | 7 |
| (4), pressure trace on $u$ | 2 | 6 | 6 |
| (5), second trace in (51) | 2 | 6 | 6 |
| (6), giving (52) | 2 | 6 | 6 |
| (7), giving (53) | 3 | 5 | 5 |

We check this table using [X154 continuation §§1–2](../X154/continuation.md#1-the-two-variations). First ignore the plane restriction. The four transports and two divergences (49) have $C^7$ coefficients by (N1), the $C^8$ frame and the $C^8$ coefficients in the algebraic reconstruction of $U,V$ from $Z$. The latter use $\nabla F$ and $C$. For the pressure rows start with the Cartesian variables $U,V$ and the scalar $u$. To avoid confusion with the size $d$, put $u_1=Du$. The identities (3) give
$$
             u_1=G_1\cdot U+C\cdot V,\qquad
       D u_1=G_2\cdot U+2 DC\cdot V-C\cdot\nabla u .
$$

* (4) has coefficient $M$ in $T_V=\operatorname{tr}(M\nabla V)$. On applying $D$ to (4), the exact right side of $\Delta u_1-4M:\nabla^2u$ uses derivatives at most one of $u,V$. Its coefficients are products of $M,DM,\nabla M,\Delta B$. This follows by commuting $D$ through $\Delta$ and using $D\nabla V=-\nabla^2u-\nabla(MV)-(\nabla V)M$. These coefficients are $C^7$, and their first material derivatives are at least $C^6$. The expansion of $\Delta u_1$ costs two derivatives of $G_1,C$, leaving $C^6$.
* For (6) commute $D$ through $\Delta u_1$ **before** expanding $u_1$. The commutator, the differentiated right side described above, and $D(M:\nabla^2 u)$ use at worst $C^6$ coefficients even after expanding $u_1$. For example $D(M:\nabla^2 u)$ has $M:\nabla^2 u_1$ plus terms with $DM$, first or second derivatives of $B$, and derivatives of $u$ through two. In $\Delta D u_1$ the new coefficients are through two derivatives on $G_2,DC,C$. For $G_2$ the only two-derivative term is $\Delta G_2$, covered by (N2). Replace $-C\cdot\nabla\Delta u$ using (4), at cost at most one derivative of $M$. This proves the $C^6$ bound at order two.
* Applying $D$ once more costs at most one further coefficient derivative. Use (2) in the Cartesian rows for $DU,DV$, which need coefficients $M,K/A$ through at most two further derivatives, hence at least $C^5$. Eliminate $\nabla\Delta u$ by (4) as in (7). The third-order part is on $u$ alone. This gives the $C^5$ bound.

Finally the algebraic substitutions for $U,V$ have $C^8$ coefficients and use at most two derivatives of them. For the plane reduction, the four transports solve for a fixed longitudinal derivative with $C^7$ coefficients on a neighborhood. Repeated substitution into rows of order two or three uses at most one or two coefficient derivatives, respectively, exactly as needed in the table. One can first take the magnetic derivatives of the Cartesian equations classically (at most five original slots) and **then** differentiate these reduced identities. Thus the higher counts for unreduced rows in [six.md](six.md#3-count) are unnecessary. The low-order dependence of $\omega$ on background jets through four from that file remains unchanged. In particular the new spatial estimates do not replace any coefficient by nonlocal data.

## 4. Highest variation slots

The reduced identities are used through degree seven and, in (S3), once more. The fields $u=-R_*H$, $v,w$ are $C^8$ through the core. The field $z$ is $C^7$ there and $C^8$ on the punctured tube. No uniform bound on its eighth derivatives is used.

Indeed all undivided $M_j$ needed in [the descent](orbit.md) stop at $M_7$. The top trace $E_7$ uses an eighth slot only in $D E_7$ and $Y E_7$ in (O7). The former reduces by the transport of $z$ with seven slots. In the latter use $Xu+cYz$ in (49) with seven slots and the trace of $u$ in (4) with six. Their coefficients have just the bounded orders in the table. In particular the missing $X E_7$ never occurs since $g=0$. In (S3), the one-form $S$ in (A1) uses variations only through five and $dS$ through six, the amplitude is $C^2$ in the punctured tube, and the derivative is taken on the reduced identity. No eighth-order jet is used as a norm. The support selection, critical curve and continuation use the lower counts in [short.md](short.md).

This proves the $C^9$ claim given the circle.

## 5. Including the circle test at rank zero

The same $r=9$ suffices for the zero-Hessian **circle** input. This is a count within [X165 singular §1](../X165/singular.md#1-circles-at-singular-ranks), [review §7](../X165/REVIEW.md#L139). It has no bearing on the count at rank one.

Here is the finite reading. With $K,A\in C^7$ and $\Psi\in C^8$ the rank transport, opposite rays, secant bounds and linear return of [X162 geometry §3](../X162/geometry.md#3-all-ranks-and-their-exact-inputs) apply. They use the Hessian, vanishing of the cubic, the first derivatives of the averaged scalar current and strength, and the first return derivative. This gives the four third-order vanishings of $d\Psi,\nabla p,T\log |B|,T\lambda_p$ required in [X156 moments](../X156/moments.md#geometric-inputs-and-conventions), with $\lambda_p=\mathbf J\cdot B/F$. The force-free reading is [X162 §2 of the list](../X162/force_free.md#L14). A magnetic derivative preserves any of these vanishing orders through the available jets, since the transverse part of the differentiating field vanishes on the core.

In the notation of X156, $k,N,L$ use one derivative of $B$, and $x,y$ and the frame connection use at most two. The transverse derivative matrix of $T$ is used modulo order two, i.e. through its first transverse derivative. In (2) and the trace (3) there is at most one further material derivative of that matrix or of $x,y$, and the trace is differentiated once transversely in (4). This uses at most four derivatives of $B$, including three on $T\log|B|$. The constancies of the current terms in (4) use two transverse operators and one material derivative on $\lambda_p$. The two energy derivatives in (5)–(6), followed by the differentiation giving (8), use at most three additional derivatives of $x,y$ and hence at most five of $B$. The quartic in (7) uses four derivatives of $\Psi$ (five even if differentiating the transported quartic in arclength). Thus the frame identities through (8) are classical at these orders, including both subtraction constants. No unbounded transverse count is involved.

For the remaining argument the core curvature and torsion are analytic in arclength by [magnetic-time analyticity](../X165/disk_regularity.md#1-magnetic-time-for-c1alpha-0alpha1), $\lambda_p$ is constant there, and the periodic variable $m$ of X156 is obtained by integrating $2\nu y$. Consequently the **smooth one-dimensional** hypotheses of [X156 periodic rigidity](../X156/rigidity.md#1-statement) hold. This gives constant curvature and torsion, hence a circle by closure. This argument also covers a vanishing quartic. The whole zero-Hessian conclusion on the connected $A\ne0$ interval follows at $C^9$. The common sufficient core count in all ranks using the reviewed rank-one input is still $64$, and the full count allowing arbitrary pairing zeros is $520$.
