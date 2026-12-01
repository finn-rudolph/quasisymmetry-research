# Near a circle: where the decision lies (details of known result 7 of `BRIEF.md`)

Notation as in `polys/README.md`.

Families of solutions of levels $\le4$ along closed
   axes, formal in $\varepsilon\to0$, converging to a circle of curvature $k_0$, in the *small-$W$ scaling*; in the
   notation of `polys/README.md`: $K=k_0+\varepsilon K_1+O(\varepsilon^2)$, $Q=\varepsilon Q_1+\dots$,
   $g=\varepsilon^2(\gamma+O(\varepsilon))$ with $\operatorname{Im}\gamma\ne0$, $h_F=\varepsilon^4\eta$,
   $\omega_F=\varepsilon^{-2}a_F$, $\omega_G=\varepsilon^{-4}a_G$, $\ell_{FF}=\varepsilon^{-4}b_{FF}$,
   $\ell_{FG}=\varepsilon^{-6}b_{FG}$, $\ell_{GG}=\varepsilon^{-8}b_{GG}$, $h_{FF}=O(\varepsilon^2)$, $h_{FFF}=O(1)$,
   all rescaled quantities $O(1)$. This is the regime of bounded multipoles of order $\le4$ with $W|_\Gamma$ of the
   order of the squared deviation; it contains the perturbations of the axisymmetric vacuum fields with a hexapole.
   Here $Dk=O(\varepsilon^2)$: the curvature vector is $D$-parallel at leading order, and both sides of (S4.1) are
   $O(\varepsilon^4)$. Put $b:=a_Fk_0+a_G\operatorname{Re}\gamma$.
   - (a) *(proved)* Unless $K_1$ is constant, $b_{FG}+2a_Fa_G=b_{GG}+2a_G^2=0$ at leading order, and then the leading
     orders of levels 3 and 4 reduce to one conservation law (this holds in the limit $\varepsilon\to0$ for an axis of
     any shape, with $K,Q$ of order 1):
     $I_3:=(\kappa'^2/\kappa^2+\tau^2)'/\kappa^2+\kappa'/(2\kappa)-a_Fm-\tfrac{a_G}2(m^2+\hat\omega^2\kappa^{-4})$ is
     constant, where $m'=2\hat\omega\tau/\kappa^2$ and $\hat\omega=\lim W|_\Gamma/(4\varepsilon^2)$.
   - (b) *(checked)* Linearised at the circle, (a) is
     $\kappa_1''+4a_G(\operatorname{Im}\gamma)^2k_0^{-2}\kappa_1'=4(\operatorname{Im}\gamma)\,b\,k_0^{-1}\tau_1$, with
     closed solutions in every Fourier mode $\nu=nk_0$, $|n|\ge2$. On them, by (S4.1) and the total torsion of a closed
     curve, $\eta k_0^2=|\gamma|^2-(k_0/b)\langle\kappa_1'\,\mathcal W\kappa_1'\rangle$, where $\mathcal W$ multiplies the
     mode $n$ by $(2n^2-1)/(2(n^2-1))$. So for $b>0$ and large amplitude these closed axes are elliptic.
   - (c) *(proved)* At the next order in $\varepsilon$ (still linear in $K_1$), each mode $\nu$ gives an affine system for
     five rescaled constants, solvable iff $a_G=0$ and $\mathcal Q_\nu((\operatorname{Im}\gamma)^2a_F^2)=0$, where
     $\mathcal Q_\nu(y)=384y^2+(64k_0^2\nu^2-16\nu^4)y+k_0^2\nu^6$. The step $a_G=0$ is a positivity: a combination
     free of constants is $-(\operatorname{Im}\gamma)\,a_G\,\mathcal P_\nu$ with
     $\mathcal P_\nu=\tfrac14k_0^6\nu^6+(4k_0^2\nu^4+2k_0^4\nu^2)Y+32Y^2>0$,
     $Y=(\operatorname{Im}\gamma)^2(b^2+(\operatorname{Im}\gamma)^2a_G^2)$. $\mathcal Q_{nk_0}$ has positive roots iff
     $|n|\ge4$ (the exceptional set).
   - (d) *(proved; ellipticity by (b))* On the exceptional set the single-mode closed axes of (b) pass every equation of
     levels $\le4$ through order $\varepsilon$, and are elliptic for $a_F>0$ and large amplitude. They are excluded only
     at order $\varepsilon^2$ and frequency $2\nu$, quadratically in the amplitude, by a non-vanishing minor (whose
     proof is the positivity of a quartic on $[1,\infty)$).
   - (e) *(outline)* No QS germ with $h_F<0$ has its axis $H^8$-close to a circle (length and $|B|$ normalised) if $B$
     is bounded on a tube of fixed radius around the axis.
