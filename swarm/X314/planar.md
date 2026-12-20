# Congruent planar trajectories, arbitrary profile and family of planes

**Theorem D. CLAIM for review.** Work in the analytic filling of [the brief](BRIEF.md), allowing a symmetry. Suppose the magnetic trajectories are individually planar on some nonempty open set (equivalently the determinant in [X169 planar](../X169/planar.md) vanishes there). Suppose on one transverse angular QS torus the trajectories are congruent in **magnetic flow time**, after alignment by the angular phase. That is, use a primitive phase circle as section, and flow in ordinary time from that circle. The resulting parametrized curves are to agree up to Euclidean motions. No common pivot, fixed body rates, algebraicity, convexity, or Fourier condition is imposed.

Then a physical rotation preserves the selected torus and commutes with the analytic field on the connected domain. The conclusion asserts no preservation of freely chosen labels off this torus. Thus a pair in either version cannot have even one such transverse member in a planar-line filling. For a resonant member no congruence is needed by [X169 planar](../X169/planar.md), which gives the stronger azimuthal conclusion.

The proof below finishes the congruent case left open by [X169 §1](../X169/result.md). The reduction to congruence from a common speed on planar trajectories remains a separate question.

## 1. Reduction and zero pressure gradient

By [X169 linked](../X169/linked.md) the planar hypothesis continues and forces closed lines and linking of magnitude one on the transverse alternative. The trace has the representation of [X169 tilt](../X169/tilt.md). Retain the notation, normalization and first equations (1) of [planar-jet.md](planar-jet.md). In proving symmetry assume to the contrary that the trace is not rotational. By [X169 tilt](../X169/tilt.md), [pivot](../X169/pivot.md), [algebraic](../X169/algebraic.md), [ellipse](../X169/ellipse.md), $h$ varies projectively, $g$ is nonzero somewhere, and the profile has irreducible plane degree at least three. In particular no nonzero polynomial of degree at most two vanishes along it. Also $b$ is nonzero somewhere since $g\delta-w\beta$ cannot vanish with $g\ne0$ and independent $\beta,\delta$.

If $d=0$, the data $(\lambda,b,d)$ span at most two dimensions by [X169 degree §1](../X169/degree.md), using the two equations at a maximum of $r$. Their span has the same dimension as the span of $\Phi$ modulo constants, by $\Phi'=-W(\lambda+b\cdot V)$ and linear independence of the three functions $1,V_1,V_2$. Indeed an affine relation for $V$ puts all tangents through a fixed point or makes them parallel. The former fails at a farthest point, the latter by closure and regularity. Rank zero is impossible because $\Phi$ has poles at stationary radii. Rank one is excluded by [planar-jet §3](planar-jet.md), rank two by [planar-rank](planar-rank.md) and [planar-pencil](planar-pencil.md).

## 2. A bounded coordinate in the first variation equations

Suppose now $d\ne0$ and first assume $1,V_1,V_2,p_*^2$ independent. I give an algebraic argument that bypasses any rank split.

Choose a fixed regular angular arc, subtract the value at a fixed point of that arc from $\Phi$ by gauge, and take scalar primitives there. Thus $\Phi$ is a linear function of the four entries $(\lambda,b,d)$ with values in a space of functions of $\theta$. It is injective even modulo constants by the stated independence. The first equations
$$
          Z=h\Phi+G,\qquad b=[h,G],\qquad d\ \text{fixed}           \tag{1}
$$
are finitely many polynomial equations for the coefficients of $h,G,\lambda,b$. Indeed use coordinates in the finite span of $Z$, affine functions, and all their required products with the four fixed primitives. This argument works even for a nonalgebraic orbit. Complexify this finite polynomial system.

On its entire solution set, the coordinate $g=h(0)$ is bounded. To prove this, consider any sequence with norm $H=\|h\|\to\infty$ in coefficient coordinates and put $E=\|(\lambda,b,d)\|\ge |d|>0$. Pass to subsequences so $h/H$ and $(\lambda,b,d)/E$ have nonzero limits $L,e$ respectively. Then $G/(HE)$ converges to the affine function $M=-L\Phi_e$ by (1). Here $\Phi_e$ is the fixed primitive with data $e$. Convergence in this finite-dimensional function space gives convergence of coefficients, and $L,M$ are independent because $\Phi_e$ is nonconstant. But $[L,M]=0$ by division of the bracket relation by $H^2 E$. Thus $L,M$ are homogeneous linear forms through the polar origin with independent linear parts. In particular the matrix of the two linear rows of $h/H,G/(HE)$ stays invertible with bounded inverse. The equality
$$
      J^{-1}b=g\,G_{\rm lin}-G(0)\,h_{\rm lin}
$$
now gives $g=O(1/H)$ on that subsequence. This rules out any sequence with $|g|\to\infty$. It also rules out unbounded $h$ at fixed $g\ne0$.

For completeness a bounded polynomial coordinate on a complex affine algebraic set has finite range. Here is an elementary elimination proof. Rename the coordinate $z$. If its range were infinite the defining ideal after extension to $\mathbb C(z)$ in the remaining unknowns would be proper, since a unit representation would clear to a nonzero polynomial in $z$ in the original ideal. A finite Gröbner basis over this field remains a Gröbner basis generating the specialized ideal and retaining all leading monomials outside a finite set of $z$. This follows by clearing the finitely many denominators and leading coefficients in the basis, representations in both directions, and reductions of its pair polynomials. Thus the ideal stays proper for all but finitely many complex $z$, with a complex zero by the weak Nullstellensatz. This contradicts boundedness.

Consequently $g$ has finite range and is constant on the connected physical family. It must be nonzero by §1. On the slice with this fixed $g$, $h$ is bounded as just shown, so the same argument gives finite range to each of its coefficients. They too are constant, contrary to projective variation.

## 3. Dependent support functions

It remains to exclude
$$
                p_*^2=\alpha+B\cdot V,\qquad B\ne0                \tag{2}
$$
in the varying case. The vector $B$ here is a fixed plane vector. Use axes with $B=(b_*,0),\ b_*>0$. Put $\nu$ for the outward unit normal, $T_\nu=J\nu$, $p=q\cdot\nu=p_*>0$, $v_*=q\cdot T_\nu$. Strict star-shapedness holds by the pivot normalization. Since $V=\nu/p$, at normal angle $\sigma$ one has
$$
 p^3-\alpha p=b_*\cos\sigma,\qquad
                  (3p^2-\alpha)v_*=-b_*\sin\sigma .                \tag{3}
$$
The second follows by differentiating in arclength and cancelling curvature, then continuing by density. The normal covers the circle, so $\alpha>0$. At an extremal radius $v_*=0$ and thus $\sin\sigma=0$. The maximum radius is the positive root for $\cos\sigma=1$, since this is the largest possible value of $p$ and the point with that normal has $v_*=0$. At this point the root is simple and the curve is locally given by $q=p\nu+p_\sigma T_\nu$ with $p$ even in $\sigma$, hence is reflection symmetric about the first axis. Indeed the parametrization by $\sigma$ is regular there: differentiating this formula in arclength gives $(p+p_{\sigma\sigma})\sigma_\ell=1$. Thus the polar $r'''$ is zero there. By [X169 pivot (3)](../X169/pivot.md), $b$ in (1) is along the first axis on every line since $\mu>0$ at the maximum.

The same maximum gives
$$
         \lambda+b\cdot V+d p_*^2
             =\lambda+d\alpha+(b_x+d b_*)V_x .
$$
We record a further elementary consequence of the support equation to control these two coefficients. At $3p^2-\alpha\ne0$ the plane coordinates are
$$
 x=\frac{2s^2(s-\alpha)+b_*^2}{b_*(3s-\alpha)},\qquad
 y=\frac{2p^3\sin\sigma}{3s-\alpha},\qquad s=p^2 .
$$
In this section $s$ denotes squared support, not section parameter. Also $Z=p/v_*$ so
$$
   y Z=-2s^2/b_*,\quad
   y^2=4s^3\big(b_*^2-s(s-\alpha)^2\big)/(b_*^2(3s-\alpha)^2).
                                                                    \tag{4}
$$
Now take any physical member and substitute $\Phi=(Z-G)/h$ into its angular differential equation
$$
      d\Phi=-(1+Z^2)
       \big(\lambda+d\alpha+(b_x+d b_*)(s-\alpha)/b_*\big)\,d\theta ,
     \qquad d\theta=(x\,dy-y\,dx)/(x^2+y^2).                       \tag{5}
$$
This is a rational differential identity in $s,y$ subject to (4). It holds on a real arc where $s$ varies, hence in the function field. Indeed the expression for $y^2$ has a zero of odd order three at $s=0$ and is not a rational square. At that point use $s=z^2$. Then $x=-b_*/\alpha+O(z^2)$, $y$ has order three, and $Z$ has order one. In particular $d\theta$ is of order at least two in $z$. The right hand side of (5) has order at least two, so the meromorphic function $\Phi$ is constant modulo $O(z^3)$. But $h,G$ are constant modulo $O(z^2)$, and $Z=h\Phi+G$ cannot have order one. This contradiction rules out (2) and completes the proof.

The analytic extension from trace to field is [X169 unique](../X169/unique.md); in particular the rotation is a physical ambient rotation, not merely a local coordinate symmetry.
