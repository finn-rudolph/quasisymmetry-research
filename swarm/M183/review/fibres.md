# Two transverse tori and the mean magnetic period

**Referee proposal, CLAIM for a fresh check.** This goes beyond [M183](../result.md) §§3.2–3.3. It uses the suggestion in lines 918–928 but needs neither phase matching nor complex continuation. The decisive observation is that the mean of the quadratic already fixes the two midpoints. The ratio of the two half-lengths can be recovered from any unbounded sequence of common frequencies.

## Statement and scope

Use M183's single-valued simple root chart $N(\zeta)\cdot x=g(\zeta)$ on a connected open set $W$, with holomorphic $g,F'$, $B=\nabla\operatorname{Im} F(\zeta)\ne0$, and the two smooth compact invariant tori bounding $T_1\subset\operatorname{int} T_2\subset T_2\subset W$ of Theorem B. Suppose they are angular QS leaves of a filling in the sense of the brief. Then $B=b\nabla\phi$ about some straight line, $b$ a nonzero real constant. The profiles and field data need no rationality, finite order of growth or meromorphic continuation. Both helicity conventions are covered, including resonance. This is a statement about a particular vacuum class. It makes no claim about a single nonzero-$M$ torus, a general vacuum, or extension across a branch of a multivalued normal map.

The extra case to prove, after B, B′, B″, consists of two transverse profiles with $M_1M_2\ne0$ and infinite spectra in potential time. The following includes an independent check of the geometry used in those reductions.

## Geometry from the flow

Write $F=u+i\chi$, $Y=B/|B|^2$, $H=|Y|^2=|B|^{-2}$. The forms $du,d\chi$ are initially local differentials with globally defined values. With $D=g'-N'\cdot x$, differentiation gives $\nabla\zeta=N/D$. Since $N^2=N\cdot N'=0$ in the complex bilinear product, $\Delta\zeta=0$ and $\nabla u,\nabla\chi$ are orthogonal of equal nonzero lengths. Thus $Yu=0$, $Y\chi=1$ and the projected equation is $Y\zeta=i/F'(\zeta)$. A unit direction $n$ of the real fibre is the inverse stereographic map of $\zeta$ from C7. In particular $n$ is constant on each such segment. All flows below stay in the compact invariant solid.

Here are details of the period argument, since a projected orbit in a compact set need not in general be closed. The period $T$ of $d\chi$ on a suitably oriented generator of $H_1(T_2)$ is positive. If all periods vanished, a bounded primitive would increase at unit speed. If the corresponding period of $du$ is $p$, the form $du-(p/T)d\chi$ is exact, so its primitive has bounded values along the flow. Its derivative $-p/T$ forces $p=0$. Use a global real $u$ and a global $\chi$ modulo $T$ on the solid.

For fixed $u,\chi\bmod T$ only finitely many $\zeta$ values occur. A finite cover of the compact solid by small connected coordinate patches suffices, since $F$ is locally invertible and the primitive agrees there up to a constant. Sampling a projected orbit at times $jT$ thus gives a repetition. Its least projected period $P$ is positive. Write $x=x_0(\zeta)+t n(\zeta)$ with $x_0$ the foot of the perpendicular from the origin. Since $n\cdot Y=0$, $dt/d\chi=-n\cdot dx_0/d\chi$ depends only on the projection. Drift per projected period must vanish by boundedness. Thus the physical orbit has the same least period. This period is locally constant. On a thin annulus about the simple projected orbit the form $\operatorname{Re}(F'd\zeta)$ is exact since its period there is zero. Its primitive is a submersion, with nearby leaves circles by transverse flow from the compact orbit. Their $\operatorname{Im}(F'd\zeta)$ periods coincide by closedness. Hence $P$ is common by connectedness. The free circle action has orientable surface quotient with boundary. Its fundamental group is a quotient of $\mathbb Z$, so only disk and annulus are possible. A circle bundle over an annulus is trivial here and has noncyclic fundamental group. Thus the quotient is a disk, an orbit generates $H_1$, and $P=T$. The potential section gives a global product.

Choose any straight segment inside $T_2$ over one projection and measure signed distance $s$ from one point on it. All these initial conditions have the same projected motion and constant relative offsets by the drift equation. If $X(\tau)$ is the flow through the origin of $s$, then
\[
 X_s(\tau)=X(\tau)+s n(\tau),\qquad
 H(X_s(\tau))=|\dot X(\tau)+s\dot n(\tau)|^2 .
\]
The subscript here denotes the initial label. The leading coefficient $a=|\dot n|^2=4/(|F'|^2(1+|\zeta|^2)^2)$ is strictly positive. In particular, setting
\[
 L(x)=\frac1T\int_0^T H(\mathrm{Fl}^Y_\tau x)\,d\tau,\qquad
 A(x)=\frac1T\int_0^T |Yn|^2(\mathrm{Fl}^Y_\tau x)\,d\tau ,
\]
$L$ is a smooth quadratic along each segment with leading coefficient $A>0$ constant along the segment. $TL$ is the least magnetic period. This derivation needs no global choice of a second line label.

For clarity, the earlier reductions in this chart are as follows.

* Time constancy of $H$ on the lines through three distinct points of a segment gives a time-independent quadratic by interpolation. Transverse segments through an open patch of the inner torus supply three such points in the resonant case. This gives $BH=0$ on an open set and then everywhere, so [edee85c6](../../../knowledge/graph/edee85c6.md) and compactness give the azimuthal field.
* The no-$M=0$ single-torus result is B′(a). The other mixed pair and the identical-spectrum conclusion follow by taking a frequency absent from one torus in the third divided difference, as in B′(b).
* For finite spectra, interpolation gives a trigonometric polynomial $a$ of uniformly bounded degree in $\chi$. The round metric $a|dF|^2$ has curvature one. The top mode of $2a^3$ in $a\Delta a-|\nabla a|^2+2a^3$ forces $a$ independent of $\chi$. The rotation reduction in B″ and the single-torus rank theorem [c88d7cfc](../../../knowledge/graph/c88d7cfc.md) then apply.

## Infinite spectra

Take any crossing of the inner torus at a value of $u$ regular on both section circles. The component of the fibre in $T_1$ there lies between two crossings of $S_1$, with a crossing of $S_2$ farther out on each side in the same component in $T_2$. On a small open interval $J$ of $u$ continue these four points smoothly on a fixed potential section. This is Step 0 of B‴. For each torus $j$, let $k_j^\pm(u)$ be real lifts of the phases in $H=f_j(\chi+k_j^\pm)$ at its two crossings. As in B1, $u_\sigma$ has opposite signs there since the fibre enters and leaves. The vacuum relation $k_{j,\sigma}=M_j T\alpha'_j/(2\pi\nu_j)$ has constant nonzero sign on each circle. Hence
\[
 \Delta_j=k_j^+-k_j^-,\qquad \Delta_j'\ne0\quad\text{on }J.
\]
No regularity of the phases in complex $u$ is needed.

Write $L_j=\langle f_j\rangle$ for the mean on torus $j$. Each is constant over its entire torus, also when the phase winds. The two inner crossings have equal $L$, and so do the two outer ones. Strict convexity gives a common midpoint at the vertex of the **same** quadratic. Measure $s$ from it. The crossings are now $\pm d(u)$ and $\pm D(u)$ with $0<d<D$, and
\[
 L_2-L_1=A(D^2-d^2)>0.                                             \tag{1}
\]
For the instantaneous quadratic the odd part is linear. Its differences at the two pairs therefore satisfy
\[
 f_2(\chi+k_2^+)-f_2(\chi+k_2^-)
   =R(u)\,[f_1(\chi+k_1^+)-f_1(\chi+k_1^-)],\qquad R=D/d>1.
\]
For each positive frequency $m$ in the common spectrum take the squared modulus of that Fourier coefficient. With $b_m=|\widehat f_{2,m}/\widehat f_{1,m}|^2$,
\[
 b_m\sin^2(\pi m\Delta_2/T)=R^2\sin^2(\pi m\Delta_1/T).            \tag{2}
\]
Integrate against any nonnegative nonzero smooth test function $v$ supported compactly in $J$. Both sine squares converge weakly to $1/2$ by changing variable to $\Delta_j$ and integrating the cosine, also with weight $vR^2$. Divide **after** integration. Along the unbounded common set of frequencies,
\[
 b_m\longrightarrow \frac{\int_J vR^2}{\int_J v}.
\]
The sequence on the left is the same for every test, every regular interval and every choice of crossings. Thus $R^2$ is a single finite constant $R_*^2>1$ everywhere these comparisons are made. This argument does not divide by a sine, estimate a small Fourier coefficient absolutely or impose any density on the spectrum.

At either inner crossing the derivative along the straight fibre satisfies
\[
 (n\cdot\nabla L)^2=4A^2d^2=\frac{4A(L_2-L_1)}{R_*^2-1}.              \tag{3}
\]
There is a nonempty open subset of the inner section circle where $du$ on the circle is nonzero. Otherwise the fibre direction would be tangent everywhere and a whole straight line would stay on a compact torus. This open subset is proper since $u$ has a maximum. Points over common regular values are dense in it by Sard's theorem and the local submersion property. Approach a boundary point of the subset through them. At the limit $du$ annihilates the tangent plane of $S_1$, since it also kills $Y$. Its kernel is spanned by $Y,n$, so $n$ is tangent to $S_1$. Since $L=L_1$ on $S_1$, the left side of (3) tends to zero. The right side has strictly positive limit by smoothness and $A>0$. This contradiction finishes the proposed extension.

Only constancy of the **ratio** is needed. No assertion about matching the signs of the phase differences or the nature of the complex singularities is involved. The argument permits flat extrema, multiple components of a fibre cut, and arbitrary gaps between successive nonzero Fourier modes.
