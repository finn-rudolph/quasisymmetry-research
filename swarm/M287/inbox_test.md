# M287 · test of the two ideas of M280's referee (INBOX, 20 Dec 10:12)

**Verdict: neither gives a cheaper route. Go on with Proposition A in 34's form.** Evidence level:
heuristic (leading-order analysis by hand), with two exact identities
([obs_identify.py](obs_identify.py), checks C7, C8). Neither idea was carried to an estimate.

Notation: X186 [rotation.md](../X186/rotation.md) and M280 [E1b](../M280/proofs/B4.5_E1b.md).
$U$ = the six scaled variables, $W$ = scaled $w=Xh+A\,Xs$, $r_h=A\,Xh$, $\Lambda=\sqrt N$.

## 1. Two-point elimination of $h$ (order $j\ge2$)

**What the sketch misses.** [B4.4 §6](../M280/proofs/B4.4.md#6-an-idea-not-pursued) uses
"$h=\pm\mathcal G\,W+$ small" and "$(P-p_u)W=$ small". Both rest on E1b's hypothesis
$|h|+|r_h|\le\mathcal E$ ([E1b §0](../M280/proofs/B4.5_E1b.md#0-inputs), R.3: "the $r_h$ term is in
$\mathcal E$"). If $h$ is not known to be small, $r_h=A\,Xh$ is not small either, and it forces $W$.
The slow block is then the four-variable system of M181 (20) = 34's `Evolution`
([ZeroJoinHighSlow.lean:92](../../lean-pressure/QS/Proofs/ZeroJoinHighSlow.lean#L92)):
$$
 Ps=\tfrac{a}{\Delta}s+I'h,\quad (P-p_u)w=\tfrac{b}{\Delta}s+I'r,\quad Ph=0,\quad Pr=-Am\,h,
 \qquad Js+Hw\approx0 .
$$

**The corrected elimination has three unknowns.** Put $Z_0=s+F_*w$, $F_*=H/J$. Exactly
(obs_identify.py C5), $PZ_0=(p_u-AmF_*)Z_0+I'(\mathcal Gw+h+F_*r)$, so the constraint gives
$$
 h+F_*\,r+\mathcal G\,w\approx0\qquad\text{pointwise.} \tag{1}
$$
At leading order in $\xi^j$: $h=O(\xi^j)$, so $r$ is transported by the unit phase, and
$w=e^{-i\varphi}\varrho\,(W_0+r_0\tau)$ with $\varrho=b^2/b^2(\ell_0)$ (on the join $p_u=T\log b^2$)
and $\tau=\int b^{-2}dI$. With $u=b^2\dot F_j$ ($=dF_j/d\tau$), (1) becomes
$$
 h_0+r_0\,F_j(\ell)+(W_0+r_0\tau(\ell))\,u(\ell)=\text{small}\qquad\text{for all }\ell
$$
with three unknown constants $(h_0,r_0,W_0)$. Evaluating at points decides them only if
$1,\ u,\ F_j+\tau u$ are linearly independent, and their Wronskian in $\tau$ is
$$
 3u'^2-2uu''=-2u^2\,\{F_j;\tau\}\qquad(\text{exact, C7, C8}).
$$
This is the bracket of M181 (A1): $3\dot G^2-2G\ddot G-(2\dot\pi_0+\pi_0^2)G^2=b^{-8}(3u'^2-2uu'')$
(C4). So a correct version needs **three** points and **exactly the second factor of
Proposition A** (the same Lemma 2, the same periodicity argument, the same analyticity along the
join). It would only replace the four-row determinant by a three-point evaluation, inside the E1
machinery (not yet formalized) and only where $|J|\ge c$ ($j\ge2$). It saves nothing in the
geometry and does not cover order one.

**By-product (structure).** The second factor of Proposition A is a Schwarzian:
$$
 \text{bracket (A1)}=-2\,b^{-8}u^2\,\{F_j;\tau\},\qquad \tau=\int b^{-2}\,dI .
$$
It vanishes identically iff $F_j$ is a Möbius function of the clock $\tau$. A periodic function of
an unbounded monotone clock is Möbius only if constant, and Lemma 2 of M181 excludes constants.
At zero pairing ($\pi_0=0$) the clock is $I$ itself; this is X155 (21).

## 2. Zeros of $J$ as bad arcs (order one)

At a simple zero of $J$ on the join ($\beta=J/(1+\eta)\sim d$, $d$ = arclength to the zero,
$\chi\to0$):

* **Free propagation.** The fast block has $\mu^4=\lambda^4\beta JB_0$, so all four exponents have
  real part $\sim\Lambda\,d^{1/2}$. The unconstrained $U$ system is polynomially bounded across
  $|d|\le\delta$ only if $\Lambda\delta^{3/2}\lesssim\log N$, i.e. $\delta\lesssim\Lambda^{-2/3}$
  (up to logarithms).
* **The six-row inverse.** With $\chi=0$, $L_f=-4\beta\{fB_0\widehat S\,d+m_s(1+\eta)u\}$, so
  $r_d,r_u\sim d$. The $(y,e)$ block of the rows $L_fM_f^i$ is
  $\begin{pmatrix}r_uB_0&r_d\\ r_dJB_0&r_uB_0\beta\end{pmatrix}$ with determinant
  $-B_0\,q(L_f)\sim d^3$ and adjugate entries $\sim d$: the inverse is $\gtrsim d^{-2}$. E1b's
  matrix error is $O(\Lambda^{-1})$, so the inverse is usable only for $d\gg\Lambda^{-1/2}$.
* **The gap.** For $\Lambda^{-2/3}\ll d\ll\Lambda^{-1/2}$ neither tool applies, and the free
  propagator grows like $\exp(c\Lambda d^{3/2})$, up to $\exp(cN^{1/8})$. At the turns of E1b the
  two scales coincide ($1/\Lambda$); here they do not.

Closing the gap needs a turning-point analysis of the fourth-order fast block (a $d$-weighted
inverse valid for $\Lambda d^{3/2}\gg1$), for zeros of $J$ of every finite order. That is new
mathematics of the size of E1b, and at order one $h$ is still unknown, so §1 applies as well.
34's algebraic route has no such problem: a coefficient with a nonzero mixed derivative cancels
even at a zero of its value (`Directions.nonflat`).

## 3. Why Proposition A in 34's form is the cheaper route anyway

Order one needs it. The step list ([proof.md](proof.md)) is uniform in the order $j$; orders
$j\ge2$ cost only the tower lemma G5 (250–400 Lean lines) on top of order one, and the whole of
Proposition A is about 1,300–2,100 new lines over 34's existing files (estimate, no build), not
3,000–6,000.
