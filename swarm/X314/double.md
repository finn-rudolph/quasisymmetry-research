# A signed determinant in the doubled-frequency problem

**CLAIM, auxiliary identities.** Use the [X142 second-order test](../X142/second.md) with a real leading meridional mode $h$, $n\ge2$ an integer, $p=n^2$, $k=p-1$, and $R>0$.
$$
 \mathcal L_n h=\Delta h+R^{-1}h_R-p h/R^2=0,\quad
      W=Rh_R+p h,\quad u=Rh,\quad H=R^2|\nabla h|^2 .
$$
Here derivatives are planar in $(R,z)$. Suppose $W=0$ on both nested Jordan curves, bounding the disks $D_1\Subset D_2$. Let $\Omega$ be either disk or the intervening annulus. For any proposed solution $g$ of the forced problem put
$$
             q=4n g-H-p h^2,\qquad P_2=R\partial_R+4p .
$$
Then the forced problem is equivalently
$$
             \mathcal L_{2n} q=4\det\nabla^2 u,\qquad
                   P_2 q=2k H\ \text{on both curves}.             \tag{1}
$$
In fact $\Delta u=W/R$, and direct differentiation gives
$$
     \mathcal L_{2n}(H+p h^2)=-4\det\nabla^2 u,\qquad
      P_2(H+p h^2)=2(p+1)H+2R^2\nabla h\cdot\nabla W
                      \quad (W=0).
$$
For the first identity use $2|\nabla^2 u|^2-2(\Delta u)^2=-4\det\nabla^2u$ and differentiate $\mathcal L_n h=0$. Substitution gives (1) with the normalization of X142.

The integral of the determinant is strictly negative on each of the three regions when $h\not\equiv0$. More precisely let $j=Rh_R$, $e_R$ the first unit vector. The identities
$$
   \Delta W=W_R/R+((p-2) W-2k j)/R^2,\qquad u_R=W-k h
$$
give
$$
  \det\nabla^2u=
    \operatorname{div}\!\left[W(2k\nabla h-\nabla W+W e_R/R)\right]
       -k\left(k|\nabla h|^2+p h W/R^2\right).
$$
Indeed expand $u_{RR}\Delta u-|\nabla u_R|^2$. Multiplication by $R^a$ and integration with $W=0$ at the boundary give for every real $a$
$$
   -\int_\Omega R^a\det\nabla^2u
      =\int_\Omega R^{a-2}
       \left[k^2 (R h_z)^2+k^2 j^2+k(2a-1)jW+
                 \left(k+\frac{a(a+1)}2\right)W^2\right].           \tag{2}
$$
The form is positive definite at $a=0$. At the useful weight $a=1+2n$ a further integration using the equation of $W$ gives
$$
 2\int_\Omega R^{a-2}W(kj+(n+1)W)
       =\int_\Omega R^a|\nabla W+nW e_R/R|^2 .
$$
For example the difference of the right and left integrands is the divergence of $R^a W(\nabla W-W e_R/R)$. Thus for this $a$ the right side of (2) is
$$
       \int_\Omega R^{a-2}\big[k^2(R h_z)^2+(k j+(n+1)W)^2\big]
           +\frac{2n-1}{2}\int_\Omega R^a|\nabla W+nW e_R/R|^2 .
$$
Zero would give $W\equiv0$ in a volume and then $h\equiv0$ by the equation of $W$. Since $\mathcal L_{2n}(R^{2n})=0$, a necessary condition on $q$ is therefore
$$
       \int_{\partial\Omega} R^{1+2n}
                   \left(\partial_\nu q-\frac{2n}R\nu_R q\right)<0 .
$$
This distinguishes a positive oblique trace in (1) from a strictly negative weighted normal flux through each boundary system. It does **not** solve [d975806e](../../knowledge/graph/d975806e.md). The oblique direction changes orientation relative to the normal, and $q$ itself and its remaining derivative are not prescribed. A sign argument for (1) would need to control those unknowns simultaneously on the two disks. The positivity uses a real mode and does not apply to a general complex square or mixed frequencies.
