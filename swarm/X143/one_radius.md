# One selected radius with an infinite transverse series

**CLAIM for review.** Fix $R>0$ and an integer $K\ge1$. Take the recursion and column convention of [calculation.md](calculation.md), with the given $X_0,X_1$ and input sectors $|k|\le K$ at **all** transverse degrees. Omit the positive-sign $k=-2(N+1)$ column and its conjugate, the first-order harmonic relabelings in [germs.md](germs.md). This omits nothing at $K=4$.

There exist $\epsilon_*,s_*>0$, depending on $K,R$, such that for
\[
 \sum_{N\ge2} R^N \sum_{k,\pm}|c_{N,k,\pm}|\le\epsilon_*,
 \qquad 0<s<s_* ,
\]
QS of the single pressure level $-2s^2$ implies **all input sectors except zero vanish**. In particular the field is axisymmetric. Reality of the inputs is understood. The constants are existential. The smallness and radius bounds are simultaneous, so even data depending on the selected radius are included. Nonlinear products are allowed to generate sectors beyond $K$.

The companion [analytic estimate](analytic.md) proves convergence, nesting, and the nonlinear estimate (A) used below. The main issue here is injectivity with a tail bound. The estimate comes from an interior divergence and curl system on a disk, followed by a weighted shift on the boundary. A derivative growing like the transverse degree enters that shift. Treating it as a small bounded perturbation of the diagonal would fail.

## 1. The linear problem on the disk

Fix the sector-zero inputs as background and vary the rest. The small test pressure is $p_0(r)$ where $r$ is the radius of the **background** circle. We have $s=r+O(r^3)$ uniformly. The linear test separates by sector $k\ne0$. Write $\lambda=-k/2$, taking $k<0$ by conjugacy, so $\lambda>0$. Use the scaled rotating variables
\[
 x=(x_1,x_2)=a/r=\rho(\cos\beta,\sin\beta),\qquad
 \beta=\alpha+2t,\qquad \rho\le1 .
\]
Drop the common $e^{ikt}$ in perturbations. Denote the background frame position and magnetic field by $U,b$, the variations of position and pressure by $V,P$. The domain is the unit disk. Write
\[
 D=2\partial_\beta+ik,\qquad
 T=D+K_0,\qquad K_0(v_1,v_\phi,v_2)=(-v_\phi,v_1,0),\qquad
 M=ik+K_0 .
\]
Thus the field variation is $TV$. On the background use $T_b=2\partial_\beta+K_0$, $b=T_b U$. Write $\Pi$ for the projection to angular frequency $\lambda$ (zero for nonintegral $\lambda$), $Q=I-\Pi$, and $D^{-1}$ for the inverse on $Q$ and zero on $\Pi$. We have
\[
 U=e_R+r U_1+O(r^2),\quad U_1=(x_1,-x_2,x_2),\quad
 V(0)=dV(0)=0,\quad P=\Pi P .
\]
The background bounds hold in every fixed differentiability order by [analytic.md](analytic.md). Here $e_R,e_\phi$ denote constant basis components in the rotating frame. Throughout $d$ and the planar differential operators refer to $x$.

The chosen recursion sets $\Pi V_\phi=0$ and $\Pi\operatorname{curl} V_\perp=0$, $V_\perp=(V_1,V_2)$. Indeed the tangential primitive and the preliminary curl have zero time mean, and the pressure adjustment of the curl is a rotating derivative of a time mean. These facts also hold after linearization. The imposed harmonic gauge in the claim will be used only at one low mode per integral $\lambda$.

Use an integer $p>K+10$, and put $b_*=p-1/2$. Write $V_q=\|V\|_{H^q(\mathbb D)}$, $E=\|S'(0)_k\|_{H^{b_*}(\partial\mathbb D)}$ after pulling out $e^{ikt}$, and
\[
 W_*=V_p+r V_{p+1}.
\]
The use of $p$ as a Sobolev index below is separate from pressure $p_0,P$. All constants can depend on $p,K,R$. We will prove
\[
 \sqrt r\,W_*\le C E,\qquad
 |r^2 c_{2,k,\pm}|+r^{-1}|r^\lambda c_{\lambda,k,+}|
 \le C(E+r W_*) . \tag{1}
\]
Absent indices in the second term (including nonintegral $\lambda$ or $\lambda<2$) are zero. This extra low-mode bound will be useful because the pressure contour amplifies time averages.

## 2. Interior reduction with one derivative to spare

Put
\[
 G=D V_\phi+2V_1+P,\qquad
 j=\operatorname{div}V_\perp,\qquad
 c=\operatorname{curl}V_\perp+\tfrac12\partial_2P .
\]
The symbol $c$ without indices in this section denotes a scalar defect. For $q=p,p+1$,
\[
 \|\Pi G\|_{H^q}+\|D^{-1}G\|_{H^q}
 +\|j\|_{H^{q-1}}+\|c\|_{H^{q-1}}\le C r V_q . \tag{2}
\]
We give details since losing a derivative here would change the boundary conclusion.

Linearize the determinant and multiply by $r$. It is the sum of the determinants with columns $(\partial_1 U/r,b,\partial_2 U/r)$ and exactly one column replaced, respectively by $\partial_1 V,rTV,\partial_2 V$. The sum vanishes. Its leading part is $j$, the rest costs $O(r V_q)$ in $H^{q-1}$. The force equation gives exactly
\[
 dG=(T^2 V)\cdot dU+(T_b^2 U+e_R)\cdot dV
        -(TV)\cdot db-(b-e_\phi)\cdot d(TV). \tag{3}
\]
For forms use $D$ with the Lie derivative along $2\partial_\beta$ in place of $2\partial_\beta$. It commutes with exterior differentiation. With $R_\theta$ planar rotation, the formulas
\[
 \Pi f=\frac1{2\pi}\int_0^{2\pi} e^{ik\tau}R_{2\tau}^*f\,d\tau,\qquad
 D^{-1}f=\frac1{2\pi}\int_0^{2\pi}(\tau-\pi)e^{ik\tau}R_{2\tau}^*f\,d\tau
\]
work for scalars and forms, as is seen by integrating by parts. They commute with $d$ and are bounded in every integer Sobolev order by uniform boundedness of rotation pullback. The right side of (3) has form $D L_1+L_2$ with $\|L_i\|_{H^{q-1}}\le Cr V_q$. For the two terms containing second derivatives, move the outer $D$ in $T^2 V$ or in $d(DV)$ onto the whole product. Derivatives hitting the smooth factors still carry $r$. This proves the bounds on $d\Pi G,dD^{-1}G$. Both potentials vanish at the origin, so the scalar bounds follow by Poincaré and point evaluation in these orders.

For the curl equation, linearize $W$ of [calculation.md](calculation.md) and multiply by $r$. Before projection this is the coefficient of $dx_1\wedge dx_2$ in
\[
 dV\cdot{\wedge}\,d(b/r)+d(U/r)\cdot{\wedge}\,d(TV)
\]
where the wedge products are summed over frame components. Replacing $U$ by $e_R+rU_1$ in this expression gives
\[
 -D\operatorname{curl}V_\perp-4j+\partial_1(G-P).
\]
This follows by expanding the two wedges with $T_b U_1=(-x_2,-x_1,2x_1)$. The remainder $L$ again has form $D L_3+L_4$ with $H^{q-1}$ bounds $Cr V_q$, by moving the derivative in $d(DV)$ out of the product. The area form is rotation invariant. The whole expression has zero $Q$ projection by equilibrium. Since $D\partial_2P=2\partial_1 P$ and $\Pi c=0$, this gives
\[
 c=D^{-1}(-4j+\partial_1G+L).
\]
The term with $\partial_1G$ has the required bound from (3) by contracting $D L_1$ with the constant first coordinate vector, commuting $D$ through that contraction with an order-zero commutator. This proves (2).

We use a rotation-equivariant right inverse $\mathcal L$ of $\Delta$ on the disk. Start with the zero-Dirichlet inverse and subtract the pure harmonic Taylor terms of its output at zero up to order $K+4$, including the constant. In these orders the operator is bounded $H^l\to H^{l+2}$ for $l=q-1,q$ by the usual disk elliptic estimate and Sobolev embedding. It agrees with the monomial inverse on homogeneous monomials of angular index $|n|\le K+4$, since the boundary correction there is a harmonic polynomial of degree $|n|$. This finite adjustment allows us to read the few needed input jets without controlling all Taylor coefficients by a Sobolev norm.

With $\nabla^\perp=(-\partial_2,\partial_1)$ set
\[
 B_*=\nabla\mathcal L j+\nabla^\perp\mathcal L c,\qquad
 V_\perp=H+B_*-\tfrac12\nabla^\perp\partial_2\mathcal L P .
\]
The last formula defines $H$, whose divergence and curl vanish. Projection of $\partial_2^2\mathcal L P$ to angular index $\lambda$ is $P/2$, by rotational equivariance and the Laplacian identity. It follows that
\[
 P=\tfrac23\{\Pi G-2\Pi(H_1+B_{*,1})\},\qquad
 V_\phi=D^{-1}G-2D^{-1}V_1 . \tag{4}
\]
The harmonic vector has the representation
\[
 H=\sum_{|n|\ge2}h_n(1,i\,\mathrm{sgn}(n))\,\rho^{|n|} e^{in\beta}.
\]
Indeed the two complex combinations are holomorphic and antiholomorphic, and the low Taylor terms are fixed by our inverse. More precisely, for $2\le N\le K+3$,
\[
 h_{\pm N}=r^N c_{N,k,\pm}. \tag{5}
\]
To check this, the curl and divergence solves in the recursion give precisely $B_*$ through these degrees and the pressure correction shown above. Any harmonic difference of Laplace inverses that could contribute to $B_*$ at degree $N$ would be of degree $N+1$ and is subtracted. For pressure, its angular index is $\lambda\le K/2$, so the two inverses agree on every pressure monomial. The same argument at degrees zero and one gives zero. In particular $h_{\lambda-1}=0$ for integral $\lambda$ (use the omitted gauge for $\lambda\ge3$).

Equations (2)–(4) show that $V$ is within $Cr V_q$ in $H^q$ of the vector $V^{(0)}(H)$ given by setting $G,j,c$ to zero in these reconstruction formulas. Its pressure is $P^{(0)}=-4\Pi H_1/3$. By absorbing $Cr V_q$ and using the harmonic extension estimate on the disk, we get
\[
 V_q\le C\|H_1\|_{H^{q-1/2}(\partial\mathbb D)},\qquad
 \|P-P^{(0)}\|_{H^q}+\|B_*\|_{H^q}\le Cr V_q. \tag{6}
\]
The two components of $H$ have equal boundary Sobolev norms.

## 3. Pressure through the next order

Only integral $\lambda$ needs this section. We need one more term for the resonant pressure, since its derivative moves $J$. The implication of (2)–(4) that we use is
\[
 P=P^{(0)}+r P^{(1)}(H)+O_{H^p}(r^2 V_p), \tag{7}
\]
where $P^{(1)}$ is linear in just finitely many $h_n$ and depends continuously on the background quadratic jet. Here $H$ is always the one for the actual $r$.

For detail, the defect $j$ is the negative of the remainder after removing $j$ from the determinant sum. The defect $\Pi G$ is obtained from (3) by projection and integration with value zero at the origin. The defect $c$ uses $dG$ directly from (3). All these right sides are linear in $V$ and contain no $P$. They have operator bounds $O(r)$ by the proof of (2), and replacing their smooth background coefficients by their terms through first order in $r$ leaves $O(r^2)$ in the same bounds. Thus we can use $V^{(0)}(H)$ for $V$ in these first-order terms by (6) and the reconstruction. If a potential operator on arbitrary one-forms is desired, take the mean-zero Neumann gradient projection (solve $\int \nabla u\cdot\nabla v=\int f\cdot\nabla v$) followed by subtracting the value at zero. It is bounded $H^{p-1}\to H^p$, commutes with rotations and returns a potential of any exact input with that normalization. This justifies the expansion also before projecting to a finite set of modes. Inserting the resulting defects into (4) proves (7). The first-order operators use only $U_1,U_2$ and derivatives, multiplication by polynomials of bounded degree, rotation-equivariant inverses, and finitely many coordinate derivatives or contractions, each changing angular indices by at most a fixed amount. Projection to $\lambda$ therefore involves only a finite set of input indices, bounded in terms of $K$. In particular no Taylor coefficients of arbitrarily high degree enter (7) except through the error estimate.

The coefficient needed on the exceptional input $N=\lambda+1$ is, at the zero-input background,
\[
 P^{(1)}(h_N=1)=4N \rho^{N+1}e^{i\lambda\beta}. \tag{8}
\]
Here all other $h_n$ are set to zero. One direct calculation follows. Suppress $e^{ikt}$, let $z'=x_1+i x_2$, and use $U_2=(-|z'|^2/2,0,0)$. The leading $V$ is $(1,i,i)z'^N$, with $TV=(i,-1,-2)z'^N$. In the order-$r$ sources, the contracted force potential, determinant and wedge remainder are respectively
\[
 E_1=2 z'^N\bar z',\qquad
 J_1=(4N-3)z'^N+N z'^{N-1}\bar z',\qquad W_1=0 .
\]
For example $dE_1$ is (3) at first order using $U_1$. In the determinant take the variation of the middle column against the two leading transverse derivatives, the transverse variations against $T_b U_1$ and the terms with a transverse variation and a derivative of $U_2$ against $e_\phi$. The wedge terms with $U_2$ and $T_b U_2$ cancel. Thus $j_1=-J_1$ and $c_1=D^{-1}(4J_1+\partial_1 E_1)=i[(5-8N)z'^N+3N z'^{N-1}\bar z']$. The projection to $\lambda$ of the first component of $-\nabla\mathcal L J_1+\nabla^\perp\mathcal L c_1$ is $(1-3N)z'^N\bar z'$. Equation (4) gives (8). A small axisymmetric background perturbs this coefficient in $H^p$ by $O(\epsilon_*)$, uniformly for the finitely many sectors.

## 4. The moving circle and the low modes

Drop $e^{ikt}$ as before and write $\mathcal F=2b\cdot TV$ for the fixed-label strength derivative. Put $S_k=S'(0)_k$. In integral sectors set
\[
 a_0=\frac{P_\lambda(1)}{4r},\qquad
 a_1=\frac{\partial_\rho P_\lambda(1)}{4r} ,
\]
where the subscript extracts the coefficient of $e^{i\lambda\beta}$. Set these numbers to zero for nonintegral $\lambda$. Linearization of the moving trace gives
\[
 S_k=\lambda\mathcal F+
 (a_1-\lambda a_0)e^{i(\lambda+1)\beta}
 +(-a_1-\lambda a_0)e^{i(\lambda-1)\beta}
 +O_{H^{b_*}}\bigl(r(V_p+|a_0|+|a_1|)\bigr) . \tag{9}
\]
The two exponential terms are simply absent in nonintegral sectors.

Here is the derivation. In original label units the contour displacement is $q=-P/p_0'(r)$ at the boundary, with the suppressed factors interpreted as $e^{i\lambda\alpha}$ for time-independent modes. Its scalar coefficient is $a_0+O(r V_p)$. The density variation is $q/r+\partial_r q$, with scalar coefficient $a_1/r+O(V_p)$ because $p_0'(r)=-4r+O(r^3)$ and the derivative of $P$ in original units is $r^{-1}\partial_\rho P$. The fixed-label $A$ variation is
\[
 \mathcal A=b\cdot\partial_\beta V+U_\beta\cdot TV.
\]
Its time mean is $O(r V_p)$ by $\Pi V_\phi=0$. The terms from the contour add $q\langle A\rangle_{t,r}$ (radial derivative of the time mean) and $q_\alpha\langle b\cdot U_r\rangle_t$ with $U_r$ in original units. Both background factors are $O(r)$ by $U_1$. There is no mean in both angles of these nonzero-sector variations. Thus the coefficient of $\delta v$ is $-a_1/(2r)+O(V_p)$ by the formula for $v$ and $|a_i|\le C V_p/r$. Finally the background strength is $1-r(e^{i\beta}+e^{-i\beta})+O(r^2)$. Apply $(\partial_\alpha-\partial_t/2)/i=\lambda$ to $\mathcal F+q\partial_r F$ and add $\delta v\,\partial_t F/i$ to obtain (9). This also shows why freezing the contour or using only the nonzero frequencies of the first phase equation would change the low rows.

At each fixed angular frequency, including any fixed finite set, (2) and $TV$ give
\[
 \mathcal F_n=(-2V_1-2P)_n+O(r V_p). \tag{10}
\]
Indeed $\mathcal F=2(DV_\phi+V_1)+2(b-e_\phi)\cdot TV$, and $G$ is $O(r V_p)$ at each fixed frequency by (2). In particular $\mathcal F_n=O(V_p)$ there. For integral $\lambda$ the two rows in (9) then imply $|a_0|+|a_1|\le C(E+V_p)$, absorbing terms with $r|a_i|$. By (6) this gives $|h_\lambda|\le Cr(E+V_p)$ (take $h_1=0$). Equations (9),(10),(6) now give, for every needed finite set away from $\lambda\pm1$,
\[
 |h_n|\le C(E+rV_p). \tag{11}
\]
In nonintegral sectors the same estimate holds on any fixed finite set without exceptions.

At integral $\lambda$ the lower exceptional index $\lambda-1$ is zero by the gauge and fixed leading jet. At $N=\lambda+1$, use (7) on $a_1-\lambda a_0$. The leading pressure drops out under $\partial_\rho-\lambda$ at $\rho=1$. All first-order contributions except $h_N$ are bounded by (11) and the gauge. By (8),
\[
 a_1-\lambda a_0=(2N+O(\epsilon_*))h_N+O(E+rV_p).
\]
The upper row of (9) has coefficient $-2\lambda+2N+O(\epsilon_*)=2+O(\epsilon_*)$ on $h_N$. This proves (11) there too. Both rows now give $|a_0|+|a_1|\le C(E+rV_p)$. Use (7) again on $a_0$ with all its finite first-order inputs bounded by (11). We obtain
\[
 |h_\lambda|/r+|a_0|+|a_1|\le C(E+rV_p). \tag{12}
\]
Together with (5) and (11) this proves the low-mode part of (1). All constants are independent of the untested high modes.

## 5. Boundary shift and coercivity

The fixed-frequency approximation (10) alone is insufficient at large $|n|$. The force equation tangential to a fixed label circle gives the exact identity
\[
 D\mathcal A=\partial_\beta(\mathcal F+P),\qquad
 \mathcal A=\mathcal F/4-b\cdot M V/2+U_\beta\cdot TV .
\]
Use $\partial_\beta=(D-ik)/2$ and apply $D^{-1}$ to get
\[
 Q\mathcal F=-2Q(b\cdot M V)+4Q(U_\beta\cdot TV)+2ikD^{-1}\mathcal F .
\]
On the boundary $D^{-1}$ gains one Sobolev order since $k$ is fixed. Thus
\[
 D^{-1}\mathcal F=2V_\phi+2D^{-1}V_1+O_{H^{b_*}}(r V_p)
 =V_\phi+O_{H^{b_*}}(r V_p)
\]
by (2),(4). This cancels the $ik V_\phi$ term of $b\cdot M V$. The mean is $\Pi\mathcal F=-P$ by the averaged force, and $\Pi V_1=-P/2+O_{H^{b_*}}(r V_p)$.

We record the resulting full boundary approximation
\[
 \mathcal F=-2H_1+8r(-\sin\beta,\cos\beta)\cdot\partial_\beta H
       +O_{H^{b_*}}(r W_*+r E). \tag{13}
\]
Indeed (6),(12) give $\|P\|_{H^p}+\|V_\perp-H\|_{H^p}\le Cr(V_p+E)$, and at order $p+1$ the corresponding bound is $Cr(V_{p+1}+E)$. For $4U_\beta\cdot TV$ use $U_\beta=r\partial_\beta U_1+O(r^2)$ and $T=2\partial_\beta+M$. The errors cost $O(rV_p+r^2 V_{p+1})$ by the trace theorem. Replacing $V_\perp$ by $H$ after the derivative costs $O(r^2(V_{p+1}+E))$. For the tangential component $\|\partial_\beta V_\phi\|_{H^{b_*}(\partial)}\le C(V_p+r V_{p+1})$ by (4) and the boundary inverse. Dropping $Q$ from this product costs at most $Cr V_p$ since the removed coefficient is low and derivatives there can be moved onto the smooth factors by integration by parts. This proves (13).

The two signs in $H$ give disjoint Fourier half-lines. On either, writing $l=|n|\ge2$, the first two terms of (13) are $-2$ times
\[
 (I+L_r)h,\qquad L_r e_l=4r\,l\,e_{l+1}
\]
in the corresponding basis (the negative sign uses $e^{-il\beta}$). For example $(-\sin\beta+i\cos\beta)\partial_\beta e^{il\beta}=-l e^{i(l+1)\beta}$. Use an equivalent $H^{b_*}$ norm with weights $(a+l)^{b_*}$, $a>2b_*+2$. Passing to ordinary $\ell^2$, the shift weights become
\[
 w_l=4r l\left(1+\frac1{a+l}\right)^{b_*}.
\]
They are comparable to $rl$ and $w_l-w_{l-1}\ge 2r$ for $l>2$ by differentiating in $l$. Put $w_1=0$ at the endpoint. If $x$ denotes the weighted sequence and $L$ the conjugated shift, then
\[
 \|(I+L)x\|^2-\|(I+L^*)x\|^2
   =\sum_{l\ge2}(w_l^2-w_{l-1}^2)|x_l|^2
   \ge c r^2\sum_{l\ge2} l |x_l|^2 .
\]
If $\|(I+L)x\|<\|x\|/2$ then $|\langle x,Lx\rangle|\ge\|x\|^2/2$, while this inner product is bounded by $Cr\sum l|x_l|^2$ by the arithmetic-geometric mean. In either case $\|(I+L)x\|\ge c\sqrt r\,\|x\|$ for $r<1$. The triangle inequality then gives the same lower bound with $\|x\|$ replaced by $\|x\|+r\|l x_l\|$. All sequences here have the requisite extra derivative, or one may pass from finite sequences in that norm.

Combining with (6), (9), (12), (13) yields
\[
 \sqrt r\, W_*\le C(E+r W_*).
\]
Absorbing for small $r$ finishes (1). This part controls both signs to arbitrarily high degree on the full circle. It allows the weakest singular value to deteriorate as $r$ shrinks. It does not assert uniform conditioning of Taylor sections.

## 6. Passing to the nonlinear trace

Sum $W_*,E$ over the fixed finite set of nonzero sectors (use conjugates for $k>0$). Equations (1) hold with these sums, with $E$ bounded by a constant times the full $H^{b_*}$ norm of $S'(0)$, since on each sector the two angular frequencies are $(n,2n+k)$. The analytic estimate (A) involves input coefficients at a larger radius than the test circle. We need an estimate in the opposite direction only for a **quadratic** remainder.

Use $x,x_0$ of [analytic.md](analytic.md), and split $x=x_2+x_{\ge3}$ by degree. By (1), the finite sector bound and the assumed input size,
\[
 \begin{aligned}
 &x_2\le C(E+r W_*),\qquad x_0/r\le C(E+r W_*),\\
 &x_2+x_0\le C\epsilon_* r^2 .
 \end{aligned} \tag{14}
\]
For the tail we claim
\[
 x_{\ge3}^2\le C\epsilon_* r^3 W_* . \tag{15}
\]
Here the small input ball is at a **fixed** radius $R$. The distinction matters for this claim.

We first describe the extraction of the raw input at any degree, without the modified inverse of §2. In the Taylor series of the scaled linear solution use $z'=x_1+i x_2$, $\bar z'=x_1-i x_2$ as independent variables. The pure $z'^N$ coefficient of $(V_1-iV_2)/2-P/8$ is $r^N c_{N,k,+}$. For the other sign use $(V_1+iV_2)/2-P/8$ and $\bar z'^N$. In fact the preliminary Hodge derivatives of the monomial inverse in this combination contain $\partial_{z'}\Delta^{-1}$ and hence a remaining $\bar z'$. In the pressure adjustment the combination is $(i/2)\partial_{z'}\partial_2\Delta^{-1}P$, whose pure term comes from $\tfrac12\partial_{z'}\partial_{\bar z'}\Delta^{-1}P=P/8$. This verifies the extraction even at a pressure resonance.

For each component of $(V,P)$ subtract its Taylor polynomial through degree two and call the tail $f$. On the real unit disk, $\|f\|_\infty\le C W_*$ by (6), (4), the trace bound for $H$ or directly the pressure identity $\Pi\mathcal F=-P$, and Sobolev embedding. More explicitly $\Pi D V_\phi=0$ and $\Pi$ applied to the $O(r)TV$ term is bounded on fixed angular modes by integrating angular derivatives onto coefficients, so $\|P\|_\infty\le C V_p$. Low Taylor jets obey the same bound by the force identity and Sobolev embedding (one may use $H^{p-1}$ here). On an arbitrarily large **fixed** complex polydisc $|x_i|\le B$, $\|f\|_\infty\le C_B\epsilon_* r^3$ provided $r$ is sufficiently small depending on $B$. Indeed §1 of [analytic.md](analytic.md) at a fixed unscaled radius gives bounded analytic dependence there and the derivative in the direction of the input has size $O(\epsilon_*)$ on a smaller fixed neighborhood. Taylor subtraction and scaling give the factor $r^3$.

Here is the elementary interpolation used to combine the two estimates. On a real square $[-1/2,1/2]^2$ inside the disk let $m$ bound $|f|$, and on the large polydisc let $M'$ bound it. For any prescribed finite $A'>1$, choose $B$ sufficiently large in terms of $A'$. Then
\[
 \sup_{|x_i|\le A'} |f|\le C_{A'}\sqrt{m M'} .
\]
Expand in products $T_i(2x_1)T_j(2x_2)$ of Chebyshev polynomials. The coefficients are bounded by $4m$ from the real cosine integrals, and by $4M' L^{-i-j}$ by shifting the two cosine angles into strips of width $\log L$, with $(L+1/L)/4<B$. The geometric mean is summable after multiplication by the polynomials on the smaller polydisc, because there they grow at most as $(4A'+2)^{i+j}$ by the recurrence and we can take $\sqrt L>4A'+2$. The sum agrees by analytic continuation. This proves the estimate.

Choose $A'>2A$. Changing to independent $z',\bar z'$ with these radii stays in the smaller polydisc. Cauchy bounds and the extraction formula now control the full weighted sum over $N\ge3$ by $C(\epsilon_* r^3 W_*)^{1/2}$. This proves (15). It permits a fixed loss of radius without assuming any bounded inverse between equal analytic norms.

Finally $Y=x_0/r^2+x/r^{3/2}$ is uniformly small by the input bound. If the physical leaf is QS, $S(1)=0$ by [calculation.md](calculation.md). Apply (A), (14), (15) to get
\[
 E\le C(x_0^2/r^3+x_2^2/r^2+x_{\ge3}^2/r^2)
   \le C'\epsilon_*(E+r W_*).
\]
Together with (1) this forces $E=W_*=0$ after taking the uniform thresholds small. The extraction formula gives zero for every nonzero-sector input. Only sector zero remains, yielding the rotation symmetry of the field itself. This completes the claim.

## Scope

The single-leaf bound provides neither numerical thresholds nor an estimate uniform as $K$ increases. In particular the factors in $D^{-1}$ between angular Sobolev orders and the low-mode bounds depend on the sector. The nonlinear theorem restricts the **inputs** in the specified recursion gauge. A relabeling to remove a gauge jet can change the support of all later inputs. No claim is made that an arbitrary analytic germ can be put into this bounded-sector input class. The unrestricted fixed-field conclusion in [germs.md](germs.md) has different quantifiers.
