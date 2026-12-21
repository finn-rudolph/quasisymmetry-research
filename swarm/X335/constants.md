# Four signs on a Kepler torus

Part of the [two-series construction](series.md). All proofs and script checks here are internal. Use $e=1/3$, positive volume orientation, and the operators $G,A,D,Q$ defined there. Write $GB=dB[G]$ for any functional $B$, including vector functionals. Use $Z=[G,A]=GA-AG$ as a derivation on rotational surfaces. Put
$$
 C_a=AD,\qquad R_c=Z(GD)-A(GD)\frac{ZD}{AD}.
$$
The [interval check](constants.py) verifies the following strict inequalities on this one explicit surface, with $r_2$ defined in §2 below.
$$
 -1<C_a<-4/5,\quad 78<R_c<79,\quad
 -14<ZD<-13,\quad 14<r_2<15,\quad -1<-ZD-r_2<-1/2 .                \tag{C}
$$
This avoids any continuity argument from small toroidal advance. The winding here is one full turn. The proof needs the signs at just the Kepler seed, even though its pressure gradient vanishes and it has no growing mode of its own.

## 1. Scalar derivatives in a chart without primitives

Use coordinates $(\rho,z,\phi)$, where $z$ is **minus** physical height, so the ordered frame is right handed. Parametrize an oriented meridian by $\theta$. Let $x=\rho^2/2$, $W=dt/d\theta$ of mean one, and use angle brackets for average in $\theta$. The meridian variables are $(x,z,W)$. Use the temporary notation
$$
 R=2x,\quad p=x_\theta,\quad q=z_\theta,\quad h=p^2+R q^2,
 \quad u=W/\sqrt h,\qquad
 K_m=\frac{W[R(p q_\theta-q p_\theta)+q p^2]}{h^2},\qquad
 L_m=K_m-Wq/h .
$$
Here $u$ is the meridional normal speed for volume determinant one, $K_m=\kappa u$, $L_m=(\kappa-n_\rho/\rho)u$ for outward unit normal and signed curvature positive on circles. Indeed $d\ell/d\theta=\sqrt{h/R}$ and $dt=\rho u\,d\ell$. Write
$$
 M=\langle W/R\rangle,\quad B_m=\langle W u^2\rangle,\quad
 S_m=M^3+\langle W u^2/R\rangle,\quad
 c_0=2\langle W L_m/R\rangle/S_m,\qquad c_1=B_m/S_m .
$$
Then the scalar functions and the images of their two differentiating vector fields, in the gauge moving $\theta$ with the normal, are
$$
 \begin{aligned}
 D&=2\langle W K_m\rangle-c_0 B_m,\qquad
 Q=\langle W u^2 R\rangle-c_1 B_m,\\
 G&=\left(\frac{WRq}h,-\frac{Wp}h,W(2K_m-c_0u^2-D)\right),\\
 A&=(0,0,W((R-c_1)u^2-Q)).
 \end{aligned}                                                        \tag{4}
$$
The seed for these formulas is
$$
              W=1+e\cos\theta,\qquad
              z=e\sin\theta,\qquad x=(W^2-z^2)/2.
$$

Here is a derivation of (4). On a rotational surface satisfying the tangential equation $[T,U]=0$ (bracket of the [proof](series_proof.md)), $R\phi_t$ is constant and thus $1/M$ by winding. Take any instantaneous speed $G+\zeta A$ with $\beta=b'/b=-D-\zeta Q$. This speed preserves the constraint by the computation in the proof, and its volume determinant is one. Hence its rotational field has azimuthal momentum $I=b/M$ and meridional velocity $b(-s_z,s_\rho)/\rho$. The radial force equation in this notation is
$$
 \Delta^* s+\beta|\nabla s|^2=-R\zeta-I I'/b^2 ,
 \qquad \Delta^*=\partial_\rho^2-\rho^{-1}\partial_\rho+\partial_z^2 .
$$
It follows by taking the cylindrical curl, or using the ordinary poloidal flux with derivative $b$ with respect to $s$. These are first-jet identities, so the calculation only needs the instantaneous speed. In normal coordinates $|\nabla s|=1/u$ and $d\ell$ has logarithmic derivative $K_m$. Consequently
$$
                u'/u=L_m+u^2(R\zeta+I I'/b^2)+\beta,\qquad
                W'/W=2K_m+u^2(R\zeta+I I'/b^2)+\beta .
$$
Since $R'/R=2(K_m-L_m)$, differentiating $I=b/M$ gives $I I'/b^2=-c_0-\zeta c_1$. Averaging $W'$ gives zero. Comparison for arbitrary $\zeta$ proves both scalar formulas and the third entries of the vector fields. The first two entries are just normal motion. For the differentiation of invariant scalars this discards only the choice of $\theta$ along the curve and constant phases of the angles. In more detail, the reconstruction uses $t_\theta=W$, $\phi_\theta=W/(MR)$ and two integration constants on each surface. The two velocities in (4) agree with the corresponding surface velocities up to these phases and transport of $\theta$. Acting on a scalar invariant under both changes gives identical derivatives. Each such derivative is again invariant. Thus repeated derivatives and their differences may also be computed by (4).

A useful identity on this entire rotational class is
$$
                           AD=GQ+QD.                                     \tag{5}
$$
One can use [X167, winding §2](../X167/winding.md#2-why-the-scalar-coefficients-persist). Alternatively direct differentiation of (4) gives both $AD+2DQ$ and $GQ+3DQ$ equal to
$$
 \left\langle W u^2 \left[
       4(R-c_1)(K_m-c_1L_m/R)-3c_0 u^2(R-c_1)^2/R
       \right]\right\rangle +3 c_0 c_1^2 M^5 .
$$
Here $GM=-DM+c_0 M^3$ and $AM=-QM+c_1 M^3$. Under $A$ the functions $u,K_m,L_m$ all have logarithmic variation $(R-c_1)u^2-Q$ wherever nonzero, with the corresponding multiplication formula at zeros.

## 2. Coefficient of the square of the frequency

We also need the coefficient of $k^2$ in $(\ell C)_k$ of [series](series.md). This calculation applies at **any** rotational reference torus with the stated reflection and $D=0$, with $\zeta$ held fixed. Here $K,L,S$ refer to the angular surface operators again. Put
$$
 G=n+E\eta,\quad A=E\xi,\quad
 j=E^tG,\quad h_0=\lambda^t\eta=V^t j,\quad v=\xi_2,\qquad
 r_2=\overline{S_{22}h_0^2+2 V_2\eta_2 h_0-V_2^2 |n|^2}.                 \tag{6}
$$
Then the coefficient is $-\zeta r_2+O(\zeta^2)$ with a continuous remainder after division by $\zeta^2$. The computation below also gives an exact formula at nonzero $\zeta$.

Only the variation of the column $U=X_\alpha$ contributes the factor $ik$ when differentiating a surface operator. Denote by $\partial_U[Y]$ the variation of $U$ by $Y$ with $T$ held fixed, also varying $U_t$ by $Y_t$. The coefficient of $k^2$ is thus
$$
  -\partial_U[W_*](-D-\zeta Q),\qquad W_*=\partial_U[G](G+\zeta A).          \tag{7}
$$
The variation by $G$ preserves $[T,U]=0$ since $[T,G]=0$ here. Also $\partial_U[G](-D-\zeta Q)=0$ by the simultaneous reversal of the two angles. Let $m=\bar K_2/\bar L_2$. Differentiating the determinant and the two bracket equations for $G+\zeta A$ gives
$$
 W_*=\zeta v G+E q_*,\quad [T,W_*]=0,\quad
 [U,W_*]+[G,G+\zeta A]=-\zeta Q\,T\cdot G+\mathrm{constant}
$$
where constants here can depend on the surface but are independent of $t$. Using $[G,E\xi]=m v-j^t\xi_t$, $\xi_t=Qe_1-V$ gives
$$
             (q_*)_t=\zeta S(e_2 h_0+V_2 j)+c L.
$$
The first summand has zero mean by oddness of $j$, so $c=0$. Hence $W_*=\zeta Y$ modulo constant linear combinations of $T,U$, with
$$
     Y=vG+E w,\qquad w=\mathcal I S(e_2 h_0+V_2 j).
$$
Such constant combinations give zero in (7). Indeed replacing $U$ by $aT+b_0 U$ for constants $a,b_0$ leaves $Q$ unchanged and divides $D$ by $b_0$ by the constant basis change in its definition. Here $D=0$.

Now $[T,Y]=0$ directly. Write $\partial_U[Y]G=-w_2G+E z_*$ using the determinant, and $r_*=-\partial_U[Y]D$. Differentiation of $[T,G]=-D g_{11}$ and $[U,G]=-Dg_{21}-m$ for $g=E^t E$ yields
$$
      g(z_*)_t=(w_2)_t j+e_2(v_t|G|^2+w_t^t j+\mathrm{constant})-r_*g e_1 .
$$
Multiply by $V^t$ and average. Since $\bar V_2=0$, $v_t=-V_2$, $S j=\eta$ and $|G|^2=|n|^2+j^t\eta$, the result is $r_*=r_2$ of (6). Thus (7) is exactly $-\zeta r_2+\zeta^2\partial_U[Y]Q$. All operations in its last coefficient are regular.

At the Kepler seed the integral (6) requires no primitives. In the frame at $\alpha=0$, write $c=\cos\theta$, $d_\theta=\sin\theta$, $I=\sqrt{1-2e^2}$. Then
$$
 T=(-d_\theta,Ic,-ec)/W,\qquad U=(-I d_\theta,e+c,0),\qquad
 G=(1/e,-2d_\theta/I,-d_\theta/e)-(d_\theta/e)T.
$$
In particular $g_{11}=2/W-1$, $g_{12}=I$, $g_{22}=R$. Use $\bar f=\langle W f\rangle$.

## 3. Ball certificate

[Run log](constants.txt), exact interval computation with python-flint. From repository root run

    MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/constants.py

For every meridian expression the script carries both the 2048 equally spaced real mesh values and an enclosure on each of 384 boxes covering $0\le\Re\theta\le2\pi$, $|\Im\theta|\le1/20$. Local Taylor coefficients from complex ball series at each argument implement $\theta$ derivatives with a precision check before each derivative. Each nonconstant denominator is bounded off zero on the whole strip. For a mean of a function bounded there by $B$, the real mesh mean has error at most $2B/(\exp(2048/20)-1)$ by shifting the Fourier integral and summing the nonzero multiples of 2048. Each use of a mean includes its own such error. Scalar divisions are checked as well. The same procedure applies to coefficients after directional differentiation. In particular no discretized differentiation matrix is used by this certificate.

The class Jet retains coefficients of $1,u_1,u_2,u_1 u_2$ modulo $u_1^2=u_2^2=0$. To find $Y(GD)$, use seed state
$$
 X+u_1 G(X)+u_2 Y(X)+u_1u_2\,dG_X[Y(X)]
$$
and take the mixed coefficient of $D$. This is used with $Y=A,Z$. No differentiation of a discarded higher degree is needed. The resulting enclosures are much narrower than the bounds (C).

For an internal numerical cross-check, [seed_probe.py](seed_probe.py) differentiates the original surface formulas with JAX and FFTs in normalized magnetic time, including the two occurrences of $\partial_U$ in (7). See [log](seed_probe.txt). At $e=1/3$ and 192 points its slope discrepancy at order $\zeta$ is below $10^{-10}$. Only the ball computation is used for the inequalities.
