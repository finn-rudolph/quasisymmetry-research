# M289 · Referee review

Referee: Claude Opus 5.5, 20 Dec 2026, from 13:45 EST, cores 14–15. My scripts and logs are in
[review/](review/) (not committed). I read BRIEF.md, BRIEF_NOTES.md, result.md, result_1.md (superseded draft),
NOTES.md, INBOX.md, flat.md, kam.md, shear.md, X167 continuation.md, the X314 review section "Bearing on M281 and
M289", M311's result.md, Sengupta et al. ([refs/Exact_QS_surface.tex](../../refs/Exact_QS_surface.tex)), and the
graph entries the lane cites.

## In short

- **The brief's question is not answered.** For a QS torus that is not a torus of revolution there is still no
  sheared example with nested tori and no theorem, in either regularity. 2baabc0b and 6b43c62c stay open.
- **New and correct for the smooth question (S) at tori of revolution.** A Killing defect that is only *flat* on a
  sheared torus vanishes on each side with constant pressure (Theorem F (2), **ACCEPTED**), or on each side when
  the local shear $\Omega(N,\mathbf B,[N,\mathbf B])$ has no zero there (Theorem F (1), **accepted in outline**).
  With 5b9fce30 and 8115bb9a this gives Corollary F2: a sheared transverse-QA (outside the indicial exception) or
  resonant QS torus of revolution has a rotational neighbourhood in a smooth field under the same side
  conditions. So in those cells (S) has no example. (A) gains nothing there; it was already closed.
- **(S1) is right.** I re-derived it independently. It is the classical relation between transform shear and
  local shear, and it gives no constraint on $\iota'$ from QS on $S$.
- **K1–K4 do not give shear in the brief's sense.** They assume an *exact* real-analytic QS trace with
  Diophantine transform. None is known: N1 is numerical. Under that assumption they give, for each constant
  $\lambda$, a unique analytic Beltrami field near $S$ without symmetry, with $S$ an exact QS invariant torus and
  a nonzero twist $T(\lambda)$. That twist is the derivative of the transform along a Cantor family of KAM tori.
  There is no first integral on any open set, hence no collar, and the pressure is constant. For the vacuum
  extension of the computed trace the lane's numerics show an island chain at $2/3$.
- **The numerics reproduce.**
  - I reran the trace solve from scratch and got bit-identical coefficients.
  - My own evaluation of the traces gives the same $(T)$ residuals, and $a_1$, $a_2$, $T(0)$ to ten digits.
  - The N2 twist run reproduces.
  - My Cartesian check shows the computed extension is harmonic to $\sim10^{-5}$ relative.
  - A Poincaré section confirms the period-3 island chain at $2/3$.
- **Prior work is missing.** Sengupta, Paul, Weitzner and Bhattacharjee already computed exact QH traces with
  non-axisymmetric $|\mathbf B|$ on axisymmetric tori, at finite amplitude. They found the surface equation
  parabolic, which matches the lane's "degenerate principal part". That puts the table row "Rev, transverse
  $N\ne0$" on the same footing as the Gen rows. The lane does not cite them.

## Verdicts

| # | Result (hypotheses) | Grade | Evidence | What is missing |
|---|---|---|---|---|
| F(2) | Smooth MHS collar of compact regular tori $S_s$, $\lvert s\rvert<\delta$; Euclidean Killing $R$ with $[R,\mathbf B]$ flat on $S_0$; $\iota'(0)\ne0$; $p$ constant on $0\le s<\delta$. Then $[R,\mathbf B]=0$, $Rs=0$ on $0\le s<\delta'$. Nothing assumed for $s<0$ | **ACCEPTED** | [flat.md](flat.md) proof (b), read line by line (below) | — |
| F(1) | Same collar, any $p(s)$, $\Omega(N,\mathbf B,[N,\mathbf B])$ without zero on $S_0$ | **accepted in outline** | flat.md proof (a): [X167 continuation.md](../X167/continuation.md) (ACCEPTED) with a second cutoff; I checked every place where X167 uses the known side (below) | the lower-cutoff errors of X167 §§5–6 written out, with derivative orders up to $m+2$ and the order of choices ($\tau$, then $\sigma$) |
| F2a | Smooth filling (a collar suffices), $S$ regular torus of revolution, $\iota'(s_0)\ne0$, transverse QA with finite transform or resonant QS, $p$ constant near $S$. Then $[R,\mathbf B]=0$ near $S$ | **ACCEPTED** | F(2) + 5b9fce30 (smooth: defect flat; the exception needs $dp\ne0$, so it does not occur) + 8115bb9a (resonant: defect flat) | — |
| F2b | As F2, any $p$, $\Omega\ne0$ on $S$, transverse QA outside the exception [rational $\iota$, $dp\ne0$, $\mathcal I=k(k+1)$, $k\ge2$] or resonant | **accepted in outline** | F(1) + the same two facts | as F(1) |
| V | $\operatorname{curl}\mathbf B=\lambda\mathbf B$, $\lambda$ constant, on connected open $W\supset S$, $S$ compact, tangent to $\mathbf B$; $g$ an **orientation-preserving** isometry (any isometry if $\lambda=0$) with $g(S)=S$, $g_*\mathbf B=\mathbf B$ on $S$. Then $g_*\mathbf B=\mathbf B$ on the component of $W\cap g(W)$ containing $S$. Field near $S$ is determined by $(S,\mathbf B\vert_S)$ and $\lambda$ | **ACCEPTED** | flat.md Theorem V: Cauchy data of $w=g_*\mathbf B-\mathbf B$ vanish, $\Delta w=-\lambda^2w$ | result.md l. 73–74 must say orientation-preserving |
| V′ | With 8115bb9a: a transverse QA or resonant QS torus of revolution in a region of constant $\lambda$ has a rotational neighbourhood, with or without shear | **ACCEPTED** | V + 8115bb9a (invariant trace) | — |
| L1 | Irrational regular torus of a filling: QS, helicity and profile depend only on $(S,\mathbf B\vert_S)$; QS trace $\Leftrightarrow$ (T) | **ACCEPTED** | [shear.md](shear.md) §2; I checked that $v\cdot Y=0$, $\lvert v\rvert^2=(G+\iota I)^2/b^2$ is equivalent to $\mathbf B^\flat\vert_S=I\,d\vartheta+G\,d\varphi$, $\lvert\mathbf B\rvert=b$ | — |
| S1 | Nested collar with Boozer coordinates: $\iota'(\psi)/(G+\iota I)=\langle(\mathbf J\cdot\mathbf B/\lvert\mathbf B\rvert^2-2\tau_g)/\lvert\nabla\psi\rvert^2\rangle$ (flat Boozer mean); its QS form (S2) | **ACCEPTED** | independent re-derivation (below); shear_check.py and s1_torus.py rerun | — |
| K1 | Analytic torus $S$, analytic tangent $X$ with $X^\flat\vert_S$ closed, $\lambda\in\mathbb R$: unique analytic $\mathbf B_\lambda$ near $S$, $\operatorname{curl}\mathbf B_\lambda=\lambda\mathbf B_\lambda$, $\mathbf B_\lambda\vert_S=X$ | **ACCEPTED** | [kam.md](kam.md) K1: Cauchy–Kovalevskaya for $\Delta\mathbf B=-\lambda^2\mathbf B$, then the elliptic system for $(E,\delta)$ with zero Cauchy data; the normal part of $E$ vanishes because $X^\flat$ is closed | — (standard; same construction as Enciso and Peralta-Salas, Acta Math. 214 (2015)) |
| K2 | QS trace with Diophantine $\iota$: $S$ is a QS invariant torus of $\mathbf B_\lambda$ in the trace sense; formal Boozer coordinates to all orders; twist $T(\lambda)=(G+\iota I)(\lambda a_1-2a_2)$ | **accepted in outline** | QS by definition (L1); formal normal form standard; twist from S1 | a reference or proof of the formal normal form for divergence-free fields at a Diophantine torus (zero flux at each order) |
| K3 | $T(\lambda)\ne0$: invariant tori of relative measure $\to1$ accumulate at $S$ | **accepted in outline** | twist theorem on the return map (standard) | reference |
| K4 | Irrational $\iota$, $S$ not a torus of revolution: no nonzero Killing field commutes with $\mathbf B_\lambda$ near $S$ | **ACCEPTED** | kam.md K4 (any field with a dense-line invariant torus). The same proof works if $S$ is a torus of revolution and the trace is not rotation-invariant | — |
| K | Combined: an exact force-free field near $S$, without symmetry, $S$ an exact QA torus with nonzero twist, KAM tori accumulating | **CLAIM, conditional** | K1–K4 | an exact analytic QS trace with Diophantine $\iota$ on a non-revolution torus (none known; N1 is numerical). Even then: no collar, no filling, constant pressure only |
| N1 | QA traces, $\iota=(\sqrt5-1)/2$, on $r=r_0(1+\epsilon\cos(2t-p))$, $R_0=1$, $r_0=0.3$, $\epsilon=0.002,0.005$ | **numerical**, residual of (T) $1.9\cdot10^{-10}$ and $2.1\cdot10^{-9}$ in units $r_0^2$; reproduced | trace.py, trace_eps*.txt; my rerun and [review/indep_trace.py](review/indep_trace.py) | existence and analyticity of an exact trace. Small amplitude only (0.2 % and 0.5 % of $r_0$) |
| N2-twist | Vacuum extension of N1 to normal order 10: field-line transform varies at the rate $T(0)$ | **numerical**, $1.4\cdot10^{-7}$; reproduced | extend.py, extend_*.txt; my rerun. My independent Cartesian check ([review/harm_check.py](review/harm_check.py)): the extension is harmonic to $\le1.5\cdot10^{-5}$ (relative $9\cdot10^{-6}$) at the test points, rms $2\cdot10^{-5}$ on a grid | — (consistency evidence; S1 itself is accepted) |
| N2-island | Island chain at $\iota=2/3$, width $5.5$–$6.5\cdot10^{-4}$ in $\rho_0$, at $\epsilon=0.005$ | **numerical** (robust to $K$, step, band limit); **confirmed** by my Poincaré section: three equal $\theta$-gaps and a librating third-return phase | scan_*.txt, lock_eps005.txt; [review/poincare_eps005.txt](review/poincare_eps005.txt); the resonant part of the extension's Laplacian residual is far too small to cause it | amplitude scaling (the $\epsilon=0.002$ test is inconclusive). Meaning: this extension, of this trace, is not integrable near $S$. Nothing follows for other traces |
| T | The table by regularity, resonance, helicity, pressure | correct compilation, with the corrections below | result.md "Table" | — |

### Theorem F, proof (b): what I checked

- **Step 1.** $u=Rs$ is flat. This follows from $Du=-b^s/g$ flat. Modes with $D_\ell(0)=0$ have $D_\ell=\ell_1 s(\iota'(0)+O(s))$. The mean mode follows by differentiating $\int Hu\,d\theta=0$ and inducting. Correct.
- **Step 2.** The weight is $s^{-\tau}$, so $\Phi=\log s$ and $\rho=\lvert\nabla s\rvert/s$. I verified $-(n\rho+\rho\operatorname{div}n)=\lvert\nabla s\rvert^2/s^2-(n\lvert\nabla s\rvert+\lvert\nabla s\rvert\operatorname{div}n)/s\ge c/(2s^2)$. The cross term gives $+\tau\int(c/2s^2)\lvert v\rvert^2$. There are no boundary terms, since $v$ is flat at $S_0$. Combined with $\lVert\nabla v\rVert\le\lVert L_\tau v\rVert+C\tau\lVert v/s\rVert$ and $\lVert v\rVert\le2d\lVert v/s\rVert$, this gives (3) with $C$ independent of $\tau$.
- **Step 3.** $M_\tau<\infty$ by flatness, and the $\chi'$ terms are $O((d''/d)^\tau)$.
- **Steps 4–5.** The one-dimensional identity $\int D_\ell'\lvert f\rvert^2=2\,\mathrm{Re}\int\bar f(D_\ell f)'$ and $\lVert(\partial_s+\tau A)a\rVert\ge\lVert\partial_sa\rVert$ hold because $A'=-1/s^2<0$, without boundary terms. Also $k_1=\lambda v+\lambda'hB$, with $\lambda=\lambda(s)$ smooth on $s\ge0$. The final inequality $1\le2dC'/\sqrt\tau$ is correct.

### Theorem F, proof (a): what I checked

X167 uses $b=0$ on $s<0$ in two ways. First, in the cutoff terms of §3 and in (7), where $\chi'$ multiplies only
$u$ or $b$. Second, implicitly, through $r=Wr_0$ and $q=Wq_0$. These are not small: $R$ is tangent and nonzero
on $S_0$. They enter X167 only through $Br$, $Tr$, $BQ$, $TQ$, angular derivatives and the high part $r_>$. By
(6)–(8), and by the unweighted identities behind them, these are combinations of $b$, $u$, $j$ and their
derivatives, so they are flat on $S_0$ once $u$ is. Under the lower cutoff $\chi_\sigma$, every new error term
is therefore $O_\tau(\sigma^N)$ at fixed $\tau$. X167's constants, including the interpolation in §5 and the
convolution in §6, hold for any compact support. The argument is right. It is a modification, not a rewritten
proof, hence "in outline".

### (S1): independent derivation

Let $\mu=\iota\,d\varphi-d\vartheta$ and $\nu=\sqrt g\,d\vartheta\wedge d\varphi$. X167 (2) gives
$\int_S\mu\wedge\mathcal L_N\mu=\int_S\Omega(N,\mathbf B,[N,\mathbf B])\,\nu$. The periods of $\mu$ and
$\mathcal L_N\mu$ are $(2\pi\iota,-2\pi)$ and $(2\pi\iota',0)$. Hence
$\iota'=\pm\langle\sqrt g\,\Omega(N,\mathbf B,[N,\mathbf B])\rangle$.

Pointwise, let $e=n\times b$. Then $N\times\mathbf B=(\lvert\mathbf B\rvert/\lvert\nabla\psi\rvert)e$. Three
identities enter:
- $e\cdot\nabla_n\mathbf B=-\mathbf J\cdot b+n\cdot\nabla_e\mathbf B$ (curl identity);
- $n\cdot\nabla_e\mathbf B=\lvert\mathbf B\rvert\,\mathrm{II}(e,b)$, since $\mathbf B$ is tangent to all tori;
- $e\cdot\nabla_b n=-\tau_g$.

Together they give
$$\Omega(N,\mathbf B,[N,\mathbf B])=\frac{\lvert\mathbf B\rvert^2}{\lvert\nabla\psi\rvert^2}\Big(2\tau_g-\frac{\mathbf J\cdot\mathbf B}{\lvert\mathbf B\rvert^2}\Big).$$
With $\sqrt g=(G+\iota I)/\lvert\mathbf B\rvert^2$ this is (S1), up to the orientation sign that the lane's
screw-pinch check fixes. I also checked the algebra from (0) to (S2).

## Errors and overstatements

1. **result.md l. 24–41 (headline 4) and l. 225, 226.** "Shear at a QS torus without symmetry is supported
   numerically" and "a sheared QA torus exists by K1–K4 if a trace like N1 exists" are worded too strongly.
   Correct: *nonzero twist* at an exact QS invariant torus of a force-free field without symmetry follows from
   K1–K4 *if an exact analytic QS trace with Diophantine transform exists on a non-revolution torus*. N1 supports
   that numerically. The field then has a Cantor family of tori near $S$ and no first integral on any open set
   (islands at $2/3$ for $\lambda=0$). This is not shear $\iota'(s_0)$ in the brief's sense, which presupposes a
   collar.
2. **result.md l. 40.** "nothing on the invariant tori near it forces $\iota'=0$" is conditional on the same exact
   trace.
3. **result.md l. 73–74 (Theorem V).** "Every Euclidean isometry" should read "every orientation-preserving
   isometry, and every isometry if $\lambda=0$". An orientation-reversing isometry changes the sign of $\lambda$.
   flat.md l. 169 has it right.
4. **result.md l. 17–19.** "The smooth class has no more room than the analytic one: the mechanism of 5a842a33
   cannot act at a sheared torus" holds only in the classes of Theorem F. At a torus of revolution with a pressure
   side on which $\Omega$ has a zero it is open (ae364b1c), as l. 44–47 say. Add "in these classes".
5. **result.md l. 217 (table).** "Rev, resonant, any helicity": on a torus of revolution resonance forces
   $\mathbf B=G\rho^{-2}\partial_\phi$ on $S$, hence $\iota(s_0)=0$ and helicity $(M,0)$. The row says so in its
   parenthesis; "any helicity" is misleading.
6. **result.md l. 225.** 0d9f7da2 is graded *refuted* (no QS torus exists there), not "proved".
7. **Missing literature** (result.md, kam.md):
   - [Sengupta, Paul, Weitzner, Bhattacharjee](../../refs/Exact_QS_surface.tex) computed exact QH traces with
     non-axisymmetric $\lvert\mathbf B\rvert$ on an axisymmetric torus ("Bifurcated solutions", l. 1117 ff.,
     modulation up to $0.4$). They showed that the QS surface equation is parabolic, with a repeated
     characteristic along the field lines (l. 842–849, and l. 1529 for general geometry).
     - Their traces are numerical evidence in the row "Rev, transverse $N\ne0$". K1–K4 apply there as in the
       Gen rows (K4 in the variant above), with the same conditional status.
     - Their parabolic structure is the natural explanation of trace_probe.py's "degenerate principal part"
       and of the fold at $\epsilon=0.05$.
     - The paper is already cited in OPEN_QUESTIONS 2.
   - Plunk and Helander (J. Plasma Phys. 2018; Sengupta et al. l. 474) give an all-orders weakly
     non-axisymmetric expansion for exact vacuum QA on one surface. N1 is its numerical counterpart at a fixed
     surface.
   - K1–K3 are the Cauchy–Kovalevskaya and KAM construction of Enciso and Peralta-Salas, "Existence of knotted
     vortex tubes in steady Euler flows", Acta Math. 214 (2015) 61–134. Their proof combines Beltrami fields in
     a thin tube with KAM theory; I checked the reference online, not its content.
   - Plunk and Helander (J. Plasma Phys. 84 (2018), arXiv 1801.02990), as summarised online, find a large space
     of weakly non-axisymmetric vacuum fields that are QA on one flux surface. They show that globally QA
     non-axisymmetric solutions do not exist in that expansion.

   N1's novelty is narrower than the text suggests: a QA trace on a non-revolution surface, at small amplitude.
   It is not the first numerical exact QS surface.
8. **Files.** The traces `out/*.npz` that extend.py and trace_verify.py read are not in git, and their sha256 is
   not recorded. They are regenerable: my from-scratch rerun of `trace.py 0.002 6 48` gave the same file. For the
   record:
   - `trace_eps0.002_M48_N6.npz` b399fc2e…a1
   - `trace_eps0.005_M48_N8.npz` e007c2f8…cf
   - `trace_eps0.005_M64_N8.npz` 34de697d…5fd
   - `trace_eps0_M24_N1.npz` d2d284fe…b307

   The $(64,6)$ trace at $\epsilon=0.002$ in the N1 table was not saved. The row "(32,4)" and the trace_probe
   output exist only "on screen". Both are incidental.

## Relation to the graph

- **Theorem F: new; it generalizes ff24018c** (one side rotational ⇒ defect zero there ⇒ flat). Proposed text:
  > *Flat Killing defect at a sheared torus.* On a smooth Euclidean MHS collar of compact regular magnetic tori
  > $S_s$, $\lvert s\rvert<\delta$, let $R$ be a Euclidean Killing field with $[R,\mathbf B]$ flat on $S_0$. Then
  > $[R,\mathbf B]=0$ and $Rs=0$ on $0\le s<\delta'$ if (2) $\iota'(0)\ne0$ and $p$ is constant on
  > $0\le s<\delta$ [ACCEPTED, M289 flat.md proof (b)], or (1) $\Omega(N,\mathbf B,[N,\mathbf B])$ has no zero on
  > $S_0$, with any $p(s)$ [accepted in outline, proof (a), X167 with a second cutoff]. The same holds for
  > $s\le0$. Nothing is assumed on the other side.
- **Corollary F2: new for smooth fields.** It upgrades the smooth conclusion of 5b9fce30 and 8115bb9a from
  flatness to rotation. Proposed text:
  > In a smooth collar or filling let $S$ be a regular torus of revolution with $\iota'(s_0)\ne0$. Let $S$ be
  > either transverse QA with finite transform outside the exception of 5b9fce30, or resonant QS. On each side
  > where $p$ is constant near $S$ [ACCEPTED], or where $\Omega(N,\mathbf B,[N,\mathbf B])$ has no zero on $S$
  > [accepted in outline], $\mathbf B$ commutes with the rotation near $S$. Hence there is no strict smooth
  > example of a sheared QS torus in these classes.

  Uses 5b9fce30, 8115bb9a, ff24018c. It does not touch ae364b1c, which stays open: a pressure side with a zero
  of $\Omega$.
- **Theorem V: new as a graph entry, elementary.** Proposed text:
  > If $\operatorname{curl}\mathbf B=\lambda\mathbf B$ with constant $\lambda$ on a connected open set containing a
  > compact surface $S$ tangent to $\mathbf B$, then $\mathbf B$ near $S$ is determined by $(S,\mathbf B\vert_S)$.
  > Every orientation-preserving isometry preserving $S$ and $\mathbf B\vert_S$ preserves $\mathbf B$ (every
  > isometry if $\lambda=0$). With 8115bb9a, a transverse QA or resonant QS torus of revolution in a region of
  > constant $\lambda$ has a rotational neighbourhood, without a shear hypothesis.

  ACCEPTED.
- **(S1): known (classical); new as a graph entry.** Proposed text:
  > In a nested collar with Boozer coordinates,
  > $\iota'(\psi)/(G+\iota I)=\langle(\mathbf J\cdot\mathbf B/\lvert\mathbf B\rvert^2-2\tau_g)/\lvert\nabla\psi\rvert^2\rangle$.
  > Equivalently, X167 (2) with
  > $\Omega(N,\mathbf B,[N,\mathbf B])=\lvert\mathbf B\rvert^2(2\tau_g-\mathbf J\cdot\mathbf B/\lvert\mathbf B\rvert^2)/\lvert\nabla\psi\rvert^2$.
  > On a transverse QS torus the right side is affine in $(I',p')$, and in $\lambda$ with slope
  > $(G+\iota I)\langle\lvert\nabla\psi\rvert^{-2}\rangle>0$ in the force-free case. QS on $S$ does not constrain
  > $\iota'$ at first normal order.

  ACCEPTED. Consistent with 0abde6c6, 7b714b57 (formal jets).
- **K1–K4: new, conditional; best entered as an open question with evidence**, not as an answer to 2baabc0b.
  Proposed text:
  > Let $(S,X)$ be a real-analytic QS trace with Diophantine transform, with $S$ not a torus of revolution, or
  > of revolution with a non-invariant trace. Then for each constant $\lambda$ the unique analytic Beltrami
  > extension has $S$ as an exact QS invariant torus, no commuting Killing field near $S$, and twist
  > $T(\lambda)=(G+\iota I)(\lambda a_1-2a_2)$. If $T(\lambda)\ne0$, KAM tori accumulate at $S$.

  K1, K4 ACCEPTED; K2, K3 accepted in outline; the existence of such a trace is numerical only (N1 on
  non-revolution tori; Sengupta et al. for QH on tori of revolution). No collar.
- **Open question (new):**
  > *Integrable Beltrami extension of a QS trace.* For constant $\lambda$ (vacuum included), a sheared QS collar
  > around a non-revolution torus exists if and only if some analytic QS trace has an integrable extension
  > $\mathbf B_\lambda$ near $S$. Does one?

  Evidence: the vacuum extension of N1 has an island chain at $2/3$ (numerical). The "if and only if" is by
  Theorem V. It refines 2baabc0b in the constant-$\lambda$ cells.
- **Unchanged:** 2baabc0b (open), 6b43c62c (open), ae364b1c (open), 5a842a33. No accepted fact is contradicted.

## Open questions

1. **Exact traces.** Do exact analytic QS traces with Diophantine transform exist on tori that are not tori of
   revolution (or with non-invariant traces on tori of revolution)? This is a degenerate (parabolic, per Sengupta
   et al.) nonlinear system on $T^2$. A KAM or Nash–Moser scheme near a QA torus of revolution is the natural
   route. It would make K1–K4 unconditional.
2. **Integrable extension.** See the open question proposed above.
3. **Smooth two-field continuation.** M311 Theorem 1 (CLAIM, running) gives a *flat* difference for two smooth
   sheared force-free collars with the same $(S,\lvert\mathbf B\rvert_S,\iota(\psi))$. Does the difference vanish?
   This is M289's failure 3 and the smooth half of X314 open question 1.
4. **The fold of N1.** In my evaluation the minimum Jacobian of the angle map is $1.000$, $0.908$, $0.778$ at
   $\epsilon=0$, $0.002$, $0.005$, about linear with slope $-45$. This extrapolates to a fold near
   $\epsilon\approx0.022$, consistent with the lane's failure at $0.05$.
   - Is that a property of the QA trace family on this surface, or of the profile gauge (A without
     $\varphi$-independent modes)?
   - Another profile could move the fold. Sengupta et al. reach finite modulation for QH on axisymmetric
     surfaces.

## What it answers

- **(A).** Nothing new. The Rev cells were closed before (8115bb9a, 5b9fce30). The Gen cells and the indicial
  exception stay open. The lane organizes the known constraints into a table; that is useful but adds no fact.
- **(S) strict.**
  - Theorem F and F2 close the Rev cells with constant pressure on a side (ACCEPTED) or with nonvanishing
    local shear (in outline).
  - Open: a pressure side with a zero of $\Omega$ (ae364b1c), the indicial exception, transverse $N\ne0$ on tori
    of revolution, and every non-revolution torus.
  - The lane correctly notes that the brief's wording, "no Killing field on any open set meeting $S$", is
    stronger than needed for smooth fields. Its results use neighbourhoods of $S$.
- **One-sided (S).** Already ff24018c; nothing new.
- **Constraint short of a theorem.** None new. (S1) shows that $S$ itself constrains nothing at first order,
  which the formal all-order jets of 0abde6c6 and 7b714b57 already implied.
- **Premise.** The brief asked the right question and set the strict smooth version correctly. Its "likely
  failure point" (integrability at the rationals that accumulate at $S$) is exactly where the lane stopped. From
  11:05 on, most of the lane's effort (N1, N2, K1–K4) went to the problem without nested tori. That is outside the brief
  and the problem statement (condition 2 needs nested surfaces). It is useful as clarification: it shows that
  the obstruction, if any, is not local at $S$ or along KAM tori. It does not advance 2baabc0b.
- **Bearing of X314 and M311.**
  - X314's circulation lemma ($\lvert\mathbf B\rvert$ and $\iota$ fix the trace on an irrational torus, CLAIM
    there) and M311's Theorem 1 (CLAIM, not yet refereed) together sharpen the force-free (A) cells. A sheared
    analytic force-free collar with an irrational QS torus would be determined by $(S,\lvert\mathbf B\rvert_S,\iota(\psi))$.
    With M311's Theorem 3, MHS collars would be determined by those data and $p(\psi)$.
  - So every open Gen cell is an existence question for given data, and the only candidate obstruction is
    integrability at the rationals near $\iota(s_0)$. For constant $\lambda$ the profile is not even needed
    (Theorem V).

## Tools and techniques

- **The singular Carleman weight $s^{-\tau}$ (flat.md proof (b)).** It is a Hardy-type weight for defects flat
  on a hypersurface. It replaces X167's large-$k$ pseudo-convexity by $A'/A=-1/s$. It is short and complete in
  the constant-pressure case. It is the right tool for open question 3 and worth trying on ae364b1c. It is not
  yet carried through X167 §§4–6.
- **trace.py.** A Fourier–Galerkin Gauss–Newton solver for QS traces on a prescribed surface; the anisotropic
  truncation is essential. It reproduces bit-identically in 2 minutes and can be reused for other surfaces and
  helicities, for example QH on non-revolution tori.
- **extend.py.** A Cauchy–Kovalevskaya normal series of the harmonic extension in normal coordinates, plus
  field-line twist and resonance scans. My Cartesian check validates it: harmonic to $\sim10^{-5}$ relative.
- **review/indep_trace.py and review/harm_check.py.** Independent checks of traces and extensions, reusable for
  any `out/*.npz`.

## Important

- Do not enter K1–K4 or N1/N2 as an answer to 2baabc0b or to OPEN_QUESTIONS 2.c. They are conditional on an
  exact trace, give twist without a collar, and are constant-pressure only.
- Correct result.md l. 73–74: Theorem V needs orientation-preserving isometries when $\lambda\ne0$.
- Theorem F (2) and F2a can enter the graph as ACCEPTED, F (1) and F2b as accepted in outline.
- The lane's suggested edit of OPEN_QUESTIONS 2.c is fine with two changes:
  - its first point should name the side conditions (constant pressure, or $\Omega$ without zero);
  - its third point should read "nonzero twist at an exact QS invariant torus of a force-free field without
    symmetry is consistent, conditional on an exact trace; the computed example has islands near the torus".

## Next steps

1. **Wait for M311's referee, then a short proof lane: smooth two-field continuation at a sheared
   constant-pressure torus** (open question 3). Use the $s^{-\tau}$ weight with the transport equation along
   $\tilde{\mathbf B}$ for the label difference. Success would make "the smooth class adds only profile
   functions" a theorem for force-free sheared collars.
2. **Do not continue the numerics of N2 as a route to an example.** Closing islands one rational at a time (the
   lane's idea) cannot prove integrability. It is a costly exploration with no decisive outcome.
3. **If the user wants the no-foliation statement made unconditional:** an analysis lane on open question 1
   (existence of exact QS traces near a QA torus of revolution), starting from Sengupta et al.'s parabolic form.
   This is low priority for the problem statement, which needs nested surfaces.
4. **ae364b1c in flat form with the $s^{-\tau}$ weight.** This is the only smooth window left at sheared tori of
   revolution outside the indicial exception.

## Reproduction log

All runs: `SW_CORES=14-15 swarm/sw run M289 swarm/M289/review/<copy>` on copies of the lane's scripts in review/
(so that nothing in `out/` is overwritten).

| Run | Time | Result |
|---|---|---|
| shear_check.py | 1 s | PASS, residuals identically 0 ([review/shear_check_rerun.txt](review/shear_check_rerun.txt)) |
| s1_torus.py | 3 s | output identical to s1_torus.txt |
| trace_verify.py on the two saved traces | 2 s each | identical to trace_verify.txt |
| trace.py 0.002 6 48 from zero initial guess | 2 min | coefficients bit-identical to the lane's npz (sha256 b399fc2e…); residual $1.25\cdot10^{-9}$ ([review/trace_eps002_rerun.txt](review/trace_eps002_rerun.txt)) |
| indep_trace.py on all four traces | 6 s each | see below ([review/indep_trace.txt](review/indep_trace.txt)) |
| extend.py, eps 0.005 trace, 24 4 10 300 | 2 min | identical to extend_eps005.txt; extrapolated twist 13.814480 vs 13.814478 |
| poincare.py (copy of extend.py's set-up plus a Poincaré section at $\varphi=0$), eps 0.005, $\rho_0=0.0100,0.0118,0.0120,0.0124$, 2000 turns | 15 min | the two inside lines leave **exactly three equal gaps** in $\theta$ mod $2\pi$ (0.275, 0.275, 0.271 and 0.248, 0.248, 0.244 of the circle), and their third-return phase $\theta_{3j}-4\pi j$ librates within 0.37 and 0.54 rad. The outside lines are dense (largest gap 0.001, 0.002) and their third-return phase circulates (−99 and +25 rad). So the layer is a period-3 island chain ([review/poincare_eps005.txt](review/poincare_eps005.txt), [review/poincare_gaps.txt](review/poincare_gaps.txt); section in `scratch/M289_referee/sec_eps005.npz`, sha256 d43678fa…716e) |
| harm_check.py (mine): Cartesian 4th-order Laplacian of the lane's $\Phi=\varphi+\kappa\vartheta+\sum f_k\rho^k$ at 40 points, points located by Newton on $y=x+\rho n$, surface data by exact trigonometric interpolation | 7 s per run | $\lvert\Delta\Phi\rvert\le1.5\cdot10^{-5}$ for $\lvert\rho\rvert\le0.012$, relative to $\sum_i\lvert\partial_{ii}\Phi\rvert\approx1$–4 (largest ratio $8.8\cdot10^{-6}$). The value is the same for $h=10^{-3},2\cdot10^{-3},4\cdot10^{-3}$ and for $K=10$ or $8$, so it is a real residual of the series, not a finite-difference or normal-truncation error. Keeping only $f_2$ gives $10^{-2}$–$5\cdot10^{-2}$, so the test sees the higher orders. On a $24\times8$ grid at $\rho=0.012$: rms $1.9\cdot10^{-5}$, max $9.5\cdot10^{-5}$, mostly in high angular harmonics (the products are truncated at twice the band limit). The resonant $(3,-2)$ component is $\le5\cdot10^{-8}$, which gives $\delta B^\rho\sim6\cdot10^{-10}$, against the $\sim2\cdot10^{-7}$ the lane estimates the island needs. So the traced field is the harmonic extension of the band-limited trace to that accuracy, and the island is not an artefact of its error ([review/harm_check_eps005.txt](review/harm_check_eps005.txt), `_h1e-3`, `_h4e-3`, [review/harm_check_grid_eps005.txt](review/harm_check_grid_eps005.txt)) |

indep_trace.py is my own code, independent of trace.py and trace_verify.py. It takes the surface derivatives
from sympy, evaluates the angle map by direct Fourier sums with complex-step derivatives, computes the second
fundamental form from the exact surface, and averages on an offset $301\times61$ grid.

| trace | max\|E1\| | max\|E2\| | $a_1$ | $a_2$ | $T(0)$ | lane |
|---|---|---|---|---|---|---|
| $\epsilon=0$ (24,1) | 1.5e-15 | 1.7e-14 | 11.7775768977 | −6.6055448671 | 13.73861172 | 13.738612 |
| 0.002 (48,6) | 1.25e-9 | 4.3e-10 | 11.8044893565 | −6.6111131503 | 13.75027608 | 11.8044893565, −6.6111131503 |
| 0.005 (48,8) | 1.2e-7 | 4.2e-8 | 11.9530981131 | −6.6417659776 | 13.81447791 | 11.9530981131, −6.6417659776 |
| 0.005 (64,8) | 2.4e-9 | 1.3e-9 | 11.9530981132 | −6.6417659777 | 13.81447791 | 11.9530981132, −6.6417659777 |
