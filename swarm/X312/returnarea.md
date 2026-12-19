# What the common magnetic return sees

**X312 • CLAIM, internally checked.** A test for [the first priority in the map](math_cost_map.md#fresh-proof-lanes-in-order-of-expected-payoff). On a definite rational plateau, differentiating the current circulation gives a signed area of the tangent and a signed area of the transverse metric. At the first unresolved degree this condition is exactly an **average** of the local curl equations. Even determining the new wave from this average can fail.

[An explicit construction](returnexample.md) has noncircular embedded axis, nonzero $\chi$ of any prescribed integral frequency, exact common magnetic return, exact orbit-averaged force balance and the angular strength and pairing data to all orders. It fails pointwise force balance in degree two. Thus the loss just described is real. For a test with pointwise force information through considerably more orders but only infinitesimal deformation, see [the first variation of P5](returnmode.md).

## 1. Two signed areas

Let $X(l,z)$ parametrize a smooth family of regular oriented closed curves in three-space, periodic in $l$. Suppose $z$ gives two independent transverse labels. Write $T$ for the unit tangent and $\Pi$ for orthogonal projection to $T^\perp$. The columns $E_i=\Pi X_{z_i}$ form a frame. Use the induced connection $D=\Pi\partial$ on these planes. In an oriented orthonormal basis put
$$
 U=(D_l E)E^{-1},\qquad C=(D_\delta E)E^{-1},\qquad
 \operatorname{rot} A=A_{21}-A_{12}
$$
where $\delta$ is a label direction. Set $\lambda=T\cdot\operatorname{curl} T$. Since $X_l=|X_l|T$ and subtraction of the tangential component of $X_{z_i}$ subtracts the matching multiple of $T_l$ from its projected derivative,
$$
             |X_l|\lambda=\operatorname{rot} U .
$$
A variation formula valid even before integration is
$$
 \partial_\delta (|X_l|\lambda)=
 2 T\cdot(T_l\times T_\delta)
   + \operatorname{rot} [C,U]+\partial_l\operatorname{rot} C .       \tag{1}
$$
Indeed $D_\delta U-D_l C=[C,U]+T_\delta T_l^\top-T_l T_\delta^\top$. This follows by applying the two projected derivatives in opposite orders to $E$. The scalar rot commutes with the oriented connection.

The first term is a swept spherical area. The second is minus the hyperbolic area form on the shape of the transverse metric evaluated at $(\partial_\delta,\partial_l)$. For a direct check identify the oriented plane with $\mathbb C$ and take $Z=E_2/E_1=x+iy$, $y>0$. In the frame of the first column with angle connection $\omega$,
$$
              \lambda\,ds=2\omega_l\,dl-d_l x/y .
$$
Thus the area form to subtract is $dx\wedge dy/y^2$. The overall scale of $E$ has disappeared. Constant oriented changes of the label basis act by hyperbolic isometries. See [M37](../M37/theorem.md) and [M126, Corollary 3.2](../M126/lane/result.md) for related axial identities in vacuum.

Now take the magnetic lines, and the ratio
$$
             \Lambda=\frac{\oint (\operatorname{curl} B)\cdot dX}
                            {\oint B\cdot dX}
                     =\frac{\oint \lambda |B|\,ds}{\oint |B|\,ds} .
$$
The second equality uses $B=|B|T$. At the normalized axis $|B|=1$, $l$ is arclength and $\lambda=2I_2$ is constant. By [19](../../lean-pressure/statements/PressureRows.md), $[|X_l|]_1=-u$ in the moving disk labels $(u,v)$ of §2. Its mean on a common magnetic period is zero. Consequently $\partial_\delta\Lambda$ there is exactly the mean of the first two terms in (1). The weight variation cancels in the ratio. This uses a common period, including the transverse return. It is the differential that [X162's criterion](../X162/criterion.md#a-test-using-two-circulations) identifies with minus the transported defect.

For this application use labels $z$ which ride with the field, so $(u,v)^\top=T_{nl}z$ with $T_t$ planar rotation by $t$. If $gn$ has denominator $h$, work on the $h$-fold cover of the tube. In [the first area frame](frame.md) put $p=D\log k-n\sigma,\ Y=\tau-I_2+n/K,\ K=k^2$ and let $E_0$ denote the two first columns there. On the axis $E=E_0T_{nl}$,
$$
 U=\begin{pmatrix}-p&-I_2-Y\\ I_2-Y&p\end{pmatrix},\qquad
 \operatorname{rot}[C,U]=2\{Y(C_{11}-C_{22})-p(C_{12}+C_{21})\}.
$$
Write the second normal displacement in those columns as $E_0 Z_2(u,v)$. Then $C=E_0\,dZ_2(T_{nl}\delta)\,E_0^{-1}$, by homogeneity and symmetry of its second derivative. With $(u,v)^\top=T_{nl}\delta$ the first term of (1) is $2[(I_2-Y)u+Kp(\sigma u+v)]$. By integration by parts it has the same mean as $2[\tau u-K(D\log k)(\sigma u+v)]$.

These formulas use only the first two shapes. [returnarea.py](returnarea.py) checks (1) against the full degree-one curl on free jets, including the exact derivative before averaging. Imposing the first pairing matters. Before that solve the correction is twice the first residual in the second coordinate. [Output](returnarea.txt).

## 2. At any first unresolved degree

For a fixed plateau of speed $n\ne0$ take $R=u\partial_v-v\partial_u$, $\mathcal L=\partial_l+nR$, $\psi=(u^2+v^2)/2$, $\mathcal P=G+nI$, $S_*=\mathcal P/b_*^2$. The target magnetic covector is
$$
       \alpha_*=\mathcal P\,dl+I(d\theta-n\,dl)+\beta\,d\psi,\qquad
       \beta=\beta_{\rm part}+H,\quad \mathcal L H=0 .
$$
Let $\lambda_*$ be the coefficient of $\alpha_*\wedge d\alpha_*$ in $\mathcal P\,du\wedge dv\wedge dl$. It changes by $-RH$ from its particular value. In fact $dH\wedge d\psi=-RH\,\iota_{\mathcal L}(du\wedge dv\wedge dl)$, and $d\alpha_*$ has a common factor $d\psi$ off the center.

Assume all lower equations through shape degree $j$ hold. Do the four solves of [19](../../lean-pressure/statements/PressureRows.md#reconstruction-and-equations) at degree $j+1$, without yet assuming the remaining rows. For actual circulation one can extend the displacement arbitrarily to a smooth tube and define $B=\mathcal L X/S$ using its true determinant $S$. Use the true ratio along a whole magnetic period to form $\Lambda$, and the target means for $\Lambda_*$. Then
$$
 [\Lambda-\Lambda_*]_j
     =(j+2)\left\langle C_{j+1}(l,T_{nl}z)\right\rangle_l .           \tag{2}
$$
Here $C_{j+1}$ is the entire disk polynomial in 19 after the solves and the mean uses the whole cover. Equation (2) also holds formally when the periodic data have only rigid spatial monodromy, interpreting the integrals over a framed period.

To verify (2), put $\alpha=B^\flat$. Then $\alpha(\mathcal L)=\mathcal P+O_{j+1}$ since $S=S_*+O_{j+1}$ and the norm agrees through the required degrees. The disk slots of $\alpha-\alpha_*$ start in degree $j+1$. Indeed the previously solved pairs agree, since a homogeneous closed residual with zero Euler contraction vanishes. The slots at degree $j+1$ are exactly $[P_u,P_v]_{j+1}$ of 19 up to a possible exact differential from the next tangential displacement. The error from using $S_*$ is multiplied by a disk slot of order one. In the coefficient of $\alpha\wedge d\alpha-\alpha_*\wedge d\alpha_*$ at degree $j$ only the disk curl remains. Any differentiated longitudinal error meets a disk slot of order one. In both circulations the denominator integrand is $\mathcal P$ through degree $j$, with constant term one, and their lower terms agree. This gives (2). In particular the averaged equation drops some of the information in the local rows.

## 3. The operator on the transported term

Keep the lower data fixed. On the unit circle write $H_j=h(\theta-nl)$, with the factor $r^j$ understood away from unit radius. Its indices have the parity of $j$, lie between 1 and $j$ and are divisible by the plateau denominator. Write $q=h'$, and use $\phi$ on the label circle. Let $A_j$ be the average on the right of (2) with the current wave set to zero but **all** earlier waves included. At this order (2) has to vanish in an equilibrium, and the resulting equation is
$$
        q(\phi)-\frac{2}{jn}
          \left\langle p(l)q'(-nl)\cos^j(\phi+nl)\right\rangle_l
                        =-A_j(\phi).                            \tag{3}
$$
In fact the direct curl correction before division by $j+2$ is $R H_j$. Its coefficient on $u^{j-1}v$ is $q'(-nl)$. The binormal displacement added by the pivot is
$$
         \frac{q'(-nl)}{j(j+1)nk}u^{j+1}\mathbf L .
$$
Insert this in (1), or use the variation formula of 19. Its contribution to the curl is
$$
         (\mathcal L-2p)\left(\frac{q'(-nl)}{jn} u^j\right).
$$
Averaging kills the derivative. This proves (3), including the scalar mean equation in even degrees if one retains that component.

For a **single index $j$**, with cosine and sine coefficients $v_0$ at $l=0$, take the highest Fourier component in (3). Its matrix after division by $-j$ is
$$
 J-\frac{2^{2-j}}n\left\langle p\,r_j r_j^\top\right\rangle_l,
 \qquad r_j=(\cos(jnl),-\sin(jnl))^\top,\qquad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
Its determinant is $1+2^{2-2j}(\langle p\rangle^2-|\langle p e^{2ijnl}\rangle|^2)/n^2$. For the first pair the right side for this matrix is $(3/n)\langle Q_2^{\rm part} r_1\rangle$. Even nonsingularity would only **determine** the new wave. This projection does not make the forcing vanish.

There is also a sign test for all indices together. Let $K_j$ denote convolution with $\cos^j$ with normalized angular measure on the space of allowed nonzero modes. On those modes its multipliers are $2^{-j}{j\choose(j-m)/2}>0$, at most $1/2$. Suppose two waves have the same forcing and take their difference $q$. Pair the projected (3) against $K_j^{-1}q'$ and $K_j^{-1}q$. Orthogonality, then integration by parts, give
$$
  \left\langle p(l)q'(-nl)^2\right\rangle_l=0,\qquad
  \langle q,K_j^{-1}q\rangle
       =\frac1{jn^2}\left\langle (Dp)(l)q(-nl)^2\right\rangle_l .
$$
These pairings are valid even if $p$ takes different values over the same circle angle. Integrate in $\phi$ first. Thus a fixed sign of $p$ suffices for uniqueness, by analyticity of the trigonometric polynomial or directly if $p=0$. So does $\sup Dp<2jn^2$, hence all high degrees at a given smooth axis have this uniqueness property. The construction in [returnexample.md](returnexample.md) shows why the first-degree exceptional case matters.

From the root run

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/returnarea.py
~~~
