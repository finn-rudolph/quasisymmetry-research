# Three checks beyond the M189 statements

These are **referee CLAIMs** for a fresh reader. The verdicts in [REVIEW.md](../REVIEW.md) do not require these extensions. Use the notation of [M189](../proof.md). Normalize the rotation to least period $2\pi$ away from its axis.

## 1. Analyticity of the free action, including zeros of the cross product

Let $K$ be a smooth, nowhere zero, divergence-free generator of a free circle action of period $2\pi$ on a connected open region in $\mathbb R^3$. Suppose it annihilates analytic $F,G$ and $X=\nabla F\times\nabla G\not\equiv0$. **Then $K$ is analytic everywhere in the region.**

First $X$ is parallel to $K$ wherever $X\ne0$, and this set is dense. Near any point pick $i$ with $K_i\ne0$. Then $X_i$ is a nonzero analytic germ, and
$$
 X_j=X_i(K_j/K_i).
$$
A smooth quotient of analytic germs by a nonzero germ is analytic. Indeed, choose a real linear direction regular for the divisor by its first nonzero homogeneous term. Divide analytically in that direction. In formal series the smooth Taylor quotient gives zero remainder, so uniqueness forces the analytic remainder to vanish. The quotients agree by continuity from the complement of the zero set. This uses the convergent and formal versions of [Hauser, Classical Weierstrass Division Theorem](https://homepage.univie.ac.at/herwig.hauser/Publications/hauser%20bams%20classical%20artin%20approximation%202017.pdf#page=18).

Thus $V=K/|K|$ is analytic, using the fixed local sign of $K_i$. For the flow $P_t$ of $V$, let $L(x)$ be the time for one circuit. It is smooth since it equals the integral of $|K|$ over one $K$-period. It is analytic too. Take a local analytic coordinate $u$ with $Vu\ne0$ at the base point. The equation $u(P_t x)=u(x)$ near one full turn has a unique analytic solution for $t$ near that period, and continuity identifies it with $L(x)$. No global section is needed.

Write $K=bV$, $b>0$. From $\operatorname{div}K=0$ we have $V\log b=-\operatorname{div} V$. Therefore
$$
 2\pi=\int_0^{L(x)}\frac{dt}{b(P_t x)},\qquad
 b(x)=\frac{1}{2\pi}\int_0^{L(x)}
     \exp\left(\int_0^t(\operatorname{div} V)(P_r x)\,dr\right)dt .
$$
Analytic dependence of the flow through a compact time interval gives analyticity of this integral, for example by rescaling to fixed integration limits and using a common complex neighborhood locally. This proves the assertion, including at a zero of $X$ or $B\cdot K$.

**Application before circularity.** For the analytic angular filling take $F=|B|^2$, $G=BF$. On $X\not\equiv0$ the assertion applies by [5a3f3149](../../../knowledge/graph/5a3f3149.md). In the other case M189 §2 through (iv) ⇒ (ii) ⇒ (iii) gives $B\parallel K$ everywhere. By (1.3), $A$ is constant and $K=A B/F$, also analytic. Neither step needs circularity, propagation, or the azimuthal classification. Thus $A,\eta,\Psi,h,r_h$ are analytic as well, using local integration for $\Psi$ and the orbit integrals for the averages and $r_h$. With a circular axis, Lemma F now gives $K=R$ directly on the whole connected solid. This route to Theorem A can even omit Input 2.

If $G\not\equiv0$, $\Psi$ is nonconstant. On an analytic transverse disk through a core point choose a ray on which its first nonconstant Taylor term is nonzero. The restriction has nonzero derivative for all sufficiently small positive distances. Every small torus meets that ray, and $\eta=a\,ds$ with $a$ a leaf constant. Hence $d\Psi\ne0$ on the punctured small tube. On the disk $d\Psi$ restricts to a form with an isolated zero, since it annihilates the transverse action. The [Łojasiewicz distance inequality](https://arxiv.org/pdf/1708.09775#page=6) gives the power lower bound of the review. The same ray also shows that $\Psi-\Psi_0$ is strictly signed on that punctured tube.

Even at a **regular** leaf where $a=0$, the leaf foliation admits a local analytic label. Write $\Psi=f(s)$ near $s_0$. The order $d$ of $f-f(s_0)$ is finite, since otherwise $\Psi-f(s_0)$ would be flat at a point. In analytic coordinates with $s_{x_1}\ne0$, $\partial_1^{d-1}(\Psi-f(s_0))$ vanishes along the leaf and has nonzero normal derivative there. It gives an analytic transverse coordinate $v$ vanishing on the leaf. Then $\Psi-f(s_0)=v^d U$ for an analytic unit $U$ by Taylor expansion along that leaf. The label $v|U|^{1/d}$ is analytic and regular, with the original local plaques as levels. Its sign distinguishes the two sides. This does not force the supplied label $s$ to be analytic.

## 2. Generator on the single torus and the zero-pairing example

Suppose a compact smooth invariant torus $S$ in the setting of Corollary D is already known to be rotational. The following argument uses only this conclusion, $[R,B]=0$, and the angular hypothesis. Both $R$ and $K$ are nonzero there. Then **$K\parallel R$ on $S$, and $K=\pm R$ whenever $A=B\cdot K\ne0$**, irrespective of the ambient rank on $S$.

In fact where $d_S F\ne0$, both are in its one-dimensional kernel. If $B$ is transverse to $K$ on $S$, every $B$-line hits that set, since $B/F$ advances the primitive phase at constant nonzero speed. Both fields commute with $B$, so parallelism propagates along each line. Otherwise $B\parallel K$ on the entire torus and all lines close. The projection of $B$ to the circle $S/S^1_R$ has a zero where $d_S F\ne0$. All its orbits are periodic or stationary, forcing the projected field to vanish identically. This also gives parallelism. For $A\ne0$, use $R=\chi K$, $\chi=B\cdot R/A$, constant on every rotation circle. The two least periods give $|\chi|=1$.

For $A=0$, $B$ follows the meridians. With a rotation-invariant surface density $\nu$ in the joint Boozer coframe $(\alpha|_S,\iota_B\nu)$, both forms are invariant. Consequently $R$ has constant components in the period angles, giving $K=\pm R$. But a noninvariant density really can give a different speed, even in vacuum.

In the half-plane $(\rho,z)$ take the circle $(3+\cos t,\sin t)$ with outward unit normal $n$. Solve
$$
 u_{\rho\rho}-u_\rho/\rho+u_{zz}=0,\qquad
 u|_{\rm circle}=0,\qquad u_n=\rho\,b(t),\quad b(t)=2+\cos t .
$$
There is a single analytic solution on a thin annulus by [Cauchy–Kowalevski](https://sites.math.rutgers.edu/~zchan/517/cauchy.pdf#page=1) in signed normal coordinates. The normal second derivative has coefficient one, and uniqueness glues the periodic local solutions. Revolve the annulus and put $B=\nabla u\times\nabla\phi$, $\phi$ geometric azimuth. Directly, $\operatorname{div}B=0$ and the curl has only azimuthal component $-(u_{\rho\rho}-u_\rho/\rho+u_{zz})/\rho=0$. On the central torus $B=b(t)\partial_t$, so it stays nonzero in a thinner collar. Also $F=b^2$ there. At $t=0$, $F_t=0$, $G_t=b F_{tt}\ne0$ and $F_n=-2F$ by the normal component of $\nabla_B B=\nabla F/2$. Hence the ambient wedge is nonzero there and by analyticity nonzero on a dense subset of the torus.

Choose a positive nonconstant analytic $g(\phi)$ of mean one. Use the regular magnetic label $s=u/g(\phi)$ in a small collar. Indeed $Bu=B\phi=0$. The pressure is constant. On $s=0$ the two forms are $b(t)\,dt$ and $\pm g(\phi)\,d\phi$ since $|\nabla s|=\rho b/g$. The period angles have differentials $b(t)\,dt/2$ and $g(\phi)\,d\phi$ up to orientation. The varying strength is a function of the first angle alone, and $K=\pm R/g(\phi)$. This is a single selected torus with purely meridional magnetic direction in the coframe convention of [X162 §1](../../X162/geometry.md). It supplies no angular band for the altered label.

## 3. Dropping the rank condition for a supplied leaf of a filling

Let an analytic equilibrium have the smooth filling of [da88e81d](../../../knowledge/graph/da88e81d.md) without its shell hypothesis. Assume $[R,B]=0$ and one **supplied** leaf is angular QS. Then that leaf is rotational even without the wedge hypothesis of Corollary D.

It remains to consider $dF\wedge dG\equiv0$. Near a point of that leaf with $d_S F\ne0$, $G$ is locally a function of $F$. Thus every $(B/F)^j F$ is locally a function of $F$. A transverse angular leaf would contradict [9f1389bc, item 6](../../../knowledge/graph/9f1389bc.md), which excludes rank at most one on an open set in this filling. In the remaining case $G=0$ on the leaf, hence on a neighborhood by the interval of $F$-values there. Continue analytically. Nonconstant strength persists on nearby leaves. Their straight lines must be rational, with constant primitive direction by continuity, and $BF=0$ gives the resonant angular form on the whole band. By [b018fce0](../../../knowledge/graph/b018fce0.md) we have $|R'|^2 B=cR'$ there for one rotation $R'$ and $c\ne0$. The identity extends to the connected domain and excludes the axis of $R'$ there by local boundedness. Since $RF=0$, $R$ preserves squared distance to that line. This polynomial identity holds on all of space, so the line is invariant and must be the axis of $R$. Every compact invariant torus in the domain is therefore rotational.

Consequently, once the analytic shell theorem gives field symmetry, **every angular QS torus** in the same connected analytic domain is rotational. Indeed we have either the azimuthal identity or the ambient wedge hypothesis, so the other tori need no prescribed labels. No conclusion for arbitrary off-shell invariant tori follows in the latter case.
