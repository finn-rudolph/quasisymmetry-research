# M280 referee report · 20 December 2026

Referee: Claude Opus 5.5, cores 2-3. I reviewed the lane at `5f01d79`: the [brief](BRIEF.md), [brief notes](BRIEF_NOTES.md),
[INBOX](INBOX.md), [notes](NOTES.md), [result](result.md), [split](split.md), the eleven proof files in `proofs/`,
the three scripts and the X316 drafts. The frozen B4 statement in `lean-pressure/` (merged at `c6102f5`) is identical
to the drafts the lane used (`diff` of both `.md` and `.lean`: no difference), so no part of the split is affected by
X316's freeze. My scripts and transcripts are in [review/](review/) and are not committed.

## Important

1. **The split is sound, and B4.1a–d, B4.2, B4.3 and B4.4a are ACCEPTED as written.** I checked every step list line
   by line against the Lean definitions (`IsJointFamily`, `IsFreeCircleAction`, `HasAngularOrbit`,
   `IsRotationSymmetry`, `MatchesRotationOn`, `IsRegularAngularAction` and the frozen 01, 02, 33, 34, 35). B4.2
   assembles B4 from the companions without a gap. The proof lanes for these companions can start from this text.
   One library item is already done: `contDiffOn_orbit` (JointBoozerActionVector.lean:222) takes an arbitrary vector
   `k`, so B4.1a needs no generalization of it.
2. **The new route for the shear input J2 ([B4.5_shear.md](proofs/B4.5_shear.md)) is ACCEPTED.** It avoids
   Cauchy–Kovalevskaya. I checked Steps A–D and Lemma T by hand. I also rederived the shear formula (C_Φ) by a second
   route, internally checked: the Grad–Shafranov second normal derivative and the first variation of the return angle, with
   all geometry computed numerically from the curve. The check is in unit strength $\Phi_0=1$ with arbitrary
   $\Phi_1=2(P_0-p')$; general $\Phi_0$ follows by the lane's exact reduction C′. The two agree to $3\cdot10^{-28}$ at
   four shapes and five data pairs each ([review/gs_shear.py](review/gs_shear.py)). **Consequence for the graph:** the shear argument uses flux jets of
   $|B|^2$ of order $\le2$ only. So shear holds at every rotational isodynamic join of transverse order $\ge3$, not
   only at infinite order (proposed text below).
3. **Part 3 verdict: ACCEPTED as the route decision.** The finite-order case goes to M181 for every order, behind
   B4.4a. The lane's claim that shear can vanish at order two was a CLAIM. It is now **ACCEPTED**. My check shows
   three things. The cubic-family meridian satisfies the order-two condition for every $p'(0)$. Formula (C_Φ) gives
   the actual shear for arbitrary $(A'(0),p'(0))$. At $p'(0)=P_0$ the zero of the shear (for example $A'(0)=2.785779$
   at $e=1/2$) violates (B′), so the order is exactly two. Existence then follows from Cauchy–Kovalevskaya for the
   Grad–Shafranov Cauchy problem on an analytic closed curve.
4. **Answer to the orchestrator's question (row orders).** Both lists are right, for different objects. E1b uses the
   constraint (6) and its first five $P$-derivatives on the six unknowns $U$, rows 0–5, of orders $(5,5,6,7,8,9)$
   (rotation.md l. 87). The observations O, E2a and E2b use one more row, row 6, of order 10. Rows 0–5 are solved for
   $U$ at a chosen point, and row 6 divided by $\mu^8$ gives the row $B_{*,n}V$ (sources.md l. 90, 101). The first
   six rows are the same in both uses (sources.md l. 92). E1b keeps the $w$ column as $W$. O drops $Hw$ and carries
   the source vector $V$. So R should state rows 0–6 with orders $(5,5,6,7,8,9,10)$. E1 reads rows 0–5 and O reads
   all seven.
5. **No gap in X186, M181 or M186**, in the parts expanded (agreeing with the lane). No accepted fact needs a
   change. What is still not Lean-ready: B4.4b and B4.4c (only an outline against M181), and the rows R.1–R.6 as
   identities.
6. **For M289 (shear at a single QS surface).** The two shear results above are data points for that question,
   in axisymmetry and at an isodynamic surface ($|B|$ constant on it). Transverse order $\ge3$ forces
   $\Theta'(0)\ne0$, so the rotational transform has nonzero derivative. At order exactly two, $\Theta'(0)=0$ occurs
   (analytic, by Cauchy–Kovalevskaya). Formula (C_Φ) gives $\Theta'(0)$ for any order $\ge2$ in closed form.

## Verdicts

Throughout: the setting is B4's regular band with `IsQuasisymmetricOn` on every leaf (separate angles, pairs and
profiles; constant profiles anywhere), real smooth data, one joint family on the local label interval.

| Result | Statement and scope | Grade | Evidence and what is missing |
|---|---|---|---|
| Split ([split.md](split.md)) | B4 = B4.2(01, B4.1a–d, B4.3, B4.4, B4.5). Three new definitions: `IsFamilyTranslation`, `HasFluxStrengthJet`, `FrontierSetting`. The local companions are stated in one family on their whole interval. The trichotomy at $t_0$ is pure logic on the least $j$ with $\partial_t^jF(X_tu)$ non-constant in $u$. | **ACCEPTED** | I checked that the statements are true given the accepted mathematics, that they can be written with the existing definitions, and that B4.2 assembles them. `iteratedDeriv` at an interior $t_0$ is local, so values of `X t` outside $I$ do not matter. |
| B4.1a (family translation) | Existence of $\Phi,Z$ with `IsFamilyTranslation` for any coprime $(M,N)$. Invariance of $s$ and $Y=B/F$; $\det D\Phi_v=F/F\circ\Phi_v$; $A,w$ smooth with $A^2+w^2>0$. | **ACCEPTED** | [B4.1.md](proofs/B4.1.md) L1–L4, Steps 1–5, all checked. `contDiffOn_orbit` is already general in `k` (needs `FrameHyp`, which `frameHyp_of_band` gives). |
| B4.1b (rotation is a translation) | `IsRotationSymmetry V ∅ B s I o e`, $\|e\|=1$ and a family on $I$ give coprime $(M,N)$ with `IsFamilyTranslation … (rotatePoint o e) (rotationField o e)`. | **ACCEPTED** | Steps 1–9 checked. Step 4 ($D\tau_v=\mathrm{id}$ from L2) and Step 7 (primitivity from fixed points of $T_{2\pi/g}$) are complete. |
| B4.1c (symmetry from agreement) | $Z=R$ on the leaves of a band interval $E$ gives $\mathrm{Sym}(E)$ and $\Phi_v=T_v$ on $V_E$. | **ACCEPTED** | ODE uniqueness, then $D\Phi_v=Q_v$ on the open $V_E$. |
| B4.1d (identities (1) with $\lambda$) | $[Z,B]=\sigma B$, $\operatorname{div}Z=-\sigma$, $\mathcal L_ZB^\flat=\lambda\,ds$, $(B\lambda)\nabla s=-\sigma\nabla p$, zero $Z$-means, and the departure identities for $v=Z-R$. | **ACCEPTED** | Steps 1–7 checked. With $\lambda=-wh_a$ these give X186 (1), including $Bh_a=p'\sigma_a$. |
| Restriction and label reversal | Band, family, `IsFamilyTranslation`, `HasFluxStrengthJet` and `MatchesRotationOn` restrict to band intervals and reverse under $s\mapsto-s$. | **ACCEPTED** | Routine. Under reversal the rows become $b_i,-c_i$ and the jets change by $(-1)^j$. |
| B4.2 (assembly) | The maximal symmetric band interval $D^*$ is all of $I$. | **ACCEPTED** | Steps 0–9 checked, including $W=E_0\cap(d,t_0)\subseteq D^*$ and the vector from B4.1b on $W$. No continuity at an endpoint is needed because $I$ is open. |
| B4.3 (varying frontier) | `FrontierSetting` and non-constant strength on $S_{t_0}$ give `Continues`. | **ACCEPTED** | Steps 1–7 checked against 01's `HasFixedPhaseLine`, 02's `orientation` and 35. The known side is used at one leaf $t_1<t_0$ and through 35. |
| B4.4a (common line at finite order) | At finite order $n_0\ge1$: a punctured two-sided neighbourhood of varying leaves; $F\circ\Phi_v=F$ there; flat match of $Z-R$ on $S_{t_0}$. | **ACCEPTED** | [B4.4 §3](proofs/B4.4.md#3-proof-of-b44a). A Taylor expansion uniform in $u$ replaces the Fourier coefficient of M181 §1. |
| B4.4 from B4.4a–c (§4) | With $\Psi=\int w$: `IsRegularAngularAction V_E B s E Φ Z Ψ A w`, then B4.4b ($A(t_0)=0$) or B4.4c ($A(t_0)\ne0$). | **ACCEPTED** | I checked every field. `orbit` and `orientation` are vacuous at $t_0$ because constant strength admits no primitive representation. `decomposition` is the triple-product identity. |
| B4.4b, B4.4c (statements) | M181 Theorems 1 and 2 with `HasIsodynamicJoin` in place of `HasAngularLeaves` and a flat match on $S_{t_0}$. | **accepted in outline** | The statements fit M181's proofs, which use the one-sided rotation only through flatness. **Missing:** step lists. Proposition A at nonzero pairing against the Lean route of `ZeroJoinHigh` is not written, and Proposition B is a close-to-step list in M181 but not expanded here. |
| Part 3: input table ([B4.4 §1](proofs/B4.4.md#1-verdict-on-part-3)) | The common-line rotation estimate reads $w\ne0$, $H=0$ (order $\ge1$), $A\ne0$, $P_0\ne0$, $\lvert J\rvert\ge c$, two simple turns (order $\ge2$), and shear (order $\ge3$). | **ACCEPTED** | M181 Lemmas 1, 3, 4(b); shell check; Step A of the shear file. At order 1, $J=(1+\eta)\rho X\mathcal H/b$ vanishes where $X\mathcal H$ does, and $A(t_0)=0$ is possible. |
| Part 3: shear can vanish at order 2 | At a rotational isodynamic join of order exactly two, $\Theta'(0)=0$ occurs: in unit strength with $p'(0)=P_0$, at $A'(0)=A_0(2K_0-a_0P_0)I_2/I_1$, with $a_0=A_0^2$, e.g. $2.785779$ at $e=1/2$, $m=1$. | **ACCEPTED** (was CLAIM) | [review/gs_shear.txt](review/gs_shear.txt): the family curve satisfies the order-two condition $X F\equiv2(P_0-p')$ (spread $\le1.3\cdot10^{-29}$). (C_Φ) equals the GS first variation, and the zero violates (B′). Existence: Cauchy–Kovalevskaya for the Grad–Shafranov Cauchy problem with analytic data on the analytic closed curve $t\mapsto(\sqrt{m(1+e\cos t)},z(t))$. Order exactly two because order $\ge3$ implies (B′). |
| Part 3: route verdict | B4.4 uses M181 for all finite orders. The flat frontier could absorb only orders $\ge3$, which saves nothing because order 1 needs M181 anyway. | **ACCEPTED** as a recommendation | That there is *no* short proof is a judgment, not a theorem. I found none either; see Open questions 1–2. |
| J1 (join geometry, [B4.5_J1.md](proofs/B4.5_J1.md)) | Items 1–7, the normal force balance (N), (F1)–(F3), $j_u$ (X155 (22)), and the infinite-order form. | **ACCEPTED** | Checked by hand. (N) is confirmed numerically on the family curve by my GS check, as the order-two condition. |
| J2 (shear, [B4.5_shear.md](proofs/B4.5_shear.md)) | In the flat setting, and at any order $\ge3$: $c_1c_2'-c_2c_1'\ne0$ at $t_0$, equivalently $\Theta'(0^-)\ne0$. Uses flux jets of $F$ of order $\le2$. | **ACCEPTED** | Steps A, B (three coefficients, (B′)), C, C′ checked by hand. D0, D1, D3 (accepted algebra) and D5 rechecked. Lemma T Steps 1–5 checked, including absolute convergence and the vanishing boundary term. D4(i, ii) checked by hand. A second derivation of (C_Φ) through GS (internally checked) ([review/gs_shear.py](review/gs_shear.py)), and D3.2's substitution numerically. The transfer to the rows (det $y,y'=\tau_0^2q_B'$) checked. |
| C (error calculus), I1–I3 | Classes $\mathfrak L,\mathfrak Q,\mathfrak E^\kappa$; rules 1–6; the slab interpolation with the order of choices; C.1, C.3, C.5. | **ACCEPTED** | Checked, including the exponent bookkeeping in I3 and the choice $M=\lceil2m/(1-\gamma)^2\rceil+1$. |
| G (level map) | Construction, G.1–G.4. | **accepted in outline** | The argument is right. The induction for $\partial^\alpha E$ in G.3 is a sketch. |
| E1b ([B4.5_E1b.md](proofs/B4.5_E1b.md)) | (9), (10), (11), propagation, explicit leading inverse ($\det\mathcal F=\pm(-B_0)q(\mathbf r)q(\mathbf rN_2)$, $q(\mathbf r)=\beta((1+\eta)r_d^2+\rho^{-2}r_u^2)$), $j_1=7$. | **ACCEPTED**, given R.1–R.6 | R.1–R.6 are rows.py assertions, ACCEPTED in X186. Steps 3–5 and 11 verified exactly ([review/e1b_and_d3.txt](review/e1b_and_d3.txt)). Steps 7–12 checked by hand. |
| E1a, E1c | The transverse estimate (7); the last torus, both cases, circle interpolation with $m'=960$. | **accepted in outline** | E1c Cases 1–2 checked with all exponents ($a_H^{-1/160}\le N^{1/16}$, $N^{-2}<\tau^{4/3}$). E1a checked in its steps. |
| S.1–S.7 | Components, exact phase, uniformity in the slope, slope weights. | **ACCEPTED** for S.1–S.6; **accepted in outline** for S.7 | S.1 (slope locally constant; $K_rh_a=0$ by density) and S.2 (flatness of $h_a$ off $\mathcal O$ by first-order shear) checked in full. S.2 replaces "Fourier uniqueness at each order" correctly. S.3–S.6 are short and checked (S.5: degree $\le2$ in $(\cos\alpha,\sin\alpha)$; S.6: Wirtinger on zero-mean functions). S.7 rests on the $Z$-mean of $\log F$, not rechecked. |
| O.1, O.3, O.4 | The recursion (19), the base matrix, the join geometry (22). | **ACCEPTED**, O.1 given R | O.1: Steps 3 and 5 checked, with $\Lambda=\sqrt N$, $(d_i)=(5,5,6,7,8,9,10)$ and $d_i-2i-6\le-1$. O.3: I rederived $\mathsf R$ by differentiating $\sigma(m)=e^{-in\Delta S_r}\sigma(m_0)$ twice in $\psi$. O.4 ([B4.5_O4.md](proofs/B4.5_O4.md)): Steps 4–8 by hand (the determinant $2\mathcal J(G_1-G_2)$, the constant term at $r=q_B$ and at $r\to\pm\infty$); (22a–c) in unit and general strength are exact in [shear_algebra.py](shear_algebra.py), rerun. |
| E2a, E2b, Σ | High-mode sources (node lemma, order 18 at alignment, off-alignment Taylor); the three cases at fixed $n$; summation. | **accepted in outline**; E2b §§2–5 **ACCEPTED** given R, S, O | [B4.5_E2b.md](proofs/B4.5_E2b.md) §§2–5 checked line by line: the absorption $V_*\le C(b_r^{-1}+b_r^{-6})V_*+Cb_r^{-8}(Y_0+E)$, $(G_r,0,1)\mathsf R$, the three flat jet identities of §4 Step 3, $\lvert1-e^{ix}\rvert\ge(2/\pi)\lvert x\rvert$ and the loss $\xi^{-1}$ at $r=q_B(0)$ (through J2). Case (i) rests on E1a (outline). E2a: the node lemma, the $h_n$ exponents and Step 10 were checked (one exponent slip, below); off-alignment Step 7 was read, not checked line by line. Σ checked. |
| Sizes, Lean reuse map | 29,000–52,000 Lean lines for B4 (sum of split.md's table). | **CLAIM** (estimate) | For scale: 34's `ZeroJoin*` files have 14,394 lines (wc). `Join.ha : α c = 0` (ZeroJoinHighJoin.lean:37, in the structure at l. 18) and the files reading `pairing_zero` (ZeroJoinEstimates, ZeroJoinFacts, ZeroJoinMeridianCollar) confirmed by grep. |

## Errors and overstatements

No mathematical error. Small inaccuracies:

* [B4.1.md, Library gaps](proofs/B4.1.md#library-gaps) and [result.md, Library gaps](result.md#library-gaps):
  "check whether `contDiffOn_orbit` … is stated for an arbitrary integral vector; if not, generalize it". It is
  already general (`(k : ℝ × ℝ)`, JointBoozerActionVector.lean:222). The `RegularAction*` lemmas I did not check.
* [result.md, Important 2](result.md#important) and [B4.4 §1 item 2](proofs/B4.4.md#1-verdict-on-part-3): "that an
  equilibrium of order exactly two realizes the zero is a CLAIM". It is now checked (verdict above). Correct
  statement: ACCEPTED, with Cauchy–Kovalevskaya as the external input.
* [B4.5_E1b.md §5](proofs/B4.5_E1b.md#5-the-number-of-source-derivatives-j_1), last sentence: says B4.5.md has
  "$j_1\le8$". B4.5.md now says $j_1=7$. Harmless.
* [expansions §6 Step 10](proofs/B4.5_expansions.md#6-observations-at-chosen-points-with-moving-bases-o-e2a):
  with $j_1/m''<1/1280$ the interpolated exponent is $(1+\tfrac1{640})(1-j_1/m'')$. That can fall just short of
  $1+\tfrac1{1280}$, by at most $1/819200$ (I3 gives the exponent $(1+\tfrac1{640})(1-j/m'')$). Take
  $j_1/m''\le1/2560$, or state E2a with $\eta_0=1/1500$. Any fixed $\eta_0>0$ suffices for E1.
* The row-order lists $(5,5,6,7,8,9)$ in E1b and $(5,5,6,7,8,9,10)$ in B4.5.md R are consistent (Important 4). R
  should say that E1 reads rows 0–5.

## Reproduction

All runs through `swarm/sw run M280` with `SW_CORES=2-3 SW_THREADS=1`, from the repository root.

| Command | Time | Result |
|---|---|---|
| `swarm/sw run M280 swarm/M280/shear_check.py` | 0.93 s | exit 0, stdout identical to [shear_check.txt](shear_check.txt) |
| `swarm/sw run M280 swarm/M280/shear_algebra.py` | 1.42 s | exit 0, identical to [shear_algebra.txt](shear_algebra.txt) |
| `swarm/sw run M280 swarm/M280/shear_scan.py` | 6.54 s | exit 0, identical to [shear_scan.txt](shear_scan.txt) |
| `swarm/sw run M280 swarm/M280/review/gs_shear.py` | 3.9 s | exit 0, [review/gs_shear.txt](review/gs_shear.txt) |
| `swarm/sw run M280 swarm/M280/review/e1b_and_d3.py` | 0.8 s | exit 0, [review/e1b_and_d3.txt](review/e1b_and_d3.txt) |

**What gs_shear.py checks, by a route separate from the lane's.** It does not use (F1)–(F3), (N) or Lemma T.

1. Sympy: for $B=(\psi_z/\rho,A(\psi)/\rho,-\psi_\rho/\rho)$, $(\operatorname{curl}B)\times B-\nabla p(\psi)
   =-(\Delta^*\psi+xp'+AA')\nabla\psi/x$.
2. The family meridian is built from $(e,v,m)$. The closure root $v(e)$ comes from the height $z(\pi)=0$, not from
   the lane's $\langle\cos t\rangle$ form. The normal is computed geometrically and agrees with
   $(\rho U_0,\pm\sqrt c)/G$. $X F$ is constant along the curve for every $p'$ (order two).
3. $\psi_{NN}=\Delta^*\psi+\psi_\rho/\rho+kG$, with $k$ the numerical signed curvature. Then
   $\Theta'(0)=\oint[A'/(\rho G)-(A/(\rho G))(N_\rho/(\rho G)+\psi_{NN}/G^2+k/G)]\,dl$, compared with (C_Φ) for five
   pairs $(A',p')$ at $(e,m)=(0.1,1),(0.5,1),(0.5,3),(0.9,1)$. Largest difference $2.7\cdot10^{-28}$ absolute,
   $1.4\cdot10^{-28}$ relative to $\max(1,\lvert\Theta'\rvert)$. At the
   shell value of $A'$ this reproduces $-6.327991627$ at $e=1/2$, the M186 referee's elliptic-integral value.

The lane's citations to X186, M181, M186, X155 and the Lean files it names are in git (`git ls-files
--error-unmatch`). The lemma names it cites (`exists_node_le_abs`, `norm_le_of_node`,
`integral_rotateBack_flow_eq_zero`, `return_identity`, `norm_exp_mul_I_sub_one_mul_le`,
`abs_iteratedDeriv_le_interp`) exist at the stated places. No cluster work was needed.

## Relation to the graph

The split, the companion statements and the step lists are a blueprint, not graph facts. They formalize `cb833b77`
(B4) with `f78b2eda` at finite order and `458d64a3`, `0eb11dc3` at infinite order. Nothing in the lane contradicts
a fact. Two results are new and belong to the graph.

**Extension of [0eb11dc3](../../knowledge/graph/0eb11dc3.md) (shear), new scope: finite order $\ge3$, and a
CK-free proof.**

> **Proved, ACCEPTED.** Take a smooth nonvanishing axisymmetric MHS field $B=(\psi_z/\rho,A(\psi)/\rho,-\psi_\rho/\rho)$
> on one side of a compact regular level $S_0=\{\psi=0\}$ off the axis, with $p=p(\psi)$ and $F=|B|^2$ constant on
> $S_0$. Suppose the one-sided transverse derivatives of $F$ of order $\le2$ are constant on $S_0$ (transverse order
> $\ge3$, including infinite order). Then the azimuthal advance per poloidal turn $\Theta(\psi)=\oint A/(\rho|\nabla\psi|)\,dl$
> has $\Theta'(0)\ne0$. Explicitly, with $\Phi_0=F|_{S_0}$, $\Phi_1=XF|_{S_0}$, $P_0=p'+\Phi_1/2$, the constant $K_0$
> of $\psi_\rho=\rho(K_0-P_0\rho^2/2)$ on $S_0$ and $c(x)=x\Phi_0-A_0^2-x(K_0-P_0x/2)^2$:
> $$\Theta'(0)=\int_{x_-}^{x_+}\frac{(A'\Phi_0-\tfrac12\Phi_1A_0)(x\Phi_0-A_0^2)+A_0(A_0^2P_0-2\Phi_0K_0)}{(x\Phi_0-A_0^2)^2\sqrt{c(x)}}\,dx ,$$
> valid already at order $\ge2$. At order $\ge3$ the three profile equations (B) at the join make it nonzero.
> Evidence: [M280 B4.5_shear.md](proofs/B4.5_shear.md) (profile equations by pointwise algebra on $S_0$; Lemma T,
> transport of integrals over the cubic; D0–D5), [shear_algebra.txt](shear_algebra.txt), and the referee's
> second derivation of the formula through GS, internally checked ([REVIEW](REVIEW.md#reproduction), `review/gs_shear.txt`, numerical to
> $3\cdot10^{-28}$ in unit strength). No Cauchy–Kovalevskaya step and no analytic model shell.

**New fact (order two): shear can vanish at a rotational isodynamic join of transverse order exactly two.**

> **Proved, ACCEPTED.** On every member of the closed cubic family of [0eb11dc3](../../knowledge/graph/0eb11dc3.md)
> (unit strength, $P_0>0$), the Grad–Shafranov Cauchy problem with $\psi=0$ and $|\nabla\psi|=\sqrt{x-A_0^2}$ on the
> meridian and analytic profiles gives an analytic axisymmetric equilibrium on a two-sided collar. In it $S_0$ is
> isodynamic of order $\ge2$ for every $p'(0)$, with $XF=2(P_0-p'(0))$ on $S_0$. With $p'(0)=P_0$ the shear is
> $A'(0)I_1+A_0(A_0^2P_0-2K_0)I_2$, $I_i=\int dx/((x-A_0^2)^i\sqrt c)>0$. It vanishes at
> $A'(0)=A_0(2K_0-A_0^2P_0)I_2/I_1$ (for example $2.785779$ at $e=1/2$, $m=1$). For this value the order is exactly
> two, because order $\ge3$ forces (B′). All leaves near $S_0$ vary and are quasisymmetric (axisymmetric). Evidence:
> [M280 B4.4 §1](proofs/B4.4.md#1-verdict-on-part-3), [shear_check.txt](shear_check.txt), referee check
> `review/gs_shear.txt`; external input: Cauchy–Kovalevskaya. Scope: a counterexample to an *input* of the
> flat-frontier proof at order two, not to any theorem.

**Note for [f78b2eda](../../knowledge/graph/f78b2eda.md), not a new fact.** The flat-frontier (common-line) argument
of X186 needs, at a finite-order join, $A\ne0$ and $\lvert J\rvert\ge c$ (order $\ge2$) and shear (order $\ge3$). The
finite-order case therefore keeps M181's proof, at least at orders 1 and 2.

## Open questions

1. At a finite-order isodynamic join of order $j\ge2$ with common line ($\sigma=0$), does the rotation estimate E1
   go through without shear and without Proposition A? The lane's sketch ([B4.4 §6](proofs/B4.4.md#6-an-idea-not-pursued)):
   the six rows give $h=\pm\mathcal G\,W+$ small, $Ph=0$ and $(P-p_u)W=$ small transport both with bounded factors, and
   $\mathcal G$ has a near-zero and a maximum on each meridian, so two points give $h$ and $W$ small. The threshold
   $a_H\ge N^{-K}$ with $K>3j/2$ removes the second case of rotation.md §4. Not checked by the lane or by me.
2. At order one with $A(t_0)\ne0$, $J$ has isolated zeros of finite order on the join ($J_0$ analytic and not
   identically zero, M181 Lemma 4(a)). Can these zeros be treated like the turns in E1b, as bad arcs of length
   $O(\Lambda^{-1/k})$ with bounded propagation, so that E1 replaces Proposition A's polynomial for all finite
   orders?
3. At the order-two join with zero shear above, is the rotational transform constant on a one-sided interval for
   some equilibrium? If not, density of irrational leaves holds at every finite order and only the quantitative use
   of shear in E1c Case 2 remains.

## What it answers

The brief had three parts.

**Part 1, the split with statements.** Done, and correct. B4 is local at one surface in one chart family. The only
global object is the maximal symmetric interval. Flatness and the trichotomy need no Fourier series.

**Part 2, Lean-ready proofs.** Complete for B4.1a–d, B4.2, B4.3, B4.4a and the B4.4 assembly. Complete for J1, J2,
C, E1b, S.1–S.6, O.1, O.3, O.4 and E2b §§2–5. Detailed and right in outline for G, E1a, E1c, S.7, E2a, E2b Case (i)
and Σ. All five places the brief named as terse are expanded with the order of choices. The exact phase of check §5 is used
throughout, which removes $E_\sigma$ and the integrated errors.

**Part 3, the finite-order join.** Answered: M181 for all finite orders. The flat frontier absorbs only orders
$\ge3$. The obstruction at order two is now a proved example.

What is missing for B4's proof lanes:
* B4.4b and B4.4c. These are the largest unexpanded piece: 6,000–12,000 lines by the lane's estimate, with
  Proposition A at nonzero pairing written against the Lean route.
* The rows R.1–R.6 as `ring` identities.

**Premise.** The brief asked for what the project needs: B4 is the critical path of `QS.Rigidity`. The split
confirms the planner's picture with one improvement, the local family that removes all gluing. It also shows the
cost. B4 is about 29,000–52,000 Lean lines by the lane's estimates, against 14,394 lines in 34's `ZeroJoin*` files. It dominates the formalization of `QS.Rigidity`.
If the round wants a lighter build, questions 1–2 above are where a mathematics lane could save the most. Each
could remove the new nonzero-pairing coefficient tests, 3,000–6,000 lines.

## Tools and techniques

* **Lemma T** (transport of $\int g\,c^{-1/2}d\rho$ over the moving cubic along $\xi_0=f/G^2$, using the profile
  identity (∗)). It turns statements about a formal family into one-variable calculus with an exactly vanishing
  boundary term, with no contour integral and no model shell. It should be reusable wherever M181 or M186 argue
  through the analytic model shell.
* **The shear formula (C_Φ)** for any isodynamic rotational join of order $\ge2$, in closed form. My cross-check
  suggests a one-line reading. At order $\ge3$, on the level $\psi$ one has $\psi_z^2=c(x;\theta_0+\psi\theta_1)+O(\psi^2)$,
  so $\Theta(\psi)=\Theta_{\rm fam}(\theta_0+\psi\theta_1)+O(\psi^2)$ in the graph chart. Lemma T is the fold-free
  version of this, and is the right choice for Lean.
* **S.2:** flatness of $h_a$ at levels outside $\mathcal O$ by induction on the transverse order, with first-order
  shear only. This is cleaner than Fourier uniqueness at each order.
* **E1b Step 3:** the explicit determinant $\beta((1+\eta)r_d^2+\rho^{-2}r_u^2)$ in place of compactness. It also
  gives Proposition A's first factor at any pairing ([B4.4 §5 pointer 1](proofs/B4.4.md#5-outline-of-b44b-and-b44c-with-the-reuse-of-34)).

## Next steps

1. **Start the proof lanes for B4.1a–d, B4.2 and B4.3 now** (statements first; ACCEPTED here). B4.4a can go with
   B4.1.
2. **J1, J2 and C can also start.** J2's natural-language proof is now refereed.
3. **A mathematics lane for B4.4c,** with a one-hour first test of open questions 1–2. Do E1b's six-row inverse,
   bad arcs at the zeros of $J$ and $\widehat S$, and a two-point elimination of $h$ handle finite order with
   $A(t_0)\ne0$? If not, expand Proposition A against `ZeroJoinHigh`'s failure-sequence route, as the lane proposes.
   Read X155 determinant.md first.
4. **The rows R.1–R.6** as explicit identities for a Lean lane, with the row-order convention of Important 4.
5. Statement lane: put the three definitions of split §2 into `QS/Defs/FamilyTranslation.lean` as written. Add
   the restriction and label-reversal lemmas to B4.1's lane.
