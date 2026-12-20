# Rotation of the strength and a current zero

**CLAIM. Proposition 4.** In an analytic filling as in [A](rotation.md), let $K$ be a Euclidean Killing field preserving total pressure $Q$ on an open subset. Then the rotation defect $D=[K,B]$ vanishes along every complete regular trajectory with $J=0$ along it. In vacuum $K$ commutes with the field throughout, with **no** QS assumption or further hypothesis. More generally, if $p$ is constant, all lines close and $J$ vanishes even at one point of the solid (including the axis), then $K$ commutes with $B$ throughout, again without QS.

The conclusion in these assertions is the Lie bracket. Under the additional assumption of one angular QS torus, [Theorem E](lines.md) gives rotation preserving that torus and the field, and with two it preserves both selected levels. Without knowing the dynamics, no general preservation of arbitrary auxiliary flux labels is asserted.

## 1. One orbit

Put $L=B\cdot K$. The identities in A (1) apply to any Killing field. In particular $B L=0$ and $D=\nabla L+J\times K$. Thus on the indicated orbit
$$
                  B(K L)=-D L=-|\nabla L|^2.
$$
The orbit is recurrent by the closed coframe on its torus, so the nonincreasing function is constant. Thus $D=0$ there. This is also the Killing-field case of the Jacobi calculation in [X170, jacobi §1](../X170/jacobi.md), with the Jacobi solution given by $K$. In vacuum, vanishing on all regular tori suffices by continuity.

## 2. A neighborhood of a current zero when all lines close

Put $F=|B|^2$, $E=B/F$, $\alpha=B^\flat$, and $J=\lambda B$. The factor $\lambda$ is analytic and $B\lambda=0$. In the closed case the $E$ flow $\Phi_t$ has a common period $T$ on the whole solid by constancy of the action on the regular part and continuity at the axis, as in [M180 §5.3](../M180/proof.md). The identity at time $T$ holds as a map and has identity derivative. The covector $\eta=D^\flat$ annihilates $B$ by $K F=0$. Its evolution is
$$
     \mathcal L_E\eta=-\frac{\lambda}{F}(B\times D)^\flat .
$$
Indeed $\nabla_BD=-\nabla_D B$ and the skew part of the spatial derivative matrix of $B$ is given by curl.

Pull $\eta$ back to the initial point of an orbit by $\Phi_t$. This gives a periodic vector $z(t)$ in the oriented two-dimensional plane of covectors annihilating the initial $E$. Either it vanishes throughout or it never vanishes. In a fixed oriented orthonormal basis the equation has the form $\dot z=\lambda M_t z$. Here $M_t$ is the conjugate by cotangent transport of minus cross product by $B/F$, restricted to the annihilator of $B$. Therefore $\det(z,M_t z)$ has a fixed strict sign for $z\ne0$. Indeed the conjugacy preserves orientation on the corresponding planes, and the original map is a nonzero signed scalar times a quarter turn. If $\lambda\ne0$ and $z\ne0$ the argument of $z$ must turn by at least $2\pi$ over the period.

The conjugating maps and their inverses are uniformly bounded on a compact neighborhood through $0\le t\le T$, also at the axis. The angular speed is bounded by $|\lambda|\sup_t\|M_t\|$. At every point sufficiently near a current zero this precludes a full turn. Thus $D=0$ in a neighborhood, also at zeros by §1 or its periodic-axis version. Analyticity gives the conclusion.

In particular any remaining all-closed force-free counterexample with $K Q=0$ would have one strict sign of current factor throughout and a full turn of the transported defect wherever nonzero. No quantitative smallness assumption was made.
