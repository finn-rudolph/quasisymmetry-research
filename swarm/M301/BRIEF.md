# M301 · Selected tori at a flat axis: curvature zeros in rank one, and (E) without a label

Outside the round's aim (the user, 20 Dec: lanes beyond the aim until 13:00). From M275's referee, next step 2.

## The problem

**Setting (S).** The open case of [`d26e56f8`](../../knowledge/graph/d26e56f8.md): a real-analytic filling as in
`da88e81d` (Euclidean, $B\ne0$, $J\times B=\nabla p$, closed embedded magnetic axis $\Gamma$, regular nested label $s$
on the punctured tube), at **constant pressure** with **all field lines closed**. Boozer QS (the definition in
[M275's brief](../M275/BRIEF.md#boozer-angles): covariant $b_i$ and contravariant $c_i$ constant, $c_i$ built with
$\nabla s$ of the given label) holds only on a sequence of leaves $T_i=S_{t_i}$ shrinking to $\Gamma$
($R_i=\max_{D_{t_i}}\mathrm{dist}(\cdot,\Gamma)\to0$). Classes may vary. Every smooth defining label of the
foliation is flat at $\Gamma$. Strength is nonconstant on the $T_i$. Infinitely many resonant selections and
accumulation at a regular torus outside $Z$ are already covered (`90812a34`), so assume neither.

**Question A (curvature zeros in rank one).** Let the history covectors $d(b\circ\Phi^B_t)$, $b=|B|$, at one core
point have rank one for all $t$ (the case left open by part 4 of
[selections.md](../M275/review/selections.md)). Can $\Gamma$ have a curvature zero, with the quadratic thinning
$r_i=O(R_i^2)$ of part 2 along the sequence? Prove it cannot, or exhibit the local structure an example would need.

**Question B (the transverse identity).** If the curvature has no zero and the classes stabilize, does (E),
$a\,d\beta-da\wedge\beta=0$ of [`9f1389bc`](../../knowledge/graph/9f1389bc.md), hold — without a defining label of
finite order? If not, what extra condition on the $T_i$ is equivalent to it, and is there an obstruction or an
example?

The vacuum question `719ec79c` (own field and return hypotheses) is not part of this lane.

## What is known

- **Shrinking selected tori, one torus at a time** ([selections.md](../M275/review/selections.md), referee
  extension of M275 O9.11–14; **CLAIM**: an Opus addendum is checking it now and writes
  `swarm/M275/REVIEW_addendum.md` — read it if it appears, do not redo it). Smooth fields, QS only on the sequence:
  (1) $b=B_0$ on $\Gamma$, $\nabla b=B_0k$ there, $m\ne0$, $|C|$ bounded below; (2) a zero of $k$ forces
  $r_i=O(R_i^2)$; (3) no zero of $k$ gives $|m|=1$, $(M,N)=\pm(1,\mathrm{SL}(\Gamma))$; (4) history rank two at one
  core point gives (3).
- **(E) from a finite-order label** ([M180 analytic.md, "Accumulation"](../M180/review/analytic.md#accumulation),
  referee **CLAIM**, the open-question entry of `d26e56f8`): on each $T_i$, with $q=|ds|^2$, $D=\langle\beta,ds\rangle$,
  $q\beta-D\,ds=0$ and $(D\,d(aq)-aq\,dD)\wedge ds=0$; at an axis limit their formal jets vanish, so
  $q^2\cdot$(E) has zero jet. Cancelling $q^2$ needs $ds$ of finite order. The tangential identities are M180
  [proof.md](../M180/proof.md) §3 and §9.
- **What (E) buys:** `9f1389bc` (r ≤ 2, $dp(X)=0$, (E) continue analytically; with them QS is recovered on a regular
  analytic level torus of an analytic first integral $m$ with $dm(X)=0$, outside $Z$); then the angular filling
  theorem `9bf982ee` (and `5a3f3149`: $|M|=1$, constant core strength, positive curvature) gives the rotation.
- **Vacuum analogue:** [X140 flat.md](../X140/flat.md) (what a fully flat label at a periodic core must do), `18a60bf8`.

**Brief writer's observations (internally checked by argument only, not refereed; verify before use):**

1. *Planar lemma.* An analytic function vanishing on infinitely many $T_i$ with $R_i\to0$ vanishes identically.
   Restrict to a normal plane at a core point: if not identically zero there, its zero set near the centre is $\{0\}$
   and finitely many disjoint half-branches, and a compact subset of that set minus the centre does not separate the
   plane; $T_i\cap$ plane does. No label enters. Consequences: rank $r\le2$ of the $dH_k$ everywhere, and
   $\beta\wedge d\beta\equiv0$ for $\beta=(B\times X)^\flat$ ($\beta$ is conormal on each $T_i$ where $X\ne0$). So the
   flatness of $s$ is not what blocks M180's argument; (E) is a **first-order transverse** identity, and only that
   is missing.
2. *Reduction of B.* With $\beta$ integrable, $\beta=\mu\,d\sigma$ near $T_i$ and (E) $=-\mu\,d(a/\mu)\wedge\beta$.
   On a non-resonant $T_i$, write $X=gK$, $\sigma_\beta$ for the leaf area form with $\mathrm{vol}=d\sigma\wedge\sigma_\beta$,
   $\sigma_s=\iota_{\nabla s/|\nabla s|^2}\mathrm{vol}$ for the contravariant Boozer form (so $c_i=\sigma_s(B,X_i)$;
   it is $B$- and $K$-invariant), and $\sigma_\beta=f\sigma_s$ on $T_i$. Both $B$ and $X$ preserve $\sigma_\beta$
   (divergence-free, tangent to the $\beta$-leaves), so $Bf=0$ and $K(fg)=0$. Since $a/\mu=A/(f\,\sigma_s(B,K))$,
   **(E) on $T_i$ ⟺ $Kf=0$ ⟺ $Kg=0$**, i.e. the $\beta$-foliation's leaf area form is a constant multiple of
   $\sigma_s$ on $T_i$. On rational tori (all of them here) $B$-invariance alone does not give this; the
   contravariant Boozer condition fixes $\sigma_s$ through the spacing of the given foliation, which off the $T_i$ is
   not tied to $B$. By the planar lemma, (E) on infinitely many $T_i$ already gives (E) everywhere.
3. *Rank one when all lines are closed.* Analytic return $P$ with every point periodic has $P^q=\mathrm{id}$ (Baire on
   the analytic sets $\mathrm{Fix}\,P^n$). The span of the history covectors is invariant under $DP^{\!*}$, so rank one
   needs a real eigenvalue: $DP=\pm I$, and by linearization of the $\mathbb Z/q$ action $P=\mathrm{id}$ or an
   involution near $\Gamma$. With $P=\mathrm{id}$, in circle-action coordinates $(t,\xi)$,
   $b=B_0+c(t)\lambda(\xi)+Q_t(\xi)+O(|\xi|^3)$ with **one fixed** covector $\lambda$, $c(t_1)=0$ at a curvature zero.
   Equal ranges of $b$ on all sections force each $T_i$ into a needle of length $R_i$ and width $O(R_i^2)$ along
   $\ker\lambda$. A heuristic matching of critical values of $b$ on sections near the two axis crossings suggests the
   needle must pinch at $\Gamma$ to $o(R_i^2)$, and possibly to every order. Not checked.

## What is wanted

- **A:** a proof that (S) with rank-one history has no curvature zero (start with $P=\mathrm{id}$, then the
  involution), or the local normal form an example would need (orders of pinching, sign pattern of $c$, $Q_t$).
- **B:** a proof of (E) on infinitely many $T_i$ in (S), or a precise statement of what the selection does not
  determine (observation 2 or a corrected form), with an obstruction or an explicit local model showing that the
  selection alone cannot give it.
- Check observations 1–3 first; any of them may be wrong or already in the graph.

**If it works:** with A and B, (S) gives (E), then QS on the level tori of the closed form $\beta/a$ outside $Z$,
then rotation by `9f1389bc` and `9bf982ee`; `d26e56f8` would close for constant pressure and all lines closed.
A counterexample could then still live only in $Z$ (rank ≤ 1 or constant history along $Y$), in the vacuum case
`719ec79c`, or in smooth non-analytic fields, where none of this propagates. Say which.
**If it fails:** the exact transverse quantity that the selection leaves free, and whether a flat-label analytic
field can realize it, is the useful output; it would also say whether `d26e56f8` is the right question.

## Setup

Repository (main checkout), Opus xhigh, cores 0-1, 3 GB, 4 h. The lane has the cluster.

## Reading

- [selections.md](../M275/review/selections.md); `swarm/M275/REVIEW_addendum.md` when it exists.
- [M180 analytic.md, "Accumulation"](../M180/review/analytic.md#accumulation); M180 [proof.md](../M180/proof.md) §3, §9.
- Facts `d26e56f8`, `9f1389bc`, `90812a34`, `5a3f3149`, `9bf982ee` (`swarm/sw facts show <id>`).
- For comparison: [X140 flat.md](../X140/flat.md).
