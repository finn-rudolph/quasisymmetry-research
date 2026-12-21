# A monotone pressure version with a sheared inner interval

**CLAIM.** The [two-series theorem](series.md) also has a version with strictly decreasing pressure on the entire active region, a sheared QA interval there, and both field components present. The force-free part has constant pressure. The joining meridian is now arbitrarily close to
$$
          (|x|-1)^2+4z^2/9=1/9,\qquad \rho>0 ,
$$
in physical coordinates with $\rho$ the cylindrical radius and $z$ height. The variation in rotational transform is confined to the inner transition. The transform has magnitude one on the force-free part and from the end of the shear pulse right through the nonsymmetric region. As before the field has no Euclidean Killing symmetry and **every** exterior leaf fails QS for **every** helicity. This version still needs the two convergent series, so is a partial result with respect to the strict closed-form question.

## Recipe

Replace the first series in [series.md](series.md) as follows. Keep its surface operators and use elongation $k_0=3/2$ in
$$
 \begin{split}
 e^2&=1/9+2s/k_0,\qquad t=\theta+e\sin\theta,\qquad
 I_K=\sqrt{1-(1+k_0^2)e^2},\\
 X_K&=\mathcal R_\alpha(e+\cos\theta,I_K\sin\theta,-k_0 e\sin\theta).
 \end{split}
$$
Now $\psi=s+1/12$. The core through $s=-\delta$ has $B=(X_K)_t,\ b=p=1$.
For rotational surfaces in the series put
$$
 R=|U|^2,\quad M=\overline{1/R},\quad
 \Theta=\bar L_2/M,\quad B_m=\overline{|n|^2},\qquad
 H_c=\frac{M}{2\Theta}E\mathcal I(L-\Theta e_2/R).
$$
Use the same smooth step $\chi$ as before, and fix positive $a,c$. On $-\delta\le s\le 2\delta$ set
$$
 Y=-a\delta^2\chi'(s/\delta),\quad F=c\delta^3 s^3\chi(s/\delta),\quad
 D_T=F+Y\,(H_c D)(X_K(s)).
$$
The new first series matches coefficients in
$$
       X_0(\delta v)=X_K(-\delta)+
              \delta\int_{-1}^v(G+\zeta A+\sigma H_c)(X_0(\delta w))\,dw.       \tag{1s}
$$
At each integrand solve the two **scalar linear** equations
$$
       (AD)\zeta+(H_cD)\sigma=D_T'-GD,\qquad
       2YQ\zeta+(1+Y B_m/\Theta)\sigma=Y'-2Y D .                 \tag{2s}
$$
Set $\beta=-D-\zeta Q-\sigma B_m/(2\Theta)$. Use $b=\exp\int_{-\delta}^s\beta$ and $p=1+\int_{-\delta}^s b^2\zeta$ as before. On the rotational transition use
$$
      B=b\left(T+\left(\sqrt{M^{-2}+Y}-M^{-1}\right)\frac{U}{R}\right).
                                                                    \tag{3s}
$$
After $s=-\delta/4$ this is just $b T$. Use the second series of [series.md](series.md) or its [volume version](volume.md) without any further change. The coefficient $d$ there is $c\delta^3$. All auxiliary quantities in (1s)–(3s) use only the operations of the first recipe.

## 1. Interpretation of the pulse

We justify the formulas in rotational coordinates. The Kepler identity is
$$
 \psi=\tfrac12\left(k_0(|x|-1)^2+z^2/k_0\right),\quad
 B=-\nabla\psi\times\nabla\phi+I_K\nabla\phi,\qquad
 I_K^2=1-2(k_0+1/k_0)\psi.
$$
This has $\Delta^*\psi=k_0+1/k_0$ and $\operatorname{curl} B=(k_0+1/k_0)B/I_K$. Directly $|B|^2=2/|x|-1$ and the volume determinant is one. The unit-winding constraint $[T,U]=0$ and shift symmetry give $D=0,\ G=(X_K)_s$ along the family as before.

The chart $X_0$ in (1s) stays marked with one full turn, even when the physical field makes a different azimuthal advance. In this chart $U$ is the azimuthal generator, $R=\rho^2$, $T\cdot U=1/M$ on constrained surfaces. Put $u^2=|n|^2$, $N_m=\overline{u^2/R}$. The inverse angular metric gives
$$
        L_1=-u^2/M,\qquad L_2=(1+u^2/M^2)/R,\qquad
        \Theta=1+N_m/M^3.
$$
Writing $H_c=Ew$ we have
$$
  (w_1)_t=\frac{B_m-u^2}{2\Theta},\qquad
  (w_2)_t=\frac{u^2-N_m/M}{2\Theta M R}.
$$
This is a pure change of parametrization of the same meridian. If $W=dt/d\theta$ in any fixed meridian parameter, that change has $H_c W=-W(w_1)_t$. It preserves $T\cdot U=1/M$, since the induced change of $T\cdot U$ is $(w_1 T\cdot U)_t+R(w_2)_t$, equal to $-M^{-2}H_c M$ on this class.

For clarity the constraint holds for the actual solution obtained by (1s), too. The scalar discrepancy $J=T\cdot U-1/M$ has zero $1/R$-weighted mean by winding, and $J_t=[T,U]$ because $U_t$ is the rotation of $T$ by the infinitesimal generator. Under $G+\zeta A$, the surface calculation in [the proof](series_proof.md) gives homogeneous transport for $J_t$. Under $H_c$ use its defining formula also **off** the constraint. Then
$$
       (w_1)_t=\frac{M(L_1-\bar L_1)}{2\Theta},\qquad
       (w_2)_t=\frac{M(L_2-\Theta/R)}{2\Theta}.
$$
Consequently the change of $T\cdot U$ is $w_1 J_t$ plus a function of $t$ algebraic in $T\cdot U,R,u^2$ and means. This latter function is constant in $t$ when $T\cdot U=1/M$, by the displayed constrained formulas, for arbitrary $R,u^2$. Its $t$ derivative is bounded in absolute value by $C(\|J\|_\infty+\|J_t\|_\infty)$ by smoothness of the coefficients, including the means. Since $\|J\|_\infty\le 2\pi\|J_t\|_\infty$ for real $J$ with this weighted mean, the characteristic estimate and Gronwall give preservation of $J_t=0$. The reference solves the constraint. The extra shift does not affect the determinant.

To see the radial force, take the meridional normal gauge of [constants §1](constants.md#1-scalar-derivatives-in-a-chart-without-primitives). For toroidal momentum $I$ and $J_I=I I'/b^2$, Grad–Shafranov is precisely
$$
      W'/W=2K_m+u^2(R\zeta+J_I)+\beta .
$$
Here primes keep the meridional point on the normal flow. With $G+\zeta A$ the value is $J_*=-c_0-\zeta c_1$ from (4) there, and $\beta_*=-D-\zeta Q$. The additional $\sigma H_c$ changes these to
$$
       J_I=J_*+\sigma/(2\Theta),\qquad
       \beta=\beta_*-\sigma B_m/(2\Theta)
$$
by $H_c W$ above. The scaled squared momentum must then solve $(I^2/b^2)'=2J_I-2\beta I^2/b^2$. For the unmodified velocity $I^2/b^2=M^{-2}$ solves that equation. Also
$$
    H_c M=\frac{N_m-B_m M}{2\Theta}.
$$
It follows on subtracting that for $I^2/b^2=M^{-2}+Y$ the required equation is exactly $Y'=\sigma-2\beta Y$, the second equation of (2s). This proves the radial force identity for (3s). Divergence and tangency are immediate from the independent azimuthal coordinate, the determinant and the meridional flux representation.

The physical azimuthal advance in turns per meridian turn is $\sqrt{1+M^2Y}$. It is positive for small $\delta$, is below one on the open pulse, and returns smoothly to one. Its derivative is nonzero on an open subinterval. This is a genuine sheared QA band.

## 2. A sign estimate uniform through the flat entrance

Use surface derivations throughout and let stars denote evaluation at $X_K(0)$. Define
$$
     W_c=[G,H_c],\qquad
     R_h=W_c(GD)-A(GD)\frac{W_c D}{AD},\qquad Z=[G,A].
$$
The [ball computation](shear_signs.py) with [output](shear_signs.txt) gives the strict bounds
$$
 \begin{split}
 -1<(AD)_*<-0.9,\qquad &-0.6<(W_c D)_*<-0.5,\qquad -9<(R_h)_*<-8,\\
 -4.1<(ZD)_*<-4,\qquad &4<(r_2)_*<4.2,\qquad
                          0.1<(ZD+r_2)_*<0.13 .                 \tag{4s}
 \end{split}
$$
Here $r_2$ is (6) of [constants](constants.md). The certificate is identical in method to §3 there, with the third chart velocity $(0,0,W(u^2-B_m)/(2\Theta))$ and the stated elongation in the seed. In (6) use $G=dX_K/ds$ at fixed $t$, i.e. divide the $e$ derivative by $k_0 e$. The nonzero lower bound on $AD$ makes (2s) a regular linear solve. All pole and angular estimates in §§3–4 of [the proof](series_proof.md) apply to the extra surface operators. The known quantity $(H_c D)(X_K(s))$ is analytic in $s$. Thus the same Taylor coefficient recursion converges on $[-1,2]$ in $v$ for small $|\delta|$, matches every jet at $-\delta$ and gives $D(X_0)=D_T$ by the first scalar equation. In particular $D=d s^3$ near the join.

We show $\zeta<0$ throughout $-\delta<s\le 2\delta$. Write $K_s=X_K(s)$, $h_c=H_c D$, and
$$
            V=X_0-K_s-Y H_c(K_s).
$$
Uniformly through the flat entrance,
$$
                       V=O(\delta^3\chi(v)).                    \tag{5s}
$$
Here and below surface estimates may use smaller positive angular strips. To justify (5s), subtract the derivative of $K_s+Y H_c(K_s)$ from the right side of the velocity equation. At $V=0$ the terms in $Y'$ without a small factor cancel in both the $\zeta$ equation and the velocity. Indeed $\sigma=Y'+2\beta Y$ and
$$
 \zeta\,AD=F'+Y (G h_c)(K_s)-GD(X_0)
     +Y'(h_c(K_s)-h_c(X_0))-2\beta Y h_c(X_0).                 \tag{6s}
$$
Thus the residual at $V=0$ is bounded by $C(\delta^2\chi'(v)+\delta^5\chi(v))$ in a fixed **larger** strip with one derivative. The explicit residual consists of bounded analytic factors multiplying $Y,F'$ or $YY'$, since $GD(K_s)=0$. These bounds hold with the radial supremum inside the angular Fourier sum after a fixed strip loss. Integrating with the factor $\delta$ gives a bound $C\delta^3\chi(v)$ with one derivative. For the part linear or higher in $V$, use the norm (N) with weight $\chi(v)$ on $v>-1$. The same contraction proof applies, since $\chi(w)/\chi(v)\le1$ at every input $w\le v$ and $\chi$ is bounded. This proves (5s) by uniqueness in the ordinary ball as well.

Taylor expand (6s). Here $Y=O(\delta^2\chi')$, $Y'=O(\delta)$, $\beta=O(\delta)$ and $F'=O(\delta^5(\chi+\chi'))$. Using (5s) gives
$$
 \zeta\,AD(X_0)=Y (W_c D)_* - d(GD)_*[V]+O(\delta^3\chi'+\delta^4\chi).
                                                                    \tag{7s}
$$
In the last term the differential is taken at the seed, in a fixed rotating basis. First use the coarser version $\zeta=Y (W_c D/AD)_*+O(\delta^3(\chi+\chi'))$. Differentiating $V$ and using $\sigma=Y'+2\beta Y$ gives
$$
 V'=-Y\left(W_c-\frac{W_c D}{AD}A\right)_*
                          +O(\delta^3(\chi+\chi')) .
$$
Thus $V=a\delta^3\chi(v)(W_c-(W_cD/AD)A)_*+O(\delta^4\chi(v))$. Substitution back in (7s) yields
$$
 \zeta\,AD(X_0)=-a\delta^2\chi'(v)(W_cD)_*
                  -a\delta^3\chi(v)(R_h)_*+O(\delta^3\chi'+\delta^4\chi).
$$
Both displayed contributions are nonnegative by (4s), and the second is positive for $v>-1$. Each error is smaller than the corresponding term by a factor $O(\delta)$. Hence $\zeta<0$ on the whole active region, with $\zeta(0)=-a\delta^3(R_h/AD)_*+O(\delta^4)$. Positive pressure follows for the offset one and small $\delta$.

## 3. Departure

The reference has $\sigma=0$ and ordinary unit winding for $s\ge-\delta/4$. Formula (4s) and the pressure value just found give
$$
        \omega_j(0)/d\ \longrightarrow\
        \frac{a(R_h)_*}{c(AD)_*}\,(ZD+r_2 j^2)_*
$$
for the line-label frequency $j$. This gives exactly the rates of §5 of [the proof](series_proof.md). The fourth-power time-average derivative at the seed is now $4/(k_0(1-e^2)^{3/2})>0$. Thus the entire exterior argument of §§6–9, including the exclusion of QS on every leaf and the field-only Killing test, applies. The core stays analytic up to the entrance of the shear pulse. Its speed and curl still restrict any commuting Euclidean Killing field to the axial rotation. In this version the strict pressure sign continues all the way from that entrance to the final leaf.

**Numerical latitude.** One can add $\kappa Y^2$ to $D_T$ for any fixed real $\kappa$. This adds $2\kappa YY'$ in (6s), already within the $O(\delta^3\chi')$ error in (7s). This option helps reduce the pressure response to rapid variation of a finite shear pulse. The proof of signs always means sufficiently small positive $\delta$ at fixed $a,c,\kappa$. The [ball certificate](shear_signs.txt) only certifies constants in that proof.
