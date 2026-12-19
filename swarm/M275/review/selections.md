# A consequence for isolated shrinking tori

This is a referee extension of M275 O9.11–14. The argument below works one torus at a time. In particular it uses neither the extension of a circle field nor a common period lattice across the selected tori.

Assume the smooth Euclidean equilibrium, nonzero field, closed embedded magnetic axis and regular nested label of the brief. Require Boozer QS only on a sequence of levels tending to zero. The classes can vary. Orient the core by $B$. On each selected torus write $b=|B|$, $\beta=B^\flat$, let $K$ be the primitive angular translation with velocity $(N,M)$ in the chosen coordinates, put $C=\beta(K)$ and let $m$ be its signed degree along the core. Then

1. $b=B_0$ is constant on the core, $dp=0$ there, and $\nabla b=B_0 k$ there for the curvature vector $k$. On all sufficiently small selected tori, $m\ne0$ and $|C|$ has a uniform positive lower bound.
2. Write $R_i=\max_{D_{t_i}}\operatorname{dist}(\cdot,\Gamma)$ and $r_i=\min_{S_{t_i}}\operatorname{dist}(\cdot,\Gamma)$. If $k$ has a zero then $r_i=O(R_i^2)$. In particular a subsequence with $r_i/R_i^2\to\infty$ suffices for nowhere-zero curvature.
3. If the curvature has no zero, then eventually $|m|=1$, and the linking of a positively parametrized $K$-orbit with the core is $m\operatorname{SL}(\Gamma)$. Thus $(M,N)=\pm(1,\operatorname{SL}(\Gamma))$ in positive meridian and positive zero-linking longitude coordinates, using the core orientation above. Also $2\pi C=m B_0 L+O(R_i)$ where $L$ is core length.
4. Another sufficient condition for part 3 is that the covectors $d(b\circ\Phi^B_t)$ at one core point have rank two as $t$ varies. Here $\Phi^B$ is the magnetic flow. No analyticity or nonflat defining label is needed.

## Proof

Use an ordinary small tube and its nearest-point longitude. The inclusion of any sufficiently small enclosing leaf into the punctured tube induces an integral homology isomorphism in degree one. Indeed that leaf and a smaller standard tube boundary cobound in the punctured tube, so projection onto a standard two-torus has degree $\pm1$. This is the determinant on first homology by the cup product. In particular every angular orbit represents a nonzero primitive class in the punctured tube. All these assertions include possibly knotted cores. The regular boundary of $D_t$ is $S_t$.

On each selected torus the smooth coframe pulls back to constant independent forms, so the inverse chart is smooth by integrating its differential. The form $\beta$ is closed on that surface, hence $J$ is tangent and pressure constant there. Pressure is constant on the core by $Bp=0$. Opposite normal rays meet every sufficiently small selected level by continuity after setting $s=0$ on the core. Thus all normal derivatives of pressure vanish there. The normal part of $\nabla b$ is $b k$ by force balance. At a curved point opposite principal normal rays therefore give different strengths on every sufficiently small leaf.

Here is a local substitute for the turning theorem and the long-strand Stokes estimate in O9.14. Where $db$ and $\beta$ are independent there are smooth box coordinates $(b,a,v)$ with
$$\beta=P\,da+Q\,db,\qquad P>0.$$
Indeed straighten the nonvanishing field $\nabla b\times B$ using a transverse rectangle with $b$ as one coordinate. Along every angular orbit inside the box,
$$ da/d\tau=C/P . $$
If both the axial derivative of $b$ and $k$ were nonzero at a point, take such a box there in which the core is a graph over $b$. On a fixed middle range of $b$, a shrinking solid avoids the lateral walls, by compactness and embeddedness (take the box closure in a larger chart). Take a point of the selected torus tending to that point. Its whole orbit must stay in the box since $b$ is fixed. For $C\ne0$ this contradicts monotonicity of $a$. For $C=0$ the orbit would be an embedded circle in a coordinate line. Thus $b$ is constant along every curved arc.

Choose a smaller box on one curved arc. Since $\beta(\hat t)=b>0$, $a$ increases along the core there. Shift $v$ by a function of $a$ so the core is $b=B_a,v=0$ in this box. A selected point on the positive normal ray at the middle of the arc has $b>B_a$. Its orbit cannot stay in this box. Otherwise it contracts in the rectangular slice of that strength, disjoint from the core, contradicting primitivity. Shrinkage prevents exit through the $v$ walls and $b$ is fixed. Thus before time $2\pi$ the orbit covers a fixed positive interval of $a$. The formula above with $P$ bounded below proves the asserted lower bound on $|C|$.

If $m=0$ the class must be a signed meridian. A regular longitude value on the torus gives a transverse flat normal disc by Sard. Its intersection with $D_{t_i}$ contains the centre and lies in radius $R_i$. The total oriented boundary is a meridian in the punctured tube by removing a tiny central disc. Closedness on the torus and Stokes give
$$2\pi |C|\le \pi R_i^2\sup |J|,$$
a contradiction for small $R_i$. Nonzero degree now gives axial constancy directly. Each orbit meets every normal disc, and the oscillation of $b$ on the core is bounded by twice the modulus of continuity of $b$ at distance $R_i$. This proves part 1.

At a zero of $k$ the disc's oscillation from $B_0$ is $O(R_i^2)$ by Taylor. The orbit through the positive ray at a curved point differs from $B_0$ by at least $c r_i$ and meets that disc. This proves part 2.

When $k$ has no zero, use the global coordinates $(l,b-B_0,v)$ where $l$ is arclength and $v$ is binormal displacement. The normal derivative $B_0|k|$ is uniformly positive. Take the orbit on the positive ray as above. It is an embedded essential circle in the strength annulus, so has degree $\pm1$ there (identify the annulus with a planar ring and take the index about the hole). In the annulus its homology class is that of $m$ copies of the normal push-off, with no core intersections. This gives the linking and extends to all the orbits on that torus by translation. To compare circulations, close the strip between this curve and the parallel $v=2R_i$ in the same annulus. Its parameter area is at most $3LR_i$, independently of curve length. Stokes with bounded pullback of $d\beta$ gives an $O(R_i)$ difference. The parallel differs in $C^1$ from the core by $O(R_i)$ by smoothness, giving part 3.

For part 4 the span of the history differentials has constant rank along the axis, by translating time. Each annihilates $B$ there. Near each axis point take two independent measurements $b_1,b_2$ and solve
$$\beta(V)=1,\quad db_1(V)=db_2(V)=0.$$
This defines a smooth local field, equal to $B/B_0^2$ on the core. It equals $K/C$ on every sufficiently small selected torus in the chart, since $[K,B]=0$ on that torus and $K b=0$. In particular $Vb$ vanishes there. Its entire first differential vanishes on the core, by the normal-ray argument and axial vanishing. Hence $L_V db=0$ along the core. Local flow transports $db$ invertibly along it. A zero propagates around the core, impossible at a curved point. This proves the claim without gluing off the selected tori.

This conclusion leaves open whether the analytic identity (E) of 9f1389bc must hold off the selected leaves. A common primitive class on a sequence alone supplies no control of a transverse derivative of the angular condition.
