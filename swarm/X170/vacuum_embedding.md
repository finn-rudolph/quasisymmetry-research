# Finite Boozer embedding in vacuum and force-free collars

**CLAIM, internal proof.** In a smooth vacuum collar with jointly straight covariant and contravariant Boozer angles, if the Cartesian embedding is trigonometric in both angles on every leaf, **shear vanishes**. Neither a common degree bound nor a QS hypothesis is needed. Here vacuum on the collar need not extend to the axis. This covers a different angle choice from [hamada.md](hamada.md) and complements the active-pressure theorem in [embedding.md](embedding.md). Section 4 gives a restriction for nonzero force-free multiplier.

## 1. Normal evolution and the edge equations

Use the flux normalization and notation of [embedding.md, (1)](embedding.md). Suppose there is shear and pass to a smaller interval of fixed finite support as in [hamada.md, §1](hamada.md). Put
$$
 D=\omega\cdot\partial_y,\quad \omega=(\iota,1),\qquad
 E=\sigma\cdot\partial_y,\quad \sigma=(G,-I),\qquad C=G+\iota I\ne0 .
$$
The vacuum periods $I,G$ are constant. More generally in the force-free case $G'+\iota I'=0$ and $\sigma'=-I'\omega$. The radial covector component $K$ is constant on irrational leaves by $DK=0$, and on the interval by continuity. Translate the angle origins as functions of $s$ to set it to zero, possible since the periods are not both zero. This preserves the support. The cofactor formula for the vector dual to the magnetic one-form now gives
$$
                U=DX=X_s\times V,\qquad V=EX,\qquad U\cdot V=0 .        \tag{1}
$$
Indeed $H B=I X_\phi\times X_s+G X_s\times X_\theta$. The chart is oriented as in embedding.md.

Choose an irrational leaf. For an edge use the notation of [hamada.md, §2](hamada.md), and set
$$
 a=\omega\cdot k,\ b=\omega\cdot e,\ c=\sigma\cdot k,\ d=\sigma\cdot e,
 \qquad U_0=aP+bLP,\quad V_0=cP+dLP .
$$
Then $b\ne0,\ ad-bc\ne0$ and $V_0$ is not identically zero since the two endpoints are independent. Taking the doubled edge in (1) gives
$$
          P_s=\gamma V_0,\qquad U_0\cdot V_0=0
$$
with $\gamma$ rational in the edge variable. Decompose $\omega'=\alpha\omega+\beta\sigma$, $\sigma'=\delta\omega$ where $\beta\ne0$ by shear. Radially differentiate the last orthogonality relation. The terms proportional to $\gamma$ cancel by that relation and its $L$ derivative, giving
$$
                 (\beta+bL\gamma)V_0^2+\delta U_0^2=0 .                  \tag{2}
$$
For instance $(a+bL)V_0=(c+dL)U_0$ and the sum of the two undifferentiated-$\gamma$ products is $(2c+dL)(U_0\cdot V_0)$.

In vacuum $\delta=0$, so $V_0^2=0$ since $L$ of a rational function cannot be a nonzero constant. In particular $P\cdot V_0=LP\cdot V_0=0$ by the invertible coefficient matrix. With $Q=P^2$, this gives $cQ+d LQ/2=0$. If $Q=0$, the edge is on one null line: $LP$ is null for $d\ne0$ by $V_0^2=0$ and $P\cdot LP=0$. When $d=0$, the equation gives $P^2=0$ but a general null polynomial need not have constant direction. We treat that case separately below.

For $Q\ne0$, $d\ne0$ and $Q$ is a monomial $C_1 z^j$ with $c+jd/2=0$. Then $Y=z^{-j/2}P$ satisfies $Y^2=C_1,\ (LY)^2=0$. As in the edge lemma in hamada.md, only the coefficient at $j/2$ can be non-null and every other one lies on a common null line perpendicular to it.

## 2. The possible edge parallel to the kernel direction

When $d=0$ choose integral angles $(x,u)$ with $E$ proportional to $\partial_u$. Its direction is rational and constant. After dividing the magnetic direction by its nonzero $x$ component and rescaling the radial coordinate we may write
$$
      D=\partial_x+q(s)\partial_u,\qquad V=X_u,\qquad
      U=DX=X_s\times V,\qquad q'\ne0 .                             \tag{3}
$$
This normalization is possible since $E$ and the magnetic direction are independent. In fact if the old $x$ component is $\nu$ and $E=e_0\partial_u$, take $d s_{\rm new}/d s_{\rm old}=\nu/e_0$. The edge, or its opposite, consists of the highest positive $u$ harmonic $m$. Write
$$
            X=\sum_{|j|\le m}P_j(x)e^{iju},\qquad P=P_m .
$$
We show that $P$ has constant projective direction also in this case.

First $\deg_u V^2\le m$. To see this choose a component $V_i$ of top degree and put $\tau=(X_s)_i/V_i,\ Y=X_s-\tau V$. By the cross product equation the components of $Y$ are zero or signed components of $U/V_i$, so $\deg_u Y\le0$. Differentiate $U\cdot V=0$ with respect to $s$ and use $X_s=Y+\tau V$. The result is
$$
         (q'+D\tau)V^2+(D Y)\cdot V+U\cdot\partial_u Y=0 .          \tag{4}
$$
The terms with undifferentiated $\tau$ cancel by $\partial_u(U\cdot V)=0$. The last two terms have degree at most $m$, and $\deg_u(q'+D\tau)\ge0$ at an irrational leaf, as in [hamada.md, §4](hamada.md) by an arbitrarily small perturbation of the degree direction. This proves the degree bound. It extends throughout the sheared interval by density of irrationals.

Suppose now that $P,P_x$ are independent as vectors over the rational functions in $e^{ix}$. This persists in a subinterval. By descending induction **all positive coefficients $P_l$ are multiples of $P$ over that field**. We have $P^2=0$ from the bound just proved. At harmonic $m+l$ with $0<l<m$, terms involving two higher indices than $l$ in $V^2$ or $U\cdot V$ vanish by the induction hypothesis and $P\cdot P_x=0$. From the first coefficient get $P\cdot P_l=0$, and from the second
$$
                 l P_x\cdot P_l +m P\cdot (P_l)_x=0 .
$$
Thus $P_x\cdot P_l=0$ too. Their common orthogonal complement is spanned by $P$. This proves the induction.

At order $2m$ in (3) we have $P_s=f P$ for a rational $f$. Thus the radial derivatives of all positive coefficients are again multiples of $P$ (use a fixed nonzero component locally on the subinterval). At order $m$ the only surviving product is the mean radial derivative crossed with $i m P$. Hence
$$
                 P_x=i m\big((P_0)_s\times P-qP\big).
$$
Differentiate in $s$ and subtract $f$ times this equation:
$$
                f_x P=i m\big((P_0)_{ss}\times P-q'P\big).
$$
Since $P_0$ is real, pairing with $\bar P$ on real $x$ gives $\operatorname{Im} f_x=-m q'$. This is impossible for a rational function of $e^{ix}$, even if it has poles at some real $x$. Indeed the imaginary part is represented by a rational function on the circle by conjugating coefficients and inverting the variable, and a logarithmic derivative operator $i z\partial_z$ on a rational function cannot yield a nonzero constant. This contradiction handles the exceptional edge.

## 3. Balancing around a non-null vertex

All vacuum edges now have the conclusion of the edge lemma in [hamada.md](hamada.md). As there, at least one vertex must have nonzero square. By $V_0^2=0$ at that vertex its frequency is annihilated by $E$. Thus $E$ necessarily has rational direction even if the original collar does not contain the axis. There are exactly two non-null opposite vertices $K,-K$ on this line. Use coordinates (3) with $K=(D_*,0)$, $D_*>0$. The two chains between these vertices lie on conjugate null lines at their null vertices, and $X_K$ is a multiple of a real vector perpendicular to both. All this applies on a subinterval where $X_K^2$ stays nonzero. In fact $X_K$ is constant there. At either adjacent edge $P_s\times V_0=0$, and the first term of $V_0$ at the end $K$ is zero while its first **nonzero** term lies on that edge's null line. Therefore $(X_K)_s$ is parallel to each of two distinct lines and vanishes.

Choose fixed real axes with $X_K$ vertical, write $X=(X_1,X_2,Z)$ and $P_\pm=X_1\pm iX_2$, and again shrink to constant actual support for these components. In particular the support of each component of $X_s$ in this basis is contained in that of the corresponding component of $X$. Choose an irrational leaf. For degrees normal to $(1,t)$ in the open normal cone of $K$, the argument of [hamada.md, §4](hamada.md) gives some interior direction with
$$
              \deg (P_+)_u=\deg (P_-)_u=r\ge0,\qquad r<D_*.
$$
In this direction $\deg Z_u<r$ as well. Otherwise the top product $(D Z)Z_u$ in $U\cdot V=0$ has strictly greater degree than every horizontal product, impossible since $\deg D Z=D_*$ by the unique top term. Here and below degrees are for the chosen supporting direction unless varied explicitly.

Write $X_s=\tau V+(V\times U)/V^2$, which is legitimate by (3), and put $Y=(V\times U)/V^2$. In (4) we have $Y\cdot U=Y\cdot V=0$ and $D V=\partial_u U$. Hence
$$
                   (q'+D\tau)V^2=2Y\cdot D V.                    \tag{5}
$$
This yields $2r\le D_*$ since $\deg V^2=2r,\ \deg Y\le D_*-r$ and $\deg(q'+D\tau)\ge0$.

Conversely, the vertical component of $X_s\times V$ at frequency $K$ must be nonzero, equal to $(D Z)_K$. Its horizontal products use frequencies from $(P_+)_s,(P_-)_u$ or $(P_-)_s,(P_+)_u$. Both indices in a contributing pair must have nonzero $u$ coordinate since they sum to $K$. Hence $D_*\le2r$ and **there is a pair of off-line horizontal frequencies summing to $K$**, one from each sign.

To see that this pair is unique, perturb the direction slightly on either side so that the scalar degrees
$r_\pm=\deg (P_\pm)_u$
are each attained uniquely, keeping the strict inequalities $\deg Z_u<\min(r_+,r_-)$ and $r_\pm<D_*$. Then $\deg V^2=r_++r_-$. In (5) the numerator $(V\times U)\cdot D V$ has degree at most $D_*+r_++r_-$. This follows by expanding in the three component coordinates $+, -, Z$: the two differentiated $u$ columns $V,D V$ use distinct components, whose degree sum is at most $r_++r_-$. Thus (5) gives $r_++r_-\le D_*$. Every pair of off-line horizontal frequencies summing to $K$ must still attain equality, so there is exactly one pair $A,B$, with $A$ from the plus component. There is no vertical-vertical pair with nonzero $u$ coordinates summing to $K$ by the strict degree bound.

Finally in $U\cdot V$ at frequency $K$ only that pair survives, with coefficient
$$
             -\tfrac12 A_u\,\big(\omega\cdot(B-A)\big)
                          (P_+)_A(P_-)_B ,
$$
where $\omega=(1,q)$ and $B_u=-A_u\ne0$. It is nonzero by irrationality, contradicting (3). This proves the vacuum result.

## 4. Nonzero force-free multiplier

There is another obstruction even when $\delta=-I'\ne0$. Let the collar be sheared, force-free and have a finite double spectrum in Boozer coordinates on each leaf. On some subinterval of fixed support with $I'\ne0$ there is a **constant nondegenerate real symmetric matrix $S$** such that
$$
                    \omega^{\mathsf T} S \sigma=0,\qquad
                 \sigma^{\mathsf T} S \sigma=\mathrm{constant}\ne0 .
                                                                    \tag{6}
$$
In particular the two covariant periods must follow a centered conic. The projective direction of one pair of components determines the other by a fixed fractional linear transformation. Also at least one edge of the embedding polygon must have all its vector coefficients on one null line. Degenerate edges with varying scalar coefficients along this line are not excluded by the following argument.

To prove it, shrink further to avoid the finite resonances of both directions with all nonzero indices and doubled edge indices used below. This is possible since $\sigma'=\delta\omega$ so both projective directions vary. In particular $b,d\ne0$. On each edge write $Q=P^2$. Solving the angular equation in §1 gives
$$
 U_0^2=\frac{ad-bc}{d}\left(a Q+\frac b2 LQ\right),\qquad
 V_0^2=-\frac{ad-bc}{b}\left(c Q+\frac d2 LQ\right).               \tag{7}
$$
If $Q=0$, the usual null-line conclusion follows since $bd\ne0$. If $Q\ne0$, both expressions are nonzero Laurent polynomials and their ratio is finite and nonzero at zero and infinity. By (2) its values there have to agree: $L\gamma$ cannot have nonzero constant Laurent coefficient at either end. In (7) equality of the two end ratios forces the smallest and largest exponent of $Q$ to coincide by $ad-bc\ne0$. Thus $Q=C_1 z^j$. Then $L\gamma=0$ and
$$
        \beta=\delta\,\frac{(\omega\cdot e)(\omega\cdot h)}
                                {(\sigma\cdot e)(\sigma\cdot h)},
                \qquad h=2k+j e .                                \tag{8}
$$
Some such edge exists since otherwise there would be a common null line around the polygon, impossible by reality. Choose a subinterval with a fixed such $j$ and edge. Taking the logarithmic derivative of the nonzero real ratio
$$
               K=\frac{(\omega\cdot e)(\sigma\cdot e)}
                         {(\omega\cdot h)(\sigma\cdot h)}
$$
gives zero by (8), $\omega'=\alpha\omega+\beta\sigma$, $\sigma'=\delta\omega$. Now $S=e e^{\mathsf T}-K h h^{\mathsf T}$ is constant and nondegenerate since $e,h$ are independent. This proves the first equation in (6). Differentiation gives the second, whose value cannot be zero since $\omega,\sigma$ are independent.

Here is the additional polygon restriction. Suppose **every** edge has $Q\ne0$ on an interval. Then all the constants $\gamma$ in §1 agree by looking at a shared vertex, since $\sigma$ does not annihilate its frequency. Opposite vertices are conjugate, so $\gamma$ is purely imaginary. Thus $Y=X_s-(\gamma/i)V$ is real with support strictly inside the polygon $\mathcal P$ of $X$. Also $Y\times V=U$. If $Y$ is nonconstant let $\mathcal R$ be its centrally symmetric convex support, possibly a segment. At every edge normal of $\mathcal P$ where $\mathcal R$ has positive supporting degree the leading vector of $Y$ must be a rational scalar multiple of the edge of $V$. Since $V_0^2$ is a nonzero monomial by (7), that scalar is Laurent polynomial in the edge variable after removal of an overall character. For example use the dot product with $V_0$ divided by $V_0^2$. Thus this face of $\mathcal R$ has length **at least** that of the corresponding edge of $\mathcal P$. Here all coefficients of $X$ survive in $V$ by the finite nonresonance choice.

A nontrivial segment is impossible, since at a normal where its degree is positive its exposed face is a point. For a polygon this forces perimeter at least that of $\mathcal P$, impossible for a strictly interior convex polygon (integrate the widths over unoriented directions). Hence $Y$ is constant in the angles. But every nonzero frequency of $X$ would then satisfy
$$
            (\omega\cdot k) X_k=(\sigma\cdot k)\, Y\times X_k,
$$
impossible since the real skew matrix has no nonzero real eigenvalue. This proves the polygon restriction. All the conclusions in this section are necessary conditions, not a resolution of the centered-conic case.
