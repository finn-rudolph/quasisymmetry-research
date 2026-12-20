# M290 referee report · 20 December 2026

Referee (Opus), cores 12-13. Lane: [result.md](result.md) at f06fef9, [NOTES.md](NOTES.md), [BRIEF.md](BRIEF.md),
[BRIEF_NOTES.md](BRIEF_NOTES.md), all of [code/](code/) and [out/](out/). I also read OPEN_QUESTIONS §4, M275
[lane/result.md](../M275/lane/result.md) §1 (Lemmas S1–S3) and §11, the [M275 review](../M275/REVIEW.md) on §11, the
[M275 addendum](../M275/REVIEW_addendum.md), [statements/area_condition_vacuum.md](../../statements/area_condition_vacuum.md),
`d1f7594a` and PROBLEM_STATEMENT. The graph has no fact on sums of QS fields (`swarm/sw facts search`). My scripts and
logs are in [review/](review/). Nothing is committed.

## Disposition

The orchestrator asked whether E1–E3 are genuine counterexamples to the question as the user posed it, or artefacts
of the formalization of (B).

1. **E1–E3 are correct, exactly.** I re-derived them in Cartesian coordinates with my own sympy engine. For E1 and E2,
   $T\equiv0$ holds as an exact polynomial identity, for all complex amplitudes and all points. For all three, the
   claimed Euclidean symmetry holds exactly. So they refute the brief's target theorem as written.
2. **The list is not sharp.** I found two more exceptions of the same kind (exact, checked with two engines), plus a vacuum
   one:
   - **E4:** $B_0=0$, $\mathrm{Re}[c_0M_0]+\mathrm{Re}[c_1N_1]$ with $|c_1/c_0|=\lambda/2$ (any phases). The sum is invariant
     under a *horizontal* translation.
   - **E5:** $\mathrm{Re}[cN_0]$ plus the plane wave $(0,\sin\lambda x,\cos\lambda x)$. Equivalently, $B_0=bL$ with the
     $\partial_z$-class summand locked to $b$, as in E3. The sum is $y$-invariant.
   - **V2 (vacuum, not $z$-periodic):** $b\hat z+\nabla(x^2+y^2-2z^2)$ plus a constant horizontal field. The sum is
     axisymmetric about a shifted axis. This refutes "Vacuum has none".

   Prop. B5 is correct only for vertical symmetry axes and $z$-periodic fields. Its tilted-axis sketch fails for horizontal
   translation axes.
3. **Are they genuine counterexamples to the user's question? No.** Question 4 states no theorem. It asks for operations
   that produce *new* QS equilibria, and for the compatibility conditions when the symmetry directions differ. In
   every exception, E1–E5 and V2, the sum is Killing-symmetric: a rigid motion of a member of a known symmetric
   family. No new equilibrium and no non-Killing field arises. They are counterexamples only to the brief's
   axis-dependent formalization:
   - **The intended reading survives.** Read (B) with genuine screws ($m_ik_i\ne0$) and a background $B_0\ne0$, as "near
     a straight axis" and the brief's own first test suggest. Then no exception is known.
     - E1 needs $B_0=0$.
     - E2 and E4 use a rotation; E3 and E5 use a translation.
     - V2 uses both a rotation and a translation, and is not $z$-periodic.
   - **Two are shared-symmetry sums.** E3 and E5 are shared-symmetry sums written about the wrong axis: $(bL_a,u_a)+(\mathrm{Re}\,cN_0,u_a)$,
     and $\partial_y$ shared. They belong to part (A), not to (B).
   - **E1 and E4 lie outside the tube setting of Question 4.** No summand and no sum has a flux tube:
     - in E1, $B_z\equiv0$, the field lines are planar, and the sum has an X-type null line;
     - E4 is a 2-D field with only X-points.
   - **Isodynamic ingredient.** Every Beltrami exception except E4 uses the homogeneous field $\mathrm{Re}\,N_0$, which
     has $|B|$ constant everywhere. PROBLEM_STATEMENT calls such fields degenerate.
4. **What is genuine for the user's question.** After re-splitting, E2, E3 and V2 become honest positive instances in the
   user's two-pair, tube setting. Each has two non-isodynamic Killing-QS tube fields with different symmetry fields
   and a QS sum:
   - two axisymmetric Beltrami fields $\mathrm{Re}\,M_0$ about distinct parallel axes sum to $\mathrm{Re}\,M_0$ about the
     weighted centre (E2′);
   - two vacuum mirror fields do the same (V2′);
   - a translation-invariant field plus a helical field sum to a helical field about another axis (E3′).

   The compatibility condition is that there is a Euclidean $u$ with $L_uP_1=-L_uP_2$. In the cases found, this happens
   because the summands are affine in the transverse variables (a centre-of-mass rule), or because they share a symmetry.
5. **Other results.** A1, A2, A2′, B1 and the edge principle are ACCEPTED. The B1 leading coefficient was re-derived
   independently.
   - **A4 is wrong for translations.** Planar equilibria trade pressure and axial field, and adding $c\hat z$ to *any*
     planar equilibrium gives an equilibrium. A counterexample with $I'\ne0$ is verified exactly. A4 is correct for
     rotations and screws.
6. **The unrun script b_bz2.py.** I ran it (5 s). It closes the five uncovered $\gamma=0$ pairs on a Lundquist background.
   My exact computation closes $(M_n,N_0)$, $n\le4$, and $(M_0,N_j)$, $2\le j\le5$, at $B_0=0$ for all amplitude ratios. It
   is also what found E4.

## Reproduction

`SW_CORES=12-13 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run M290 -u <script>`, from the repository root.

- **Lane scripts.** All 13 output-producing scripts reproduce their committed outputs exactly, apart from the
  wrapper line: test_jets, b_modes, b_subedge, b_bz, b_census, b_null, b_axes, b_circles, vac_order3, vac_order4,
  a2_check_jets, g_leading and b_table. Each takes 0–11 s, except b_table at 114 s. Logs are in
  [review/rerun/](review/rerun/) ([LOG.txt](review/rerun/LOG.txt)).
- **b_bz2.py**, not run by the lane: 5 s, output [review/rerun/b_bz2.txt](review/rerun/b_bz2.txt).
- **Mine:**
  - [review/exceptions.py](review/exceptions.py) → [exceptions.txt](review/exceptions.txt), 5 s. Exact sympy, Cartesian,
    my own operators. It checks E1–E5, E2′, E1′, V2 and V2′, and the A4 translation counterexample.
  - [review/leading.py](review/leading.py) → [leading.txt](review/leading.txt), 68 s. Exact series check of B1 step 6.
  - [review/gamma0_pairs.py](review/gamma0_pairs.py) → [gamma0_pairs.txt](review/gamma0_pairs.txt), 48 s. Exact decision of
    $T(\mathrm{Re}\,M_n+t\,\mathrm{Re}\,N_j)\not\equiv0$ in $t$ at $B_0=0$.
  - [review/e4_jets.py](review/e4_jets.py) → [e4_jets.txt](review/e4_jets.txt), 3 s. E4 with the lane's ball-arithmetic
    jets, a second engine.

  One attempt to evaluate $T$ for E3 symbolically (Bessel functions in Cartesian form) exceeded 2 GB and was dropped.
  It is not needed: $[u,B]=0$ holds exactly.

## Verdicts

| # | Result (hypotheses) | Grade | Evidence / what I did | Missing for next grade |
|---|---|---|---|---|
| 1 | §1 (I1)–(I4) for QS pairs (open-tube definition of Q4). Includes $\mathbf J\cdot\nabla\psi=0$, $\mathbf J=\lambda\mathbf B+\mu\mathbf u$, $h_u\vert_{T\Sigma}$ has the single entry $u(\lvert u\rvert^2)$, and the area/isometry equivalence | ACCEPTED | Re-derived by hand. The area equivalence is already stated in `area_condition_vacuum.md` for $C=1$; (I4) extends it to $C(\psi)$ | — |
| 2 | **A1.** Shared $u$, $u(\lvert B_1+B_2\rvert^2)=0$: $h_u=0$ where $B_1,B_2,u$ are independent | ACCEPTED | Pointwise linear algebra, re-done. This is the sum version of M275 S3's trace trick. It needs only $B_i\cdot u=C_i(\psi_i)$, not M275's (H3) | — |
| 3 | **A2** (sum hypothesis, $h_u\ne0$ densely): $B'=aB+bu$, with $a$ and $b\lvert u\rvert^2$ first integrals and $b\,u(\lvert u\rvert^2)=0$; converse | ACCEPTED | Steps 1–6 checked. Also $[u,B']=0$ and $B'(\beta)=0$ hold | — |
| 4 | **A2′** (stratum $u(\lvert u\rvert^2)\equiv0$, $e\ne0$ densely): every partner is $aB+\beta u/\lvert u\rvert^2$; control $u=p'(\psi)K$ lies on it | ACCEPTED | $\eta=h(u,\cdot)=e\,d\psi$ re-derived; $e=f'\lvert K\rvert^2$ checked. "Every sum is QS" needs $1+a\ne0$ | — |
| 5 | **A3.** Force identity with $\Pi$ | CLAIM (internally checked) | Lane's jet check at 3 points ($\le10^{-60}$), reproduced. I did not re-derive $\Pi$. Its corollary ($\beta=0$: $aB$ is an equilibrium iff $a$ is constant, unless isodynamic) I re-derived: ACCEPTED | An independent expansion of $\operatorname{curl}(aB+\beta w)$ |
| 6 | **A4.** GS form, rotations and screws, generic case: $a$ constant; rotations $I_2^2=a^2I^2+c$; screws $I_2=aI$; sums only $B'=aB$ or $+c\nabla\phi$ with $I'=0$ | ACCEPTED for rotations and screws | Partner equation re-derived from $k\operatorname{div}(\nabla\chi/k)+I_2\,dI_2/d\chi+k\tau I_2+k\,dp_2/d\chi=0$, with $\chi=\int a\,d\psi$. Sum condition $I(I_2-aI)=$ const re-derived. $\operatorname{curl}(K/k)=2qK/k^2$ checked | Non-generic branch (lane says so) |
| 6′ | **A4 for translations** ($K=\partial_z$, $k\equiv1$) | **rejected as stated** | $1$ and $k$ are dependent, so the generic hypothesis never holds, yet the text asserts the rotation result for translations. Correct statement and exact counterexample under Errors 1 | — |
| 7 | §4 (tori): partners are $\alpha(\psi)K+\beta B$; on fillings only rotations; Boozer adds nothing | accepted in outline | Bracket argument checked; uses `fc0f10e6`. Rotations only, so the A4 error does not reach tori | Boozer construction with closed lines is "standard, not written out" |
| 8 | **5.1** Analytic fields: weak QS on one open set implies $T\equiv0$ | ACCEPTED | L4 Lemma 1(b) plus analyticity | — |
| 9 | **B1.** Beltrami, $B_0=bL$, $\lambda b\ne0$, small amplitude, screw-invariant summands (rotations with $z$-periodicity): $T_{11}\equiv0$ iff a summand is $\alpha\partial_xL+\beta\partial_yL$; otherwise $T\not\equiv0$ for small $\epsilon$ | **ACCEPTED** | Proof read line by line: separation argument, analyticity, $F_0'=-2b^2J_1^2/r$. Step 6 re-derived independently ([leading.txt](review/leading.txt)): CK built as curl + curl curl of $\psi\hat z$, exact series. Leading coefficient over formula $=-i$ for $m=0..5$ and symbolic $k$; $G[(1,0)]\equiv0$; $G[N_j]\sim-\tfrac{j+4}2r^{j+1}$; $G[M_n]\sim\tfrac i4(n^2-5n+8)r^n$ | — |
| 10 | **B2.** Vacuum, $B_0=b\hat z$, single modes, per ray. Order 3: $c_{21}\propto k_1^3k_2(k_1^2-k_2^2)(m_1k_2-m_2k_1)$; order 4 when order 3 vanishes | order 3 ACCEPTED; order 4 accepted in outline | Order-3 formula re-derived by hand, sign included. $T_4=-4b^5k^2\,d\varphi_z\wedge d\varphi\wedge d\Psi$ re-derived by hand. $g/\rho^2$: $-k^2/(\lvert m\rvert+1)\to0$ checked. Not re-derived: the $c_{13}$ formula and the $(3,\pm1)$ bookkeeping. Lane's numerical match reproduced | Written derivation of $c_{13}$ and of the edge bookkeeping at order 4 |
| 11 | **B3.** Edge principle: the top Fourier coefficients of $T$ are independent of $B_0$ and of the amplitudes | ACCEPTED | Proof checked: degree-9 count; the exponentials are independent since $m_1k_2-m_2k_1\ne0$ | — |
| 11′ | Certificates: 385 Beltrami pairs, 378 vacuum, 86/91 $M_n$ pairs, 338/354 census | exact (ball certificates), reproduced | Bit-identical reruns. The jets engine is cross-checked against the brief's sympy engine (test_jets). Per pair only | — |
| 12 | **5.5** $\gamma=0$ classification ($N_j$, $M_n$); sub-edge; dilation covariance $T_{\Phi_*B}=\lvert\mu\rvert^4T\circ\Phi^{-1}$ on the $N$-family | ACCEPTED | Classification re-derived: $\partial_wB_z=0$, $\partial_wP=0$, $\partial_{\bar w}Q=-i\lambda B_z$. Dilation re-derived via $\Phi_*N_j=\bar\mu\mu^{-j}N_j$ | — |
| 13 | **E1, E2, E3** | **ACCEPTED** (exact) | [exceptions.txt](review/exceptions.txt). E1, E2: $T\equiv0$ symbolically, all amplitudes; symmetry checked. E3: $[u,bL_a]=[u,\mathrm{Re}\,cN_0]=0$ exactly, $u$ the screw about $a$ | — |
| 14 | **B5.** Euclidean images about a *vertical* axis with exactly two classes are E1–E3; none in vacuum | ACCEPTED for $z$-periodic (Fourier) fields; **rejected** in the generality stated | Graf and class counting checked. Fails without $z$-periodicity: V2. Tilted-axis sketch fails for horizontal axes: E4, E5 | Statement restricted as under Errors 2 |
| 15 | **5.7** Refined claim: weakly QS sums are Euclidean images of symmetric fields, "i.e. E1, E2 or E3" | CLAIM (conjecture); the "i.e." part is false (E4, E5) | Evidence as listed by the lane, plus b_bz2 and my exact $\gamma=0$ decisions | Proof |
| 16 | **5.8** Same circle/helix: sums QS; Lemma B7 (first variation $=dF_1\wedge dG_1\wedge d\Phi$) | ACCEPTED | Both re-derived. Certified different-axis examples reproduced | — |
| 16′ | "Sums about different axes: no, generically" | correct as worded; the non-generic exceptions are missing | E2′, V2′, E1′: affine fields about parallel axes sum to the weighted centre (exact) | List them |
| 17 | (C) bracket: for non-isodynamic $B$ with dense lines, symmetry fields are $\{f(\psi)u\}$ | ACCEPTED | Re-derived | — |
| 18 | (C) table | accepted except the translation rows (6′) and "vacuum has none" | — | — |
| R1 | **E4** (referee): $B_0=0$, $\mathrm{Re}[c_0M_0]+\mathrm{Re}[c_1N_1]$, $\lvert c_1/c_0\rvert=\lambda/2$, any phases. $T\equiv0$; the sum is invariant under a horizontal translation. In $(s,\xi,z)$, $s=\hat n\cdot x$: $B=(\lambda s\sin\lambda z,\ \lambda s\cos\lambda z,\ \cos\lambda z)$, a 2-D Beltrami field with stream function $s\cos\lambda z$, X-points only. For $\lvert c_1/c_0\rvert\ne\lambda/2$ there is no exception at $B_0=0$; with a Lundquist background it fails (sub-edge, b_bz2) | exact (two engines) | gamma0_pairs.txt: the gcd of all coefficient polynomials is $t(2t-1)(2t+1)/4$. exceptions.txt: $T=0$ and $[\partial_x+\partial_y,B]=0$ symbolically. e4_jets.txt: lane jets give a ball containing 0 at $t=\tfrac12$ (3 points, 2 phases) and certified nonzero at $t=0.49$ and $0.51$ | — |
| R2 | **E5** (referee): $\mathrm{Re}[cN_0]+d\,(0,\sin\lambda x,\cos\lambda x)$, all $c,d$. With the B1 convention: $B_0=dL$, the $\partial_z$-class summand $d[(0,\sin\lambda x,\cos\lambda x)-L]$, $K_1=(1,\lambda)$ screw. $\partial_y$ is shared, so $T\equiv0$ | exact | exceptions.txt (Beltrami, invariances, $y$-independence). The $(0,0)$ harmonic of the plane wave is exactly $L$ (averaging by hand) | — |
| R3 | **V2** (referee, vacuum): $B_0=b\hat z$, $B_1=\nabla(x^2+y^2-2z^2)$ ($\partial_\theta$ only), $B_2=(p_1,p_2,0)$ ($\partial_z$, not $\partial_\theta$). The sum is axisymmetric about $-p/2$. It is a genuine tube ($\psi=r^2(b-4z)/2$, not isodynamic). V2′: two mirror fields about parallel axes sum to twice the mirror field about the midpoint | exact | exceptions.txt | — |
| R4 | b_bz2 (1): on Lundquist, sub-edge certificates for $(M_0,N_0)$, $(M_1,N_0)$, $(M_2,N_0)$, $(M_0,N_1)$, $(M_0,N_2)$, giving $T\not\equiv0$ for all $\epsilon_0\epsilon_1\epsilon_2\ne0$. (2): $(M_0,N_2)$ at $B_0=0$, all ratios | exact (ball certificates) | b_bz2.txt. Its resultants are inconclusive for $(M_1,N_0)$ and $(M_2,N_0)$: the true degree is 5 < 7, so the formal resultant vanishes. For $(M_0,N_1)$ they vanish because of the real common root $t=\tfrac12$, which is E4 | — |
| R5 | $B_0=0$, all ratios $t>0$: $T(\mathrm{Re}\,M_n+t\,\mathrm{Re}\,N_j)\not\equiv0$ for $(n,j)=(1,0),(2,0),(3,0),(4,0),(1,1),(0,2),(0,3),(0,4),(0,5)$ | exact | gamma0_pairs.txt: the gcd is $t$ in each case. Phase reduction as in b_bz2 (rotation plus $z$-shift, degree-9 homogeneity) | — |

All evidence files of the lane are in git (`git ls-files swarm/M290`). The review files are not committed.

## Errors and overstatements

1. **A4 for translations** (result.md l. 41–43, 177–200, table l. 509–510).
   - For $K=\partial_z$, $k\equiv1$. The partner equation reads $(\dot p_2/a-ap')+(I_2\dot I_2/a-aII')+a'\lvert\nabla\psi\rvert^2=0$.
   - When $\lvert\nabla\psi\rvert^2$ is not constant on the surfaces: $a$ is constant and $p_2+\tfrac12I_2^2=a^2(p+\tfrac12I^2)+c$,
     with **$I_2$ arbitrary**.
   - Every sum of two such equilibria is an equilibrium, with $p_s=(1+a)^2(p+\tfrac12I^2)-\tfrac12(I+I_2)^2+c$. Directly,
     $\mathbf J\times\hat z=-\nabla I$ is a gradient.
   - Counterexample to "only $B'=aB$ or $+c\nabla z$ with $I'=0$": $\psi=x^2+2y^2$, $I=\psi$, $p=-6\psi-\psi^2/2$, so
     $p''\ne0$ and $u=p'\hat z$ is not Killing. Then $B'=B+c\hat z$ and $2B+c\hat z$ are equilibria with $I'=1$. Verified
     exactly in exceptions.txt.
   - The rotation and screw statements stand.
2. **B5 and "Vacuum has none"** (l. 24–26, 409–433).
   - B5 holds for vertical symmetry axes and fields that are sums of Fourier modes in $z$. That is automatic for genuine
     screws, but not for rotations.
   - V2 is a vacuum counterexample without periodicity, with a nonzero background.
   - The tilted-axis "proof sketch" (l. 432) is wrong for horizontal translation axes: E4 and E5 have discrete
     $z$-spectra.
   - Correct form: "Among Euclidean images of symmetric fields about a *vertical* axis that are $z$-periodic, the two-class
     ones are E1–E3; none in vacuum. With a horizontal translation axis, the Beltrami two-class ones are E4 and E5. In
     vacuum without periodicity, V2."
   - For horizontal translations I checked completeness by hand. The $(\ell,z)$-dependent Beltrami fields are plane waves
     $e^{i(\gamma\ell+kz)}$, which spread over all $(n,k)$ unless $k=0$, plus $\gamma=0$ fields affine in $\ell$. Class counting
     leaves E4 and E5. Other tilted axes are not done.
3. **"The exceptions are E1–E3" / "the only ones"** (l. 11–29, 65–66, 441, 513, 531–533). The list is incomplete (E4, E5, V2).
   - What survives is the qualitative statement: every exception found is a Euclidean image of a symmetric field.
   - The headline "(B) is false as posed" is true. It should say that under the strict reading of "screw" together with
     $B_0\ne0$, no exception is known. Line 22 has only the strict-screw half.
4. **E3's decomposition** (l. 19, 405). $\mathbf B_1=b(L(\cdot-a)-L)$ contains the $(0,0)$ harmonic $(J_0(\lambda\lvert a\rvert)-1)bL$.
   Under B1's convention (no $(0,0)$ harmonic) one has $B_0=bJ_0(\lambda\lvert a\rvert)L$. This is cosmetic, but it also shows that
   E3 can have $B_0=0$, when $J_0(\lambda\lvert a\rvert)=0$.
5. **"Different axes: no generically"** (l. 59, 514). Correct as worded, but the exceptions should be listed: affine fields
   about parallel axes combine by the centre-of-mass rule $\alpha X(\cdot-p)+\beta X(\cdot-q)=(\alpha+\beta)X(\cdot-\tfrac{\alpha p+\beta q}{\alpha+\beta})$,
   for $X=M_0$, $N_1$ or the vacuum mirror field (E2′, E1′, V2′). This includes two genuine axisymmetric tubes.
6. **§8, b_bz2 "not run".** It is now run (R4). Its resultant certificate does not work for $(M_1,N_0)$ and $(M_2,N_0)$, since the
   formal degree is wrong, nor for $(M_0,N_1)$, where the common root is real (E4). R5 replaces it at $B_0=0$.

## Relation to the graph

No fact on sums of QS fields exists. It touches `fc0f10e6` (used, consistent), `d1f7594a` (not used; the brief's caution
about $W=0$ is correct), and M275 §11 (data-preserving maps, cited, accepted by M275's referee). Proposed text:

- **Shared symmetry field is rigid (M290 A1, A2, A2′) · proved, ACCEPTED.** Let $(B_1,u)$ and $(B_2,u)$ be QS pairs (open-tube
  definition of Q4) on a connected open $W$.
  - If $u(\lvert B_1+B_2\rvert^2)=0$, then $L_ug=0$ wherever $B_1,B_2,u$ are independent.
  - If $L_ug\ne0$ on a dense set and the sum is a QS pair, then $B_2=aB_1+\beta u/\lvert u\rvert^2$, with $a$ and $\beta$
    first integrals and $\beta\,u(\lvert u\rvert^2)=0$.
  - The same holds without the sum hypothesis on the stratum $u(\lvert u\rvert^2)\equiv0$, $(L_ug)(u,\nabla\psi)\ne0$ densely,
    which contains $u=p'(\psi)K$ with $p''\ne0$.

  Evidence: result.md §2–3; REVIEW verdicts 2–4.
- **Grad–Shafranov partners (M290 A4, corrected) · proved, ACCEPTED** for rotations and screws, generic surfaces
  ($1,k,k\tau,\lvert\nabla\psi\rvert^2$ independent on each surface).
  - Partners sharing $u=f(\psi)K$, $f'\ne0$, that are equilibria have $a$ constant and $p_2=a^2p+$ const.
  - Rotations: $I_2^2=a^2I^2+c$. Screws: $I_2=aI$.
  - A sum is an equilibrium only if $B'=aB$, or if $c\nabla\phi$ is added to an equilibrium with $I'=0$.
  - Translations: $p_2+\tfrac12I_2^2=a^2(p+\tfrac12I^2)+c$ with $I_2$ free, and every sum is an equilibrium.

  Evidence: result.md §3 A4; REVIEW Errors 1; review/exceptions.txt.
- **Sums with different symmetry fields at small amplitude (M290 B1, B2) · proved, ACCEPTED (B1; B2 at order 3), accepted in
  outline (B2 at order 4).**
  - B1: on the Lundquist background, for screw-, rotation- or translation-invariant Beltrami summands (rotations
    $z$-periodic), the sum is not weakly QS for small nonzero amplitudes, unless a summand is an infinitesimal
    horizontal translation $\alpha\partial_xL+\beta\partial_yL$.
  - B2: on $b\hat z$, for non-parallel single vacuum modes, the sum is not weakly QS along every ray of small amplitudes.
- **Exact QS sums with different symmetry fields are Killing (M290 E1–E3; referee E4, E5, V2) · exact.**
  - In every known case the sum is invariant under a Euclidean motion that is a symmetry of neither summand, or of
    both after re-splitting.
  - The mechanisms are the translation-invariant field $\mathrm{Re}\,N_0$, the centre-of-mass rule for fields affine in
    the transverse variables ($\mathrm{Re}\,M_0$, $\mathrm{Re}\,N_1$, the vacuum mirror field), and a shared symmetry.
  - No non-Killing QS field arises.

  Evidence: review/exceptions.txt, review/gamma0_pairs.txt, review/e4_jets.txt, out/b_bz.txt, out/b_subedge.txt.
- **Open (CLAIM, conjecture), axis-free form of 5.7.** Let $P_1,P_2$ be in one linear class, invariant under Euclidean Killing
  fields $u_1\nparallel u_2$, and non-isodynamic. If $P_1+P_2$ is weakly QS on an open set, is $P_1+P_2$ invariant under a
  Euclidean Killing field? Evidence: B1, B2, edge certificates, b_bz2, the exact $\gamma=0$ decisions; no counterexample.
- **Open.** Under the strict reading (genuine screws $m_ik_i\ne0$) with a background $B_0\ne0$, is the sum never weakly QS?
  No exception is known. E1 needs $B_0=0$. B1 proves it at small amplitude, with no exception for strict screws.

## Open questions

1. The axis-free conjecture above. Equivalently, for Killing-QS sums: classify $(P_1,P_2,u)$ in a linear class with
   $L_uP_1=-L_uP_2$, $u\in\mathfrak e(3)$, $L_{u_i}P_i=0$. Is it always the affine-centre mechanism or a shared symmetry?
2. Are the $\gamma=0$ pairs $(M_n,N_0)$ and $(M_0,N_j)$ with larger $n,j$ ever weakly QS? Covered here: $n\le4$, $j\le5$ at $B_0=0$,
   and $n\le2$, $j\le2$ on Lundquist.
3. Tilted (non-vertical, non-horizontal) symmetry axes. Is there any two-class Euclidean image besides E4 and E5?
4. Strata S1 and S2 of (A), the non-generic Grad–Shafranov branch, and sums with pressure and different $u$ (the lane's §9).

## What it answers

- **(A) settles the shared-$u$ case.** A shared symmetry field gives one surface family and two flux-function freedoms,
  and force balance reduces to the toroidal-field shift. This holds for rotations and screws. Translations are more
  flexible, which does not matter on tori.
- **(B), the main question, is not settled at finite amplitude.**
  - Every QS sum known is Killing.
  - The negative statement is proved only at small amplitude, and for finite tables of mode pairs at all amplitudes.
  - For the project this is the point that matters: superposition is no route to a non-Killing QS field. Nothing
    found contradicts that.
- **Premise check.** The brief's (B) fixes one straight axis and a doubly symmetric $B_0$, and classifies summands by their
  symmetry class about that axis.
  - "Different symmetry" in that sense is a property of the decomposition, not of the field. E3 and E5 are
    shared-symmetry sums, and every field in a linear class can be split many ways.
  - The faithful formulation of Question 4 is the axis-free one above, with tube and non-isodynamic summands.
  - The lane answered the brief faithfully. Its headline should be read as "only rigid motions of symmetric fields", not
    as new structure.
- **The round's aim** (formalization) is not served, as the brief says.

## Tools and techniques

- **Edge principle (B3).** The top Fourier coefficients of a polynomial invariant of a mode sum are amplitude- and
  background-free, and they are the invariant of the complexified sum $s\beta_1+\beta_2$. This works for any polynomial
  test, such as the triple product with pressure, the two-term form, or M295/M302-type closed-form searches.
- **Exact $\gamma=0$ polynomial engine** (review/gamma0_pairs.py). For fields polynomial in $x,y,e^{\pm i\lambda z}$, $T$ is an exact
  polynomial, and the exceptional amplitude ratios are the roots of the gcd of its coefficients. It is fast (< 30 s per
  pair) and it found E4.
- **Centre-of-mass rule** for transversally affine fields, and $N_0$ as a universal shift absorber. These explain all
  Beltrami exceptions.
- **Lemma B7.** It gives the first-order obstruction $K_1(\Phi[X])=0$ about any Killing-QS field. It is a usable
  linearized test for any proposed operation.

## Important

1. **A4 is wrong for translations** (Errors 1). This must be corrected before the graph merge. The table row "sum of
   equilibria sharing $u=fK$" is false for straight (translation-invariant) equilibria.
2. **The exception list is incomplete.** E4, E5 and V2 (vacuum) exist, so B5's "Vacuum has none" holds only for
   $z$-periodic fields. The graph should record "QS sums found are Euclidean images of symmetric fields", not "E1–E3 are
   the sharp list".
3. **The exceptions are not counterexamples to Question 4 as the user posed it.** They produce no new equilibrium. The
   natural strict reading of (B), with genuine screws and $B_0\ne0$, has no known exception.

## Next steps

- **Short lane, optional, about 2 h:** the axis-free conjecture in the Killing case. Classify $L_uP_1=-L_uP_2$ in the
  Beltrami class through the $\mathfrak e(3)$-representation on mode sums, Graf/Jacobi–Anger for every axis direction.
  It would prove "Killing-QS sums are exactly the affine-centre and shared-symmetry cases". It does not touch the
  non-Killing question.
- **The lane's Next 1** (edge nonvanishing for all single-mode pairs) is worth doing only if (B) is to become a theorem.
  It has low value for the main problem.
- **Not worth it:** a larger census. Sample amplitudes miss special loci, as E4 shows; exact gcd decisions are better.
- **Of real interest for the problem:** sums in the nonlinear class with pressure and different $u$ (the lane's §9 idea). The
  first-order condition $\mathbf J_1\times X+\operatorname{curl}X\times B_1\in d\Omega^0$ together with Lemma B7 gives a linear
  test near any Killing equilibrium.
