# M275 referee addendum · 20 December 2026

Second referee (Opus). Scope: item 1 of "Open questions, tools and next steps" in [the review](REVIEW.md), 19 Dec, which
it calls the highest priority: (i) the first referee's local-coordinate argument [review/selections.md](review/selections.md)
(committed with the review in c32c24b), (ii) its reuse with minimal topology and comparison with `5a3f3149`, (iii) a new
implication for the circle. I read selections.md line by line and re-derived every step by hand; I also read
[lane/result.md](lane/result.md) O5.4, O6.1–3 and O9.10–14, the facts `5a3f3149`, `9bf982ee`, `d26e56f8`, `df0ad718`,
`9f1389bc`, `90812a34`, `121e6f10`, `cba99382`, `3a5e47e5`, `4211353a`, `ad58b373`, `b2332274`, `e775be49`,
`b99627ae`, `e9ddaa30`, the proof of `5a3f3149` in [X162 geometry §2](../X162/geometry.md) and
[S6 Appendix C](../../rounds/R22/strategy/strategy.tex), [M278 Theorem 1](../M278/result.md), the briefs of M292 and
M296, [Rigidity.md](../../lean-pressure/statements/Rigidity.md), the [R25 plan](../../rounds/R25/rigidity_formalization/plan.md)
and the Lean sources of companions 04 and 05. Nothing in the lane, the first review, the graph or the rules was changed.
My script and log are in [review_addendum/](review_addendum/). Nothing is committed.

**Disposition.**
1. **All four claims of selections.md are ACCEPTED**, with the small repairs below. The proof is correct and needs only
   the topology of one torus at a time.
2. **Reuse.** For a full filling it adds nothing to `5a3f3149`, whose companions 04 and 05 are already proved in Lean
   without homology. For QS.Rigidity a formalization would be duplicate and heavier machinery. Its new content is the
   *sequence* setting: varying classes, a uniform period bound without continuity in $s$, the thinning law at a curvature
   zero, and the history-rank criterion.
3. **Circle.** I found no new implication. The curvature bound of O5.4 *is* the circle, by Fenchel. At level five,
   O6.1 weakens to $\kappa'\equiv0$ (CLAIM, by reading accepted facts). The missing step "level five plus closure gives $\kappa'\equiv0$" is exactly the
   arithmetic question `b99627ae` that M292 is attacking now. Without closure, P6 already does it locally.
4. **New, CLAIM.** Four observations, (A)–(D) below. The most useful: in the sequence setting a curvature zero of the
   axis forces the linearized transverse return map of $\Gamma$ to have trace $\pm2$. In the all-closed case of
   `d26e56f8` this means return of order one or two.

Notation as in selections.md: $b=|B|$, $\beta=B^\flat$, $K$ the primitive angular translation on a selected torus,
$C=\beta(K)$, $m$ its signed degree along $\Gamma$, $R_i=\max_{D_{t_i}}\operatorname{dist}(\cdot,\Gamma)$,
$r_i=\min_{S_{t_i}}\operatorname{dist}(\cdot,\Gamma)$, $\Phi^B$ the magnetic flow, $T$ the period of $\Gamma$.

## 1. Verdicts on selections.md

| Claim (hypotheses: smooth Euclidean equilibrium, $B\ne0$, embedded closed axis, regular nested label as in Rigidity.md; Boozer QS only on $S_{t_i}$, $t_i\to0$, classes free) | Grade | What I checked, what was missing |
|---|---|---|
| **1a.** $dp=0$ and $b=B_0$ constant on $\Gamma$, $\nabla b=B_0k$ there; $b$ varies on every small selected leaf | **ACCEPTED** | $\beta\vert_{S}$ closed gives $J\cdot n=0$, so $p$ is constant on $S_{t_i}$. The zero extension of $s$ is continuous because every $D_t$ contains a neighbourhood of $\Gamma$, so both rays of each normal line meet $S_{t_i}$ for large $i$. A sequence suffices: $p(x+\epsilon_in)=p(x-\epsilon'_in)$ with $\epsilon_i,\epsilon'_i\downarrow0$ gives $(\epsilon_i+\epsilon_i')\partial_np=O(\epsilon_i^2+\epsilon_i'^2)$. Force balance on $\Gamma$ gives $\nabla b=b'\hat t+bk$. The pressure and variation steps are `df0ad718` (accepted) and Lean companion B2 (proved by M284). |
| **1b.** Eventually $m\ne0$ and $\lvert C\rvert\ge c_0>0$ | **ACCEPTED** | Steps (S1)–(S4) below. Explicitly $\lvert C\rvert\ge P_{\min}\,\delta_a/(2\pi)-o(1)$, where $\delta_a$ is the distance in $a$ from the middle of the box to its $a$-walls. |
| **1c.** $b$ is constant on the whole core | **ACCEPTED** | With $m\ne0$ every orbit meets every normal disc, since the tube minus one disc is a ball. Hence $\operatorname{osc}_\Gamma b\le2\omega_b(R_i)$. |
| **2.** A zero of $k$ forces $r_i=O(R_i^2)$ | **ACCEPTED** | At the zero $\nabla b=0$, so $\lvert b-B_0\rvert\le K_2R_i^2$ on that normal disc. The orbit through the positive principal-normal ray at a curved point has $b-B_0\ge\tfrac12B_0\kappa\,\epsilon_i\ge\tfrac12B_0\kappa\,r_i$ and meets that disc. O9.14(5)'s (A′) is the special case $r_i\ge R_i/K$. |
| **3.** If $\kappa>0$ on $\Gamma$: eventually $\lvert m\rvert=1$, the linking is $m\operatorname{SL}(\Gamma)$, $(M,N)=\pm(1,\operatorname{SL}(\Gamma))$ in the positive meridian and zero-linking longitude oriented by $B$, and $2\pi C=mB_0L+O(R_i)$ | **ACCEPTED** | (S5) below. The orbit class is $N[\mu]+M[\lambda_0]$, so the degree is $M$ and the linking is $N$. |
| **4.** Rank two of $\{d(b\circ\Phi^B_t)(x_0)\}_t$ at one core point excludes a curvature zero; no analyticity or nonflat label | **ACCEPTED** | (S6) below. |

**Supplied details.** The proof is terse in the following places. Each step holds as indicated.

- **(S1) Box coordinates.** Suppose $db\wedge\beta\ne0$, that is $\nabla b\nparallel B$. The field $Y=\nabla b\times B$ spans
  $\ker db\cap\ker\beta$. Flow out a transverse rectangle with coordinates $(b,a)$. Then $\partial_v=Y$ and
  $\beta=P\,da+Q\,db$, with $P=\beta(\partial_a)\ne0$ because $\partial_a\in\ker db\setminus\mathbb RY$. Orient $a$ so
  that $P>0$. On a selected torus $K^b=K(b)=0$, so $C=PK^a$. Only $K(b)=0$ and constancy of $C$ are used.
- **(S2) $b'=0$ at curved points.** Take the box at $x_1$ with $b'(x_1)\ne0\ne k(x_1)$, so small that
  $\Gamma\cap\overline{\text{box}}$ is one arc that is a graph over $b$. Points of $D_{t_i}$ near the closed box with $b$
  in the middle range are close to that arc, hence away from the lateral walls. A $K$-orbit there starts inside, keeps
  $b$ fixed and never reaches the boundary. Since $C$ is constant along it, $a$ is strictly monotone, or the orbit lies
  in a $v$-segment if $C=0$. This needs no topology at all.
- **(S3) Lower bound.** On a curved arc $b'=0$, so $\hat t\in\ker db$ and $\beta(\hat t)=b>0$: $a$ increases along the
  core. The shift $v\mapsto v-v_\Gamma(a)$ keeps $\beta(\partial_v)=0$. The orbit through the positive normal ray at the
  middle has $b=c_+>B_a$. If it stayed in the box it would lie in the rectangle $\{b=c_+\}$, which misses $\Gamma$. It
  would then be null-homotopic in the punctured tube. The text says "contradicting primitivity"; the contradiction is
  with the **nonzero class** given by the $H_1$ isomorphism of the leaf, so read it that way. Hence it leaves through an
  $a$-wall within time $2\pi$, and $\lvert\Delta a\rvert\le2\pi\lvert C\rvert/P_{\min}$.
- **(S4) Nonmeridian.** Choose $l_*$ a regular value of the tube longitude on $S_{t_i}$ (Sard). Then
  $F=\Delta_{l_*}\cap D_{t_i}$ is a compact surface whose boundary is $\Delta\cap S_{t_i}$, with the centre an interior
  point. Its boundary is homologous in $F$ minus a small central disc to a meridian. So $m=0$ would give
  $2\pi\lvert C\rvert=\lvert\int_Fd\beta\rvert\le\pi R_i^2\sup\lvert J\rvert$, against (S3) on the same leaves.
- **(S5) Part 3.** The level $A_c=\{b=c\}$, $c>B_0$, is an annulus in the coordinates $(l,b-B_0,x_b)$ and misses
  $\Gamma$. A $K$-orbit in it is essential: otherwise it bounds a disc in $A_c$ and is null-homotopic in the punctured
  tube. An essential embedded circle in an annulus has degree $\pm1$ (Jordan curve in the planar ring). The strip
  between the orbit and $\{x_b=2R_i\}$ lies in $\{-R_i\le x_b\le2R_i\}$, which gives the $O(R_i)$ bound by Stokes.
- **(S6) Part 4.** The time translates satisfy
  $d(b\circ\Phi_{t+s})(x_0)=d(b\circ\Phi_t)(\Phi_sx_0)\circ D\Phi_s$, so the rank is the same at every point of the
  single orbit $\Gamma$. On a Boozer torus $B=b^2W$ with $W$ constant-coefficient, so $[K,B]=0$ there. Hence
  $K(b\circ\Phi_t)=0$ on $S_{t_i}$, and $V=K/C$ there; $C\ne0$ by 1b. The function $f=Vb$ vanishes on $\Gamma$ and on
  $S_{t_i}$, and one ray per normal direction gives $df=0$ on $\Gamma$. Thus $L_Vdb=df=0$ on $\Gamma$. Each local flow
  carries zeros of $db=B_0k^\flat$ along $\Gamma$, so the zero set is open and closed in $\Gamma$. Different charts
  give different $V$ but the same conclusion.

**Scope remarks.**
- $K$, $C$ and $m$ are defined only on selected leaves where $b$ varies. This holds eventually by 1a; earlier
  constant-strength selected leaves must be discarded.
- "Uniform" in 1b means: for all $i$ beyond some $i_0$, with $c_0$ depending on the field and the axis only.
- Part 3 needs $\kappa>0$ everywhere, so that the Frenet frame and the coordinates $(l,b-B_0,x_b)$ are global.

## 2. Reuse with minimal topology, and comparison with `5a3f3149`

**Topological input actually used.** The argument uses four things:
- (T1) the $H_1$ isomorphism of one leaf into the punctured tube, by cobordism and degree. This is the topological lemma
  of O9.13;
- (T2) contractibility of box slices and of the tube minus a normal disc;
- (T3) Sard for a normal disc and the oriented boundary of its section;
- (T4) for part 3 only, an essential embedded circle in an annulus.

The pressure and variation lemmas need none of these, only the two-ray argument. The axial-derivative step (S2) needs
none either. The nonmeridian lemma needs (T1)–(T3). No turning theorem is needed, no long-strand cutting, no level-set
isotopy, no product structure across leaves and no extension of $K$. So **yes**: the three lemmas hold, with this input,
for any sequence of shrinking Boozer tori.

| Item | selections.md (a sequence) | `5a3f3149` and Lean 04, 05 (a full filling) | Status |
|---|---|---|---|
| $dp=0$, $\nabla b=B_0k$ on $\Gamma$; $b$ varies on small leaves | two rays | 04 (`AxialStrength`), `df0ad718`, B2 | duplicate |
| $b$ constant on $\Gamma$ | from $m\ne0$, via T1–T3 | 04 and X162 §2: $G=0$ on the core from the undivided identity $AG+w\,Z_Fs=0$ (X162 integrates $G^2$ against the enclosed volume $v(s)$), using all leaves | same conclusion, different proof; new for sequences |
| $C\ne0$ eventually | box (S3) | X162 §2: if $A=0$ then $Z_F$ is tangent and its flow moves a curved point off the axis. This argument is **per torus** and works on sequences without homology. | duplicate |
| $\lvert C\rvert\ge c_0$ uniformly | box (S3) | $A$ smooth with $A_0\ne0$ after the extension (05) | new for sequences; this uniformity is what the Stokes step needs |
| $m\ne0$; $\lvert m\rvert=1$ | (S4); $\lvert m\rvert=1$ only if $\kappa>0$ | 05: $\lvert M\rvert=1$ by smooth extension and the finite-order return, unconditionally | weaker; duplicate for fillings |
| $\kappa>0$ everywhere | only under $r_i/R_i^2\to\infty$ or history rank two | 05: transport of $dF$ by the extended action | weaker; the mechanism of part 4 is that of 05, with $V$ built from two history functions instead of the extension of $K/A$ |
| $N=m\operatorname{SL}(\Gamma)$, $2\pi C=mB_0L+O(R_i)$ | (S5) | in fillings: O9.13(2), and $2\pi A_0=B_0L$ from 05 | duplicate for fillings |
| $r_i=O(R_i^2)$ at a curvature zero | part 2 | vacuous (05 gives $\kappa>0$) | new |

**For the Lean project.** [Rigidity.md](../../lean-pressure/statements/Rigidity.md) assumes QS on every flux surface.
The R25 plan reaches the core through frozen 41 on the inner filling. Its companions 04 and 05 are proved and use no
homology or degree theory. B2 and B3 are merged as proved (M284, M285). So for QS.Rigidity the local-coordinate
argument is **duplicate machinery**, and it would bring in (T1)–(T4), which the Lean proofs avoid. It also does not give
the smooth extension (free action, $\Psi$, disk) that the downstream P5/P6 route consumes. Do not formalize it for R25.

**Its value** lies in statements with QS on isolated tori:
- `d26e56f8` and its vacuum analogue `719ec79c`;
- `90812a34` when accumulation is at the axis;
- `9f1389bc`, through observations (C) and (D) below.

In particular, with $\kappa>0$ part 3 forces the classes to stabilize at $\pm(1,\operatorname{SL}(\Gamma))$. The
hypothesis "the classes stabilize" in the review's open question 2 is therefore automatic once the curvature is positive.

## 3. The circle: a new implication to O6.1 or to O5.4?

I tried four routes: (a) the curvature bound itself; (b) O6.1 at level five; (c) the first-order and topological data of
§1 and O9; (d) integral identities on leaves. Here is what each gave and where it stops.

**(a) The curvature bound is the circle.** Suppose $\kappa\le2\pi/L$ on $\Gamma$. Then $\oint\kappa\le2\pi$, and
Fenchel gives $\oint\kappa\ge2\pi$ with equality only for convex planar curves. Hence $\kappa\equiv2\pi/L$, and
$\Gamma$ is a circle. The $L^2$ version is equivalent to the circle as well (O5.4). With $\lvert m\rvert=1$ and
$2\pi\lvert C_0\rvert=B_0L$ (05, or part 3 of §1), the force form $\lvert C_0\rvert\lvert\nabla P\rvert\le B_0^3$ *is*
$\kappa\le2\pi/L$. So any implication to O5.4 is a proof of conclusion 1 itself. It is not an intermediate target.

**(b) O6.1 weakens at level five, and its missing step is `b99627ae`.** By O6.3(1), $h|_\Gamma=0$ iff $\kappa'=0$ and
$a=\tau_F$.

- **The weakened target (CLAIM, by reading accepted facts).** On the definite disk (`75fd8d98`), $\kappa'\equiv0$ on
  $\Gamma$ together with the level-five rows already gives the circle.
  - On the particular branch, `121e6f10` makes the germ Killing: $\kappa,\tau,\sigma$ constant.
  - On the transported branches, cba99382 (degree two forces $K=A+\sqrt{A^2-1}\cos$, $A>1$), `ad58b373` (the
    cubic-first geometry is moving) and M278 Theorem 1 (with its hypothesis (K) for cubic-first with shear) leave only
    nonconstant $K$.
  - Closure then kills constant torsion.

  So neither $\nabla h|_\Gamma=0$ nor $a=\tau_F$ is needed.
- **The missing implication.** It is "level five plus closure gives $\kappa'\equiv0$", that is, *no moving P5 axis
  closes*.
  - Every moving strict P5 jet (M278 Theorem 1, with its hypothesis (K)) has $K=A+\sqrt{A^2-1}\cos2\omega(l-l_0)$ and
    $\tau=\alpha-\omega/K$. Equivalently its
    parallel-frame complex curvature $\kappa e^{i\int\tau}$ has exactly two Fourier modes, $\alpha\mp\omega$. This is
    the Bishop form that X31 already integrates. It is a three-parameter family of space curves, and it contains the
    closed non-planar P4 axes of `e9ddaa30`.
  - Closure holds iff the two half-turn lines meet at an angle in $\pi\mathbb Q$ (X151, M185).
  - On the completion curves $\Gamma_0,\Gamma_1,\Gamma_3$ of M278, meetings exist (M185, CLAIM) and are discrete. So
    the implication is the **rationality of isolated meeting angles**.
  - That is `b99627ae` (extended by $\Gamma_3$ in M278), which M292 is attacking structurally now; M296 attacks the
    periodic route.
  - At zero pressure slope it is proved (`4211353a`).
  - Without closure, P6 forces $\kappa,\tau,\sigma$ constant locally (`b2332274`, `e775be49`). That is the existing proof.

  The high-order pressure constraints therefore do give a (weakened) O6.1, but only at P6, where it is already used.

**(c) Lower-order and topological input cannot help.** The formal solutions through P4 on the closed bichromatic axes
of `e9ddaa30` satisfy the first-order content of every conclusion of §1 and O9.10–14: $\kappa>0$, $b$ constant on the
axis, $\lvert M\rvert=1$, $N=\operatorname{SL}$. They also satisfy every first-order identity of O5 and O6, since these
are necessary conditions met by those formal solutions. Observation (A) below is exact on every leaf. At first order it is the near-axis scaling: the normal extent of the
cross-section is proportional to $1/\kappa$. Its higher orders are among the QS rows already counted. The identity
$N=m\operatorname{SL}(\Gamma)$ fixes the integer $N$ from the geometry and does not cut down $(A,\omega,\alpha)$.

**(d) Integral identities on leaves.** All of these are either satisfied automatically or carry no sign:
- Zero net force and torque on each leaf: $\oint_Sb^2n\,dA=0=\oint_Sb^2\,x\times n\,dA$, from
  $\int_D(J\times B-\nabla p)=0$ and $B\cdot n=0$. At first order this reduces to
  $\oint\kappa\,\mathcal A(l)\hat n\,dl=0$, automatic because flux conservation and constant $B_0$ make the
  cross-section area $\mathcal A$ constant.
- The circulation refinement (B) contains no $\kappa$.
- The shape-loop area identity O6.3(d) is first order and has no sign.

**Where it stops.** It stops at the arithmetic of the meeting angles (P5 with closure) or at the local P6 elimination
(no closure). I see no structural implication from spatial closure weaker than P6, unless M292 finds a reason for the
angles.

## 4. New referee observations · CLAIM, internally checked

**(A) Equal strength range on every normal section.** On a selected leaf with $m\ne0$,
$b(\Delta\cap S_{t_i})=b(S_{t_i})$ for every normal disc $\Delta$ of the tube.

*Proof.* Every $K$-orbit meets $\Delta$, and $b$ is constant on orbits. This is the exact mechanism behind part 2.

**(B) Second-order circulation.** Under part 3, $2\pi C=mB_0L+O(R_i^2)$.

*Proof.* On $\Gamma$, $J\times B=\nabla p=0$, so $J=j\hat t$.
- The first variation of $\oint\beta$ along a displacement $X$ is $\oint J\cdot(X\times\hat t)\,dl=0$. So the parallel
  $\{x_b=2R_i\}$ in $A_c$, which is $O(R_i)$ in $C^1$, has circulation $B_0L+O(R_i^2)$.
- On the strip, $d\beta|_{A_c}=(J\cdot\nabla b/\lvert\nabla b\rvert)\,dA$ with $J\cdot\nabla b=jB_0\,\hat t\cdot k=0$ on
  $\Gamma$. So the integrand is $O(R_i)$ on a strip of area $O(R_i)$.

**(C) Span identity for histories.** At a point of $\Gamma$, for every $n$,
$$
\operatorname{span}_{i\le n}d(Y^iF)=\operatorname{span}_{i\le n}d(B^ib)\subset\operatorname{span}_t\,d(b\circ\Phi^B_t),
$$
with $Y=B/F$ and $F=b^2$. Equality holds for real-analytic $B$.

*Proof.*
- $B^jb$ and $Y^jF$ vanish on $\Gamma$ for $j\ge1$.
- Products of at least two such factors are closed under $B$ and have zero differential on $\Gamma$.
- So $d(Y^jF)=F^{-j}d(B^jF)$ and $d(B^jF)=2B_0\,d(B^jb)$ there.
- The $t$-derivatives of $d(b\circ\Phi_t)$ at $t=0$ are $d(B^jb)$.

Hence the history rank $r$ of `9f1389bc` at a core point bounds part 4's rank from below, and the two agree for
analytic fields. So $r=2$ at one core point already excludes a curvature zero.

**(D) A curvature zero needs a degenerate return.** Let $\mathcal P$ be the linearized transverse return of $\Gamma$ on
$T/\langle B\rangle$, with determinant one (it preserves the flux form).

- **Rank one transports the rectifying plane.** If part 4's rank is one, then $D\Phi_t$ maps $\ker db$, the rectifying
  plane $\langle\hat t,\hat b\rangle$ at curved points, into $\ker db$ along $\Gamma$. So $\mathcal P$ has a real
  eigenvector.
- **Not hyperbolic.** The nested invariant leaf circles rule out a hyperbolic $\mathcal P$, so
  $\operatorname{tr}\mathcal P=\pm2$.
- **Contrapositive.** If $\operatorname{tr}\mathcal P\in(-2,2)$, that is, if the on-axis rotation number is not in
  $\tfrac12\mathbb Z$, then rank two holds. By part 4 there is no curvature zero, and part 3 applies:
  $(M,N)=\pm(1,\operatorname{SL})$ eventually, with stabilized classes.
- **The all-closed case of `d26e56f8`.** The section map near the axis is pointwise periodic, hence periodic
  (Montgomery), and conjugate to its linear part (Bochner). Order $q\ge3$ excludes a curvature zero, leaving
  $\mathcal P=\pm I$.
- **Frenet form.** On curved arcs, rank one is the single scalar identity $n\cdot\nabla_{\hat b}B=-B_0\tau$. Then the
  transverse transport in the rotating Frenet frame is triangular: $B_0v_n'=(n\cdot\nabla_nB)\,v_n$.

**Evidence.**
[review_addendum/history.py](review_addendum/history.py), log [history.txt](review_addendum/history.txt). It checks the
span identity and the rank-one criterion on three exact fields:

| Field | Rank of $d(B^ib)$ | Rank of $d(Y^iF)$ | $n\cdot\nabla_bB+B_0\tau$ |
|---|---|---|---|
| Screw Killing field (helix) | 1 | 1 | 0 |
| $Fe_\varphi/R$ (circle) | 1 | 1 | 0 |
| Solov'ev $\psi=(R^2-1)^2+R^2z^2$, $F=3$, $p=-10\psi$ (force balance verified exactly) | 2 | 2 (joint rank 2) | 2 |

It also checks the Frenet transport sign by direct integration (deviation $1.1\cdot10^{-12}$) and
$\operatorname{tr}\mathcal P=2\cos4T=-1$. These are hand proofs with example checks, not an independent derivation by
another reader.

## Reproduction

The command was `SW_CORES=14-15 SW_THREADS=1 swarm/sw run M275 -u swarm/M275/review_addendum/history.py`. It ran in
170 s, and a second run reproduced the log identically, apart from the wrapper reminder. Everything else here is hand
derivation. selections.md is in git (c32c24b). The addendum files are uncommitted, by the referee rule; commit them
before citing them as graph evidence.

## Proposed graph text

- **Isolated selections · proved, ACCEPTED (second referee, 20 Dec).** Smooth Euclidean equilibrium with $B\ne0$,
  embedded closed magnetic axis $\Gamma$ and a regular nested label as in Rigidity.md. Boozer QS holds only on leaves
  $S_{t_i}$, $t_i\to0$, with arbitrary classes. Then:
  - $dp=0$ and $b=B_0$ constant on $\Gamma$, with $\nabla b=B_0k$;
  - for large $i$, $b$ varies on $S_{t_i}$, the primitive $K_i$ has $\lvert\beta(K_i)\rvert\ge c_0>0$ and nonzero degree
    along $\Gamma$;
  - a zero of the curvature forces $r_i=O(R_i^2)$;
  - if $\kappa>0$ on $\Gamma$, then eventually $(M_i,N_i)=\pm(1,\operatorname{SL}(\Gamma))$ in the positive meridian and
    zero-linking longitude oriented by $B$, and $2\pi\beta(K_i)=m_iB_0L+O(R_i)$;
  - rank two of $\{d(b\circ\Phi^B_t)\}$ at one core point gives $\kappa>0$.

  Evidence: `swarm/M275/review/selections.md`, this addendum §1. Attach to `5a3f3149` (sequence version, duplicate for
  fillings), `df0ad718`, `d26e56f8` and `90812a34`.
- **CLAIM, for the open fact `d26e56f8`:** observations (C) and (D). In the sequence setting, a curvature zero needs
  $\operatorname{tr}\mathcal P=\pm2$, transport of the rectifying plane and $r_i=O(R_i^2)$; with all lines closed, a
  return of order one or two.
- No change to `b99627ae`. Record that O6.1's target reduces at level five to $\kappa'\equiv0$, and that the O5.4
  bound is equivalent to the circle. These are notes, not facts.

## Follow-up

- **No follow-up lane for item 1 as posed.** The argument is checked. Formalizing it duplicates 04 and 05. The circle
  question reduces to work already running (M292 on the meeting angles, M296 on the periodic invariants).
- **Optional, only if `d26e56f8` is wanted.** A short lane on the analytic all-closed constant-pressure case:
  - exclude a curvature zero when $\mathcal P=\pm I$ with quadratic thinning, using analyticity and the
    order-one-or-two return;
  - then, with $\kappa>0$ and classes stabilized at $\pm(1,\operatorname{SL})$, try to extract (E) of `9f1389bc` from
    (C) and the sequence.

  This lies outside R25's aim. I would rate it worthwhile but not urgent.
