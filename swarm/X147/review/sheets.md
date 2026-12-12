# Continuation across the ellipsoidal cuts

**Referee addition, CLAIM for a separate check.** This addresses the proposal in [result.md](../result.md) after the review of X147. I use [proof.md](../proof.md) §§1–7, with the correction in [REVIEW.md](../REVIEW.md). The chart theorem in that report does not rely on this note.

Suppose a single-valued smooth field on a connected Cartesian open set solves $\operatorname{curl}B=\lambda B$ with the same real constant $\lambda\ne0$ and agrees on some open set with a regular germ of (3) of the [Letter](https://arxiv.org/pdf/2611.31603#page=2) reconstructed in X147. Equivalently for the argument, take a single-valued real analytic continuation of that germ. Smooth Beltrami fields here are analytic by the Helmholtz equation. I claim every compact connected smooth embedded invariant torus is an entire translated regular contour torus on one injective sheet. Thus crossing the cuts cannot supply a QS torus around another core. The domain need not contain the whole original tube. I also give the condition for continuation of a chosen germ through a focal curve.

## 1. The real cover and the field on it

Use exactly $X$ in §1 on

$$
0<R<2K,\qquad S\bmod 4K,\qquad \tau\bmod 4K_c .
$$

This map is proper since $|X|^2=\ell+\mu+\nu-1-m$. Its determinant away from the two degeneracies is $-(\ell-\nu)(\ell-\mu)(\mu-\nu)$ by analytic continuation. Their images are the two disjoint smooth curves

$$
\begin{array}{ll}
\ell=\mu=1 & X_1=0,\quad X_2^2/(1-m)+X_3^2=1,\\
\mu=\nu=m & X_2=0,\quad X_3^2/m-X_1^2/(1-m)=1 .
\end{array}
$$

Conversely on each curve the corresponding root is double by the cleared confocal polynomial. Off the curves this is a covering. Indeed the proper local diffeomorphism there has open and closed nonempty image in the connected complement. At generic points there are four lifts. The signs of $\operatorname{cn}R,\operatorname{cn}S$ can be chosen freely, after which $\operatorname{sn}S$ and the two signs for $\tau$ are determined by $X$. The two commuting involutions

$$
 a_R:(R,S,\tau)\mapsto(2K-R,S,-\tau),\qquad
 a_S:(R,S,\tau)\mapsto(R,2K-S,2K_c-\tau)
$$

preserve $X$ and generate all four lifts. They act freely off the degeneracies. To evaluate the field, unwrap $S$ to $\mathbb R$, adding deck translations $S\mapsto S+4nK$. This is still a covering, as can also be seen on simply connected evenly covered balls. Keep $\mathcal F,\mathcal G$ from X147 with the **original** base point. In particular there is no assumption that the formula for $B$ is periodic in $S$.

Deleting the two curves leaves the given connected open set path connected by local detours around the curves. Start in the sheet of the given germ. On the component over this punctured domain reached from it, the lifted physical field agrees with the explicit formula everywhere by real analyticity. Every point downstairs away from the curves has at least one such lift by path lifting. I use only lifts reached this way for field identities.

For clarity one may test single-valuedness on the punctured domain as follows. A change of lift has

$$
 x'=(-1)^p x+X_d,\quad y'=(-1)^q y+Y_d,\quad d\tau'=e\,d\tau,\quad
 e=(-1)^{p+q},\qquad p,q\in\{0,1\},
$$
$$
 X_d=2p\,\lambda d,\qquad Y_d=2q\,\lambda e_+ + 2n\lambda P_g,\qquad n\in\mathbb Z .
$$

Here $d$ and $e_+$ are the distances to $R=K$ and $S=K$ in §2 and $P_g$ is the $2K$ increment of $\mathcal G$. Also $H'-h_0=e(H-h_0)$, where $H'$ here denotes the weight at the new lift. For each lifted loop the test is

$$
 X_d+Y_d\equiv X_d-Y_d\equiv
 \begin{cases}0 & e=1,\\ \pi & e=-1\end{cases}
 \pmod{2\pi},
 \qquad
 a e^{-\lambda h_0}=b e^{\lambda h_0}\quad\text{if }e=-1 .
$$

Indeed the covector requires $L'=eL$. For $e=1$ the two cosine modes remain in place, possibly with reflected arguments. For $e=-1$ they interchange and so do the two exponential factors in $Z$. Independence of the two modes in $(x,y)$ and positivity of the amplitudes give exactly the test. Differentiating the identity for $L$ in $x,y$ recovers $T'=(-1)^q T$ and $N'=(-1)^p N$, which suffice for the other two components. An identity of germs for every loop gives path independence. In particular the label agrees on reached sheets, although the proof below can work locally without this test.

## 2. Focal behavior

As a reached lift approaches either degeneracy with bounded physical field, $L\to0$ because $F\ge L^2/D$. At the ellipse $N\to0$ as well, and at the hyperbola $T\to0$, by the diagonal metric. In the two cases respectively

$$
 L^2+N^2=\Delta^2+w^2\cos^2 x,\qquad
 L^2+T^2=\Delta^2+w^2\cos^2 y .
$$

Thus $\Delta\to0$ and $\psi\to w^2$ in both cases, even along a sequence of different lifts. At a specific preimage of the curve, $Z=0$. The necessary conditions for a branch to extend across it are equal amplitudes at $H=h_0$ and $\cos x(K)=0$ at the ellipse or $\cos y((2j+1)K)=0$ at the hyperbola, using the particular unwrapped $S$ for that branch.

These local conditions also suffice. Near the ellipse the two nearby inverse choices differ by $a_R$, and near the hyperbola by reflection about that odd multiple of $K$ paired with reflection of $\tau$ about its odd multiple of $K_c$. To see the local count, in the finite cover each focal point has two preimages by the displayed map. On the ellipse choose $\tau=0,2K_c$ and then $S$ is fixed. On the hyperbola choose $\tau=K_c,3K_c$ and then $S,R$ are fixed. Properness confines nearby lifts to neighborhoods of those two points. A deck symmetry exchanges the neighborhoods and the stated reflection pairs the two regular lifts within each one. These neighborhoods can be taken within single local $S$ charts. The reflection satisfies the loop test above exactly under the indicated conditions. Its two regular germs therefore define one field on a punctured ball. This field is bounded. The factor $\ell-\mu$ is comparable to $(R-K)^2+(\tau-\tau_f)^2$ at the ellipse, and $\mu-\nu$ to $(S-S_f)^2+(\tau-\tau_f)^2$ at the hyperbola, by nondegenerate extrema. The two relevant covariant coefficients vanish at least linearly in those displacements, uniformly along a short segment of the degeneracy. The remaining metric factor stays positive.

A bounded Beltrami solution on this punctured ball extends distributionally with the same curl and divergence equations. In integration by parts a tube of radius $\epsilon$ about a bounded length of curve has boundary area $O(\epsilon)$ and the missing volume tends to zero. The resulting Helmholtz equation gives an analytic extension. This argument concerns local continuation only. Different paths in a larger domain still have to pass the loop test.

## 3. Compact invariant tori

Let $T'$ be such a torus. It has points off the focal curves. At any of these use a reached lift. Lifted physical orbits are considered in the unwrapped coordinates.

* No such point has $s=\psi>w^2$. Follow its orbit in $T'$. It stays uniformly away from the focal degeneracies by boundedness and §2 above, since $s$ is fixed. Also $R$ stays away from $0,2K$ by bounded $|X|$. The lifted velocity is bounded by the metric, so the lift continues for all finite times, even with $S$ unwrapped. But $|N|\ge\sqrt{s-w^2}$ makes $\dot R$ of one sign bounded away from zero, impossible.
* If $s$ varies locally on a lifted patch, then a patch inside a single open phase cell with $0<s<w^2$ has varying $s$. Select an irrational formal level there by X147 §§5,7. Its full lifted orbit remains over $T'$ by exactly the boundedness argument just given. Its closure is the entire compact formal torus by the rescaled flow of §7. No point of that closure can project onto a focal curve. Every point projects into $T'$ by compactness, and the projection is a local diffeomorphism there. Thus the image is open and closed in $T'$. At the initial point the two lifted surfaces agree locally by equal dimension, contradicting variation.
* At a locally constant value in $(0,w^2)$ the same conclusion about the entire formal torus holds without irrationality. In that formal torus the portion over $T'$ in the reached component is open by local constancy on $T'$ and regularity of the formal level. It is closed because projection limits stay in the compact $T'$, the bounded field excludes focal limits, and the component is closed relative to the preimage of the punctured domain. Connectedness gives the whole contour torus. A locally constant zero is impossible by dimension.
* A complete formal torus avoiding focal points lies in one open strip $0<R<K$ or $K<R<2K$ and one strip $(2j-1)K<S<(2j+1)K$. Indeed its **full** $R$ and $S$ projection intervals are attained at **each** $\tau$. If they contained a cut value, choose $\tau=0$ or $\tau=K_c$, respectively, forcing focal contact. On the resulting strip the map is injective by the deck formulas. The translated center is interior. The single-leaf proof applies verbatim since $f,g>0$ and $\ell'_c\ne0$, and the projection intervals stay compactly inside that strip. A collar of the torus is on the same sheet. The density and regular relabeling argument also works there.
* It remains to exclude the case that every reached local patch off the curves has $s=w^2$. The ordered middle root $\mu$ is continuous on $T'$, including on the focal curves. It cannot be constant. An interior constant would put $T'$ in one smooth connected noncompact one-sheet hyperboloid, impossible by dimension and compactness. At $1$ or $m$ it would put $T'$ in a plane. The image therefore contains an interval. Choose an interior value $m<\mu_0<1$ avoiding the finitely many images of zeros of $\Delta(\tau)$. At every point of $T'$ there with this value, $L^2=\Delta^2>0$ on a reached lift, so $B^\tau\ne0$ and $\mu'(\tau)\ne0$. The section is a nonempty compact smooth curve, possibly disconnected. Lift it to the **finite** cover of §1. Its full preimage is compact and smooth, and $\tau$ is locally constant on it. Take an extremum of $R$ there. Even if this finite lift is not the chosen branch, a reached local lift differs only by deck transformations, which send $R$ to $R$ or $2K-R$. Thus it also has $dx=0$ and $dy\ne0$ on the section tangent. On this local curve $L$ is constant and nonzero. The first derivative forces $N=0$, so $\cos x=0$ and then $\cos y=0$ since $\Delta\ne0$. Both first derivatives of $L$ vanish there, whereas $L_{yy}=-L\ne0$. The second derivative along the regular curve gives the contradiction.

Thus even removable focal curves and loops with nontrivial sheet changes cannot produce another kind of compact invariant torus under these hypotheses. This does not treat an exterior equilibrium joined to the germ by changing the field equation.
