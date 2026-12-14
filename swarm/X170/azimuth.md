# Finite physical azimuthal spectra on a torus of revolution

**CLAIM, internal proof.** A surface obstruction especially for the constant-pressure problem. It is independent of the tests on neighbouring rational surfaces. Here the Fourier variable is the **physical** azimuth $\phi$ about the center line of a rotational torus, not a Boozer angle. The finiteness hypothesis is automatic for a linear Beltrami field throughout its enclosed solid, including at curl eigenvalues.

**Statement.** On a smooth regular torus of revolution with transverse angular QS and nonconstant strength assume that the tangent field has finite azimuthal spectrum (in the rotating frame). Suppose the primitive phase has nonzero rotational degree, $N\ne0$ in the preferred marking. In meridian arclength $s$ and physical azimuth $\phi$, with metric $ds^2+\rho(s)^2 d\phi^2$, there must be a constant $C>0$ and a smooth circle phase on a cover
$$
       y=\phi+\delta(s),\qquad \delta'^2+1/\rho^2=C,\qquad
       B^\flat|_S=w(y)\,dy,                                      \tag{1}
$$
where $w$ is a nowhere zero real trigonometric polynomial. Moreover $\delta'$ has one strict sign, the angular pairing $A=B\cdot K$ is zero, and
$$
 \frac{I}{G}=\frac1{2\pi}\oint\delta'\,ds=-M/N\ne0,\qquad
 \iota=\frac{2\pi}{\displaystyle\oint\frac{ds}{\rho^2\delta'}}.  \tag{2}
$$
Here $I,G$ are the covector periods divided by $2\pi$ in the meridional and preferred longitudinal marking, with meridian orientation consistent with the sign of $\iota$. Thus the quasi-poloidal case and the entire nonzero-pairing case are excluded. For any nonzero Fourier frequency $m$ of $w$ the integer $N$ divides $m$. If $\operatorname{curl}B=\lambda B$ with $\lambda$ constant throughout the enclosed solid, also
$$
                    |m|<|\lambda|\,\max_S\rho.                  \tag{3}
$$
These assertions do not require shear. The [QA result](indicial.md) and the [resonant result](revolution.md) already force rotation for that class at any nonzero shear. Hence transverse QH with (1)–(3) is the only remaining rotational shape case for a linear Beltrami field with shear. No existence is asserted for this exceptional class. The proof of the azimuthal reduction does not use an angular shell as in the [referee's argument at zero pairing](../X155/review/revolution.md).

## 1. A simultaneous Fourier reduction

Write $F=|B|^2$, $H=B(F)$ on the torus. In the transverse case they have profiles $f(\chi),f'(\chi)$ in the magnetic time phase $\dot\chi=1$ obtained by integrating the reciprocal phase speed, as in [mechanical.md, §1](mechanical.md). Each azimuthal circle has the same nonzero degree in that phase. Thus on each circle the pair has the same image and
$$
                        \oint H\,dF\ne0,                         \tag{4}
$$
since it equals the signed degree times the integral of $|f'|^2$ over its period. In particular no monotonicity assumption on $\chi$ is needed. Each $F,H$ is a Laurent polynomial in $z=e^{i\phi}$.

The common image has an irreducible rational complex algebraic curve as its Zariski closure. Indeed each rational map of the $z$ sphere has this same curve as image closure, since the unit circle is Zariski dense. Normalize the compactified curve. The normalization is a sphere, for example by the genus formula for a curve dominated by the sphere. Denote the two rational coordinate functions on it by $f_0,h_0$. The rational maps for each meridian parameter lift to rational maps of the sphere to this same model. The union of the pole sets of $f_0,h_0$ has at most two points since its preimages are among $0,\infty$. If it had just one point, $f_0,h_0$ would be polynomials after a fractional linear change, so $h_0\,df_0$ would be exact, contradicting (4).

Put the two poles at $0,\infty$. Then each lifted map has to be $c(s) z^{j(s)}$ for some nonzero integer $j(s)$, with $c(s)\ne0$. These choices are unique since normalization is one-to-one away from finitely many points. They vary smoothly and $j$ is constant: locally choose a regular $\phi$ mapping into this one-to-one region. The lifted value and its $\phi$ derivative there are smooth, and their ratio determines $i j$. The modulus of $c$ is fixed because all circles give the same image, and on the normalization their images agree away from the finitely many exceptional points. Consequently on the meridian cover, for smooth real $\delta$ and fixed Laurent profiles,
$$
                    F=F_0(y),\qquad H=H_0(y),\qquad
                    y=\phi+\delta(s).
$$
The quotient $D(y)=H_0/F_0'$ equals $B y$ off the finitely many zeros of $F_0'$ and extends smoothly. It is a fixed Laurent polynomial since at any one $s$ the function $B y$ is Laurent in the physical azimuth.

## 2. Closedness leaves only a geodesic phase

Write $B^\flat=u\,ds+w\,d\phi=r\,ds+w\,dy$ and $\sigma=\delta'$. Let $C(s)=\sigma^2+1/\rho^2$. By direct calculation
$$
          r^2=\rho^2(C F_0-D^2),\qquad w=(D-\sigma r)/C,\qquad
          w_s=r_y,                                                \tag{5}
$$
where the derivative in the last equation holds $y$ fixed and uses closedness. If $C$ is nonconstant, then $C F_0-D^2$ is a Laurent square for a continuum of $C$. This forces the rational function $D^2/F_0$ to be constant. Otherwise a generic value in that continuum has a simple preimage avoiding $0,\infty$ and the zeros and poles of $F_0,D$, giving a simple zero of a square. Write $D=d_0\sqrt{F_0}$ with constant real $d_0$ on the circle. Then (5) gives $r=r_1(s)\sqrt{F_0}$, $w=w_1(s)\sqrt{F_0}$, including points where the first coefficient vanishes. The last equation in (5) gives $w_1'=r_1 (\log\sqrt{F_0})'$. A nonconstant periodic positive $F_0$ forces $r_1=0$, hence $C=d_0^2$ after all.

For constant $C$, $r=\rho r_0(y)$ on the connected meridian cover: at fixed $y$ the square fixes the value up to a sign, and continuity fixes it. Substitution yields
$$
                  -(\sigma\rho)'r_0/C=\rho\,r_0'.
$$
A nonzero periodic solution has to be constant and then $\sigma\rho$ is constant. Since $C$ is constant this would force constant $\rho$, impossible for a closed planar meridian. Thus $r=0$ and (1) follows. As the lines have direction $\nabla_S y$, a zero of $\sigma$ gives a parallel orbit. In that event all orbits must close by the straight magnetic direction. Motion between zeros of the autonomous meridian equation cannot close, and $\sigma\equiv0$ would again give constant $\rho$. Thus $\sigma$ has one strict sign.

Since $B^\flat$ is parallel to $dF$ where $dF\ne0$, the pairing with the primitive angular generator vanishes. The formula for $I/G$ follows both by integration of (1) (write $w$ as its mean plus a derivative) and by $NI+MG=0$. Here a primitive of the mean-free part is periodic also for the shift $\Delta\delta$ preserving $w$, and $G\ne0$ since $w$ has strict sign. The field advance $d\phi/ds=1/(\rho^2\delta')$ gives the second equality in (2). Periodicity under $\Delta\delta=-2\pi M/N$ forces the stated divisibility of the nonzero frequencies.

## 3. A spectral cutoff from the enclosed volume

Suppose $B$ is a constant-$\lambda$ Beltrami field including the interior of the rotational torus, on which it is tangent. Let $R=\partial_\phi$ be the physical rotation. Each complex mode $b$ of Lie derivative $[R,b]=i m b$ is smooth, solenoidal, tangent at the boundary and obeys the same curl equation, by rotation averaging. Cartan's formula gives
$$
             i m b^\flat = d(b\cdot R)+\lambda (b\times R)^\flat.
$$
Pair with $\overline b$ and integrate over the solid. The derivative term vanishes by divergence and the boundary condition. Therefore for nonzero $b$ and $m\ne0$,
$$
          |m|\int |b|^2\le |\lambda|\int \rho |b|^2
                     \le |\lambda|(\max_S\rho)\int |b|^2 .
$$
At $\lambda=0$ no such modes exist. Otherwise the last inequality is strict since the maximum radius occurs only on the boundary. This proves finiteness and (3) without an elliptic spectral theorem or any non-eigenvalue hypothesis. In particular if $|\lambda|\max_S\rho\le1$, the enclosed Beltrami field itself is rotational even without QS. At finite nonzero frequencies (1) also implies a nonvanishing constant-strength trace for the rotational average, proportional to $dy$. Whether such an average can coexist with the required modes and a full nested analytic extension remains open here.
