# A possible resolution of (R) with a common line

**Referee CLAIM for separate review.** I get $K=R$ in the common-line case even at $j=\infty$, with no (G) or normalized profile bounds. This goes beyond the submitted proof. It uses the shape and return calculation in [shells.md](shells.md#a-closed-family-and-its-return-angle), the X155 rows and the [checked estimates](continuation.md). The line question (L) has a [separate proposed proof](line.md). I give the argument in detail since it would change the focus of a further lane.

The mechanism is to use the polynomial when $H$ is at least a fixed inverse power of the mode number. In the opposite regime the last transport equation forces a near resonance. A small transverse displacement breaks that resonance at a cost the fixed-mode estimate can pay. The appropriate displacement depends on mode number, even if the supremum over modes is attained on one fixed leaf.

## Inputs and quantifiers

Use the smooth real hypotheses of [proof.md:7](../proof.md#L7), $j=\infty$ and a common primitive line with the sign fixed on the known side. In fact the proof needs only a smooth common free action with the identities of [proof.md:23–30](../proof.md#L23), agreement on the known side, the isodynamic jets and regular flux. The punctured side need not have varying strength on every leaf once the action is supplied.

Both $A$ and $\beta$ are bounded away from zero near the join by Lemmas 1 and 3. The actual defect $h$ vanishes by the finite-order return-angle calculation for the actual field, irrational density and zero mean in [shells.md](shells.md). Thus $r=A Xh=0$ as well, and $w=A Xs$ in X155 (14). The reference return angle
$$
 \Theta(\xi)=\oint_{\xi}\omega\,dl,\qquad
 |\Theta'(\xi)|\ge c\,\xi^k,\quad k\in\mathbb Z_{\ge0}
 \tag{1}
$$
has bounded derivative of one sign for $0<\xi\ll1$. Here and below $l$ is arclength. The exponent $k$ in (1) is distinct from the signed curvature in the formula for $m_{\rm sh}$. Each $T^iH$ and all its derivatives are flat at the join. Put $H_i(\xi)=\sum_{j=0}^i\|T^jH\|_\infty$ on a single meridian, so $H_0$ is the absolute maximum of $H$ there. Uniform interpolation on circles of bounded length bounded away from zero gives $H_i\le C_{i,\tau}H_0^{1-\tau}$ for every fixed $i$ and $0<\tau<1$. At $H_0=0$ all these tangential derivatives vanish. Also $H_i$ varies by at most $C_{i,M}\epsilon^M$ times transverse distance on $[0,\epsilon]$ for every $M$, by the $X$ derivatives in product coordinates.

Take a sequence of slabs with $F=F_\epsilon>0$ arbitrarily small, attained on the last meridian. Such a sequence exists if equality fails on every collar, by replacing each slab by the slab ending at a maximizing point. Write $N=|n|\ge1$, $\lambda^2=in$, $\Lambda=|\lambda|=\sqrt N$. Denote by $E_n$ an upper bound for mode errors in the finitely many scaled equations and constraints below. For **any fixed** $m$ and small $\tau>0$ one can take $E_n=C_{m,\tau}N^{-m}F^{2-\tau}$ on this whole slab. All constants and polynomial exponents in the argument are independent of $\epsilon,n$. The zero mode is $o(F)$ and $1\le N\le\epsilon^{-2/3}$ sum to $o(F)$ by Proposition B with the weighted bound. Consider $N>\epsilon^{-2/3}$, in particular $\epsilon>N^{-3/2}$.

## Meridional bounds through the zeros of the fast row

Let $U$ denote the six scaled coordinates $y,d,u,e,s,h$ and $W=\lambda^{-5}w$ the remaining nonzero scaled coordinate. We may keep the zero $h$ coordinate in the bounds. Removing the common phase $\exp(-in\int\omega dl)$, the full scaled transport has matrix norm $\le C\Lambda$. Crucially the last transport has the form
$$
 PW=p_u W+O(1)U+O(E_n),\qquad P=T+in\omega .                 \tag{2}
$$
Indeed the principal $w$ row vanishes and the exact $w$ coefficient is $p_u$.

Use the first six constraint rows with orders $5,5,6,7,8,9$ and X155's column weights. On the six columns the scaled matrix is $B_{\rm top}+O(\Lambda^{-1})$ uniformly. Put $S=\widehat S$ of X155 (18). On the joining meridian $S=-2(1+\eta)t$. All zeros are simple by the two nondegenerate radial turns from the cubic in [shells.md](shells.md). The nearby circles therefore have uniformly separated simple zeros and $|S|\gtrsim d$, where $d$ is arclength distance to the nearest zero, capped at 1.

For $S\ne0$ the top inverse costs **only** $C/|S|$. In detail, row zero determines the scaled $s$ with coefficient $J$. Rows 2–5 have zero $h$ entry and, after removing $s$, are the four iterates $L_f M_f^i$, $1\le i\le4$, on the fast coordinates. The norm of the real row $L_f$ is uniformly comparable to $(S^2+m_{\rm sh}^2)^{1/2}$ by (18), where $m_{\rm sh}=X\omega-\ell k\omega$. Every unit real row on the $d,u$ pair is cyclic for this fast block. Compactness over the unit circle of rows and the compact coefficient range bounds the inverse of the normalized four iterates. Finally row one determines $h$ with coefficient $JI'$. This proves the inverse bound and also $|a^{(6)}_{16}|\gtrsim |S|^4$.

For $d\ge K_0/\Lambda$ with $K_0$ a sufficiently large fixed constant, absorb the $O(\Lambda^{-1})$ perturbation. The scaled $w$ column is bounded by $C H_5$ by its closed formula. Therefore
$$
 |U|\le C d^{-1}(H_5|W|+E_n).                                  \tag{3}
$$
On the two omitted arcs of length $2K_0/\Lambda$ the full phase-removed transport grows by at most a constant by Gronwall. For the bound on $U$ use specifically the **closed six-coordinate subsystem**, with no $W$ term at any order. Its norm on the omitted arc is at most $C(|U_{\rm in}|+E_n/\Lambda)$. Apply (3) at the entering endpoint. With $W_*=\sup_l|W|$ one obtains
$$
 \sup_l |U|\le C\Lambda(H_5 W_*+E_n),\qquad
 \int|U|\,dl\le C\log(2N)(H_5 W_*+E_n).                       \tag{4}
$$
For the integral each omitted arc costs a constant after multiplying by its length. On the other arcs integrate $1/d$. There is also a propagation estimate from **any** point of the meridian,
$$
 \sup_l(|U|+|W|)\le C N^{C_0}\big((|U|+|W|)(l_0)+E_n\big).    \tag{5}
$$
Indeed on the good arcs integrate (2) using (3). The integrated coefficient is at most $C\log(2N)$ since $H_5$ is uniformly bounded. Recover $U$ by (3) at a cost $O(\Lambda)$ and cross each omitted arc with bounded full transport. Only a bounded number of pieces is needed, also when starting inside an omitted arc. Equations (3)–(5) use no transverse derivative of an inverse.

## The two cases at the last meridian

Fix $b_0=4k+10$ as a positive exponent. Use $a=H_0(\epsilon)$.

**Case 1.** $a\ge N^{-b_0}$. By the exact second-factor bound (Lemma 5 with the full expression) there is a point with $|\mathfrak d|\gtrsim a^2$. For $\alpha=1/(32b_0)$,
$$
 \|T\mathfrak d\|_\infty+\sum_{i<21}\|a_i\|_\infty\le C_\alpha a^{2-\alpha}.
$$
For the first term expand as in [the slow calculation](continuation.md#geometry-and-the-two-determinants). Every term has at least two factors from $H$ and its tangential derivatives, with uniformly smooth other factors since $J$ is separated from zero. Use interpolation with loss $\alpha/2$ per factor. For the rest use the two columns. Move at most $C N^{-1/16}$ to have $|S|\gtrsim N^{-1/16}$, possible by uniform simplicity of the zeros. The relative change of $\mathfrak d$ against $a^2$ is $O(N^{-1/16+b_0\alpha})=o(1)$. Thus $|a_{21}|\gtrsim N^{-1/4}a^2$ here by the fast determinant bound. Competing terms after division by $(in)^{21}$ cost only $O(N^{-1+b_0\alpha}a^2)$. This proves
$$
 |(in)^{-21}\mathcal D(in)|\gtrsim N^{-1/4}a^2\gtrsim N^{-1/4-2b_0}.
$$
The fully scaled determinant has the additional loss $N^{-3/2}$ and the entries are bounded. Hence solving the eight equations costs at most a fixed polynomial in $N$. Apply (5) and undo weights. For every fixed $m$ the unscaled modes of $y,d,u$ on the last meridian are $O_m(N^{-m}F^{2-\tau})$ by choosing sufficiently many angular derivatives in the original error estimate.

**Case 2.** $0\le a<N^{-b_0}$. One of $\xi'=\epsilon,\epsilon-N^{-2}$ satisfies
$$
 \gamma=|e^{in\Theta(\xi')}-1|\ge c\,\epsilon^k/N .
$$
Indeed $N^{-2}=o(\epsilon)$ in the present range, and the two phases before reduction differ by an amount between $c\epsilon^k/N$ and $C/N$ by (1). At that meridian
$$
 H_5(\xi')\le C N^{-b_0/2}+C_k\epsilon^k N^{-2},\qquad
 H_5(\xi')\log(2N)=o(\gamma).
$$
The first bound uses interpolation on the last meridian and flatness of the transverse derivatives on the slab. The second uses $\epsilon>N^{-3/2}$ and the choice of $b_0$.

Integrate (2) for a period starting at a point attaining $W_*$. The return multiplier is $\varrho e^{-in\Theta}$, where $\varrho=\exp\oint p_u dl$ is positive and bounded above and below. Its distance to 1 is at least $\sqrt{\varrho}\,\gamma$, by squaring. Consequently (4) gives
$$
 \gamma W_*\le C\log(2N)(H_5 W_*+E_n).
$$
Absorption bounds $W_*$ by $C\gamma^{-1}\log(2N) E_n$. Since $\gamma^{-1}\lesssim N^{1+3k/2}$, (4) now bounds all scaled variables at $\xi'$ by a polynomial times $E_n$. The $Pe$ row costs only a further polynomial in $N$ (use $s_0=s+c B_0 Dd$ with the X155 coefficient in this formula). Thus the initial weighted $Y$ at $\xi'$ is $O_m(N^{-m}F^{2-\tau})$ for arbitrary $m$.

For this last short transverse step use [the weighted estimate (1)](continuation.md#fixed-modes) with $d\le N^{-2}$. The exponential is bounded. At the last meridian the modes $y,d,u$ cost at most $C(1+N)^b F^{3/2-\tau}$ for some fixed $b$, by the $U+h$ estimate of Proposition B (there $U$ denotes the unscaled supremum of $u$). This conclusion includes $a=0$.

## Summation

Choose small fixed $\tau$, then $\sigma>0$ with $\sigma(b+1)<1/2-\tau$. Sum Case 2 only through $N\le F^{-\sigma}$. Above that, smooth uniform angular bounds on $v$ give $O_m(F^{\sigma(m-1)})=o(F)$ by taking $m$ large. Case 1 is summable as stated, and the low modes were handled above. Thus the value of $v$ at the slab maximum is $o(F)$, a contradiction. This completes the proposed extension for a common line.

The key points for another referee to check are finite order of the return jets via (2)–(3) of [shells.md](shells.md), the first-power inverse loss in (3) here, and taking the short transverse step **separately for each mode** with a common error bound from the enclosing slab. There is no requirement for uniform separation from all rational returns on one torus.
