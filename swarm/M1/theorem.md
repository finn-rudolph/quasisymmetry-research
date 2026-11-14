# Vacuum, class (b) near a regular closed axis: what the near-axis expansion of rank M_6 can give (M1)

**Answer.** The route of the brief (expand the 163-minors of P1's $M_6$ at points approaching the axis, find a leading
coefficient that is a non-zero polynomial in free near-axis data) cannot work, for a structural reason: on near-axis
data for which the near-axis normal-form system is solvable to some order, the symmetry field $u$ itself supplies an
approximate kernel vector of $M_6$ with non-zero 0-jet (Lemma A: the strain of $u$ on a closed axis is not identically
zero), and this forces every 163-minor to vanish to that order plus $d_0-1$, where $d_0\ge1$ is the defect of the
blow-up jet (Proposition B). So a non-zero coefficient can occur only at an order where the near-axis system is
already obstructed, and the condition it expresses is implied by solvability of that system. **What survives** of
class (b) near a closed axis is exactly the near-axis weak-QS vacuum problem from its first overdetermined order on
(Garren-Boozer, order 3); the rank criterion adds no condition to it. The zero of the minors is structural (it is $u$),
not an accident. New rigorous by-product: Lemma A (`lemma_axis_strain.md`).

## 1. Proposition B (approximate kernel vectors kill the minors)

Let $\mathcal O=F[[r]]$ ($F$ a field), $M(r)\in\mathcal O^{m\times n}$, and suppose
(i) $w_1,\dots,w_q\in F^n$ with $M(r)w_i=0$ (here: the $q=5$ top-degree symbol-kernel vectors of Lemma S, exact for
every jet);
(ii) $v(r)\in\mathcal O^n$ with $M(r)v(r)\equiv0 \pmod{r^{n_0}}$ and $v(0),w_1,\dots,w_q$ linearly independent over $F$
(here: $v(0)$ has a non-zero 0-jet, while the $w_i$ live in the top degree).
Let $\rho_0=\operatorname{rank}_F M(0)$ and $d_0=(n-q)-\rho_0$. Then every $(n-q)\times(n-q)$ minor of $M(r)$ has
$r$-adic valuation $\ge n_0+d_0-1$. (For $M_6$: $n-q=163$, $d_0=163-\operatorname{rank}M_6(J_0)$.)

*Proof.* Complete $v(0),w_1,..,w_q$ by constant vectors $e_1,..,e_{n-q-1}$ to a basis of $F^n$; then $T=[v\,|\,w\,|\,e]$ is
invertible over $\mathcal O$ (its reduction mod $r$ is). $MT=[Mv\,|\,0\,|\,Me]$ has at most $n-q$ non-zero columns, so an
$(n-q)$-minor of $MT$ is non-zero only if it uses $Mv$ and all of $Me$. Expand along $Mv$: entries of valuation
$\ge n_0$, times $(n-q-1)$-minors of $Me$. The reduction $M(0)T(0)=[0\,|\,0\,|\,M(0)e]$ has rank $\rho_0$, so by the
Smith form over the DVR $\mathcal O$ every $(n-q-1)$-minor of $Me$ has valuation $\ge (n-q-1)-\rho_0=d_0-1$. Hence the
minors of $MT$ have valuation $\ge n_0+d_0-1$, and by Cauchy-Binet the minors of $M=(MT)T^{-1}$ are $\mathcal O$-linear
combinations of them. $\square$

Without (ii) the same Smith-form argument gives only valuation $\ge d_0$; so (ii) raises the bound by $n_0-1$.

## 2. Application to jets near a regular closed axis

Setting of V3 (`swarm/L4/vacuum_theorem.md`): $B=\nabla\chi$, weak QS $u$ ($C^2$ up to the axis $\Gamma$), $u\cdot B=1$
after normalisation (Lemma A.0), P1's adapted coordinates $(\tilde\psi,s,t)$, $u=\partial_s$, $B=\partial_t$, defined
off $\Gamma$. Take base points $x(r)$ at distance $r$ from a point $x_0\in\Gamma$ along a fixed transverse ray, and any
fixed rescaling of the adapted coordinates and data that makes the adapted 8-jet a formal series
$J(r)=\sum_k r^kJ_k$ (P1: the limit $J_0$ is isodynamic, hence in $Z$, $d_0\ge1$). Each $J_k$ is a polynomial in the
near-axis data up to a finite order $m(k)$, increasing in $k$.

P1's mechanism is an identity in the jets: $M_6(J)\,\widehat{\partial_s y}=\widehat{\partial_s\Phi}-\widehat{(\partial_\pi\Phi)\,\partial_s\pi}$
(Taylor coefficients up to the row degrees; `theoremA.md`, eq. (1) and its derivation). Call near-axis data
*consistent to order $n$* if the jets they define satisfy $\Phi(J(r))\equiv0$ and $\partial_s\pi\equiv0 \pmod{r^n}$; this is
the near-axis expansion of the normal-form system (= of weak QS for vacuum), truncated. For such data
$M_6(J(r))\,\partial_s y(r)\equiv0 \pmod{r^n}$. The 0-jet of $\partial_s y$ at $x(r)$ is the strain of $u$ at $x(r)$ in adapted
components ($\partial_s y=0$ at a point $\iff L_ug=0$ there, P1 R2); let $a<\infty$ be its $r$-adic valuation (finite when
$S(x_0)\ne0$). Divide $\partial_s y$ by its valuation; while the leading vector lies in $\operatorname{span}(w_i)$, subtract
that (exact) kernel combination and divide by $r$ again. This stops after at most $a$ divisions in total (the $w_i$ have
zero 0-jet) and yields $v(r)$ with $M_6v\equiv0\pmod{r^{n-a}}$ and $v(0)\notin\operatorname{span}(w_i)$: hypothesis (ii)
with $n_0\ge n-a$. By Lemma A the strain $S$ of $u$ on $\Gamma$ is given by
first-order data, $S=-\frac1{B_0}\begin{pmatrix}\dot\kappa/\kappa&q_0+\tau\\ q_0+\tau&-\dot\kappa/\kappa\end{pmatrix}$, and is not
identically zero on a closed axis. Proposition B gives:

**Corollary C.** For every 163-minor $\mu$ of $M_6$ and near-axis data consistent to order $n$ with $S(x_0)\ne0$
(i.e. $\dot\kappa\ne0$ or $q_0+\tau\ne0$ at $x_0$), the coefficients of $r^k$ in $\mu(J(r))$ vanish for
$k\le n-a+d_0-2$.
Consequently:
1. No 163-minor certifies $R$ near $x_0$ through data at orders where the near-axis system is solvable. The brief's
   hope (a leading coefficient that is a non-zero polynomial in order-$\le2$ data, "which every axis has") fails on the
   data for which the near-axis system is solvable through second order; second order is solvable with the axis among
   the unknowns (count 0, P2; numerical solutions with non-circular axes, P2 `near_axis2.md`, measured with $p'(0)\ne0$;
   the vacuum count is the same, existence for vacuum not checked here), first order for every
   axis with $\kappa\ne0$ (Landreman-Sengupta-Plunk).
2. A non-zero coefficient at order $K$ requires the near-axis system to be unsolvable at order $K-d_0+a+2$ for those
   data; the condition $c_K=0$ is implied by solvability at that order. So the rank route can at most transcribe the
   solvability conditions of the near-axis system (possibly in another form), never add one. For an exact solution every
   minor vanishes identically, as it must (all its jets lie in $Z$).
3. Therefore, near a regular closed axis, class (b) for vacuum is exactly the question whether the near-axis weak-QS
   vacuum expansion about a closed axis can be continued to all orders. Its first overdetermined order is 3 (one
   function of $\varphi$ with the axis free; P2's count, measured with $p'(0)\ne0$; Garren-Boozer). A proof must show this
   expansion is obstructed at some finite order for every closed axis; that is lead 3 (M3), not a rank computation.

**Size of $d_0$** (illustration, exact mod $p$ at $p=67108859$ and $33554393$, `seedB_defect.txt`): at P1's isodynamic
seed B, $\operatorname{rank}M_6=155$ (defect 8; kernel vectors in every degree including 0), $N=7$: 226 of 235. If $J_0$
is of this type, even for generic (non-QS) near-axis data the minors vanish to order $\ge 8$ in $r$, and their leading
coefficient can involve data of order 2 only if first-order perturbation resolves all 8 defect directions at once; on
second-order-consistent data it does not (the approximate kernel vector lies in the kernel of the first-order Schur
complement), which is Proposition B with $n_0=2$.

## 3. Status of the statements
- Lemma A: proved by hand, exact checks (`lemma_A_check.py`). Proposition B: proved (linear algebra).
- Corollary C: rigorous given the setting of section 2, i.e. given that the adapted jets near the axis form a formal
  series $J(r)$ whose truncation is controlled by the truncated near-axis data (the bookkeeping constants $a$, $m(k)$
  depend on the chosen rescaling and are not computed here; the conclusions 1-3 do not depend on them).
- Not done: an explicit construction of $J(r)$ from near-axis data and an exact computation of the valuation; given
  Corollary C it can only confirm the structural zero.

## 4. Side remark on earlier evidence
`swarm/L4/near_axis_rank.txt` evaluates the helical family at $\varepsilon=10^{-1},10^{-3},10^{-5}$ mod $p$, where these are
just three field elements: the run shows that the minors are not identically zero along the family (hence non-zero for
all but finitely many $\varepsilon$, so at points arbitrarily close to the helical axis), not how they behave as
$\varepsilon\to0$. For symmetric fields (Killing $u$, $S\equiv0$, no approximate kernel vector) this is consistent with
Proposition B, whose hypothesis (ii) fails there.
