# M151 review: the literature for the nodes of (N)

Referee of M151 (Claude Opus 5.5), 2026-12-07. Read: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`, every
script in `checks/`, `statements/N_proof_nodes.md` (Secs. 1-5) and its dictionary, M23 `theorem.md` Secs. 0-2,
M147 `composition.tex` `prop:field` and `prop:end`, BKM 2020 (`refs/quasisymmetry_mathematics.tex` l.160-320), GB 1991
(`refs/garren-boozer.pdf`, Secs. III-IV A, my own text extraction), JSL20b (`scratch/M151/jsl_src/main.tex`,
Secs. 2-3.4), DZW26 and BDKM26 (my own text extraction of the lane's PDFs, plus the arXiv abstract pages), ADH
Lemma 4.4.2 with its proof.

All runs on cores 0-3: `SW_CORES=0-3 swarm/sw run M151 <script>`. My scripts and logs are in `review/` (not committed).

**Reruns (all reproduce the committed outputs; copies in `review/rerun/`, timings in `review/rerun/timing.txt`).**
`c3_vs_q2` 1 s, `boozer_level3` 16 s, `boozer_gauge` 4 s, `degrees` 1 s, `jsl_vs_c3` 44 s, `jsl_derive` 21 s (and
`--printed`, 20 s), `jsl_compare` 33 s, `jsl_converse` 42 s. Only timing lines differ.

**My independent checks.**
- `review/c3_q2_indep.py` (seconds; `.txt`): Result C with another engine and other inputs. C3 is read from the
  tracked `swarm/M150/attach/source_rows/C3.txt` and evaluated in plain exact Gaussian-rational arithmetic (no sympy; a
  float in the constructor raises). $Q_2$ is my own transcription of M23 `theorem.md` l.75-80. The frame dictionary
  is derived by hand (below) and used at two nonzero Bishop angles, not at $\alpha=0$. $h_F=-\nu^2$ is checked
  from level 2 along the Riccati equation. The constants $h_{FF},\omega_F,\omega_G$ and the factor $c$ in
  $\mathcal C_3=c\,\kappa^2Q_2$ are *solved for* at random points, not taken from the lane; then the identity is tested at
  12 fresh points. 4 trials: the solved values equal the lane's dictionary and $c=\tfrac32$; all 48 fresh points pass.
- `review/c3_vs_statement.py`: C3.txt $=Y+\bar Y+Z$ as displayed in the statement (L2) (exact, sympy).
- `review/boozer_indep.py` (1 min 22 s; `.txt`): Results A and B written again in another representation (Boozer
  $(\psi,\theta,\varphi)$, Laurent polynomials in $z=e^{i\chi}$ and powers of $r$, $\partial_\psi=r^{-1}\partial_r$),
  not the lane's Cartesian $(x,y)$ code. Checks: $(H-h)_1=2r(L^2B_1-h_FB_1)$ for general $B_1$; $W_0=-4\bar\eta^2\lambda$;
  constant $B_{20},B_{2c},B_{2s}$ with the dictionary solve all Fourier parts of level 3; a general cubic part (four
  complex functions) drops out; the $m=1,3$ relabelings, built as the time-$a$ Hamiltonian flow of the generator in
  the $(\psi,\alpha)$ plane (exactly area preserving; the $r^2$ coefficient is exactly linear in $a$), reproduce the
  lane's modes and solve the homogeneous level-3 system; the formal solution space of the homogeneous system has
  dimension 4 (Taylor series in $\varphi$ to orders 8, 12, 16, at the sample $G_0=7/5,\lambda=-3/4,\bar\eta=5/3$).
- `review/jsl_typos_indep.py` (49 s; `.txt`): both JSL typos from JSL's own setting (their eqs. (laplacephi),
  (eqpsi0phi1), (33)), my code, not `jsl_derive.py`. Plus the hand derivations below.
- `review/float_guard.py` (about 2.5 min for its four modes; `float_guard.txt`): the sympy float pitfall, below.

## Verdicts

**A. Levels 2-3 in vacuum Boozer form (Results A, B; `checks/boozer_level3.py`, `boozer_gauge.py`).**
*Statement.* Vacuum field in Boozer coordinates near a regular axis arc ($I=\beta=0$, $B_0=1$, $\psi=r^2/2$,
$\chi=\theta-N\varphi$, $\lambda=(\iota_0-N)/G_0$, $\lambda\bar\eta\neq0$). (i) Level 2 $\iff$ $L^2B_1=h_FB_1$; with
$h_F=-\mu^2<0$ the solutions are two rotating modes, and level 2 holds iff $|\mathbf B|$ is QS through order $r$ in
some flux label and helicity; then $h_F=-\lambda^2$, $w_0=-4\bar\eta^2\lambda$. (ii) Given QS1, level 3 is five linear
ODEs in $B_{20},B_{2c},B_{2s}$; the cubic part of $|\mathbf B|$ drops out; constant coefficients solve it exactly with
$\omega_F=3+(B_{20}+3B_{2c})/\bar\eta^2$, $\omega_G=-3B_{2s}/(\bar\eta^2\lambda)$,
$h_{FF}=-\lambda^2(\tfrac92+(3B_{2c}-B_{20})/\bar\eta^2)$; the homogeneous solutions form a 4-dimensional space, spanned
by $e^{\pm i(\iota_0-N)\varphi}$, $e^{\pm3i(\iota_0-N)\varphi}$, which are exactly the relabelings
$\psi\to\psi+a\,r^3\cos(m(\theta-\iota_0\varphi))$, $m=1,3$. Hence level 3 $\iff$ QS through $r^2$ (published QS2:
$B_{20},B_{2c},B_{2s}$ constant) in some flux label. On a closed axis the label is unique through $r^3$ iff
$\iota_0\notin\frac12\mathbb Z\cup\frac13\mathbb Z$.
*Grade:* **ACCEPTED (exact)**, with two remarks. The step "both level-2 modes present $\Rightarrow$ QS1 after a linear
symplectic relabeling" ($(\bar\eta\cosh s,\bar\eta\sinh s)$) is a hand argument: accepted in outline. The
dimension 4 rests on the lane's gcd of minors $32\lambda^4(\mu^2+1)(\mu^2+9)$ and the order count of its reduction
($B_{20}$ algebraic, $B_{2s}''$ and $B_{2c}''$ solved, total order 4), which I reproduced. My Taylor-series count
confirms it at one sample point.
*Scope.* Formal (Taylor coefficients at the axis), real fields, elliptic case only ($h_F<0$; the Boozer form needs flux
surfaces). It is a statement about the *definition* of the levels: it does not use the rows and says nothing about
existence. The levels are filtration conditions ($H-h\in I^n$, $W-w\in I^{n-1}$ for the ideal $I$ of the axis), so the
grading by Boozer $(x,y)$ and by Bishop $(\zeta,\bar\zeta)$ give the same conditions. I checked this point because the
lane does not state it. Results A and B are exact and do not depend on X28 or on our rows.

**C. $\mathcal C_3=\tfrac32\kappa^2Q_2$ (Result C; `checks/c3_vs_q2.py`).**
*Statement.* Under $K=\kappa e^{i\alpha}$, $Q=-\tfrac12(P+iT)e^{2i\alpha}$, $\alpha'=\tau$, $g=K'+2\bar KQ=\nu(\kappa\sigma-i/\kappa)
e^{i\alpha}$ and the constants above ($\lambda=\nu$, $\bar\eta=G_0=1$, $B_{20}=\frac12(b_{20}+b_{02})$,
$B_{2c}=\frac12(b_{20}-b_{02})$, $B_{2s}=\frac12b_{11}$), $\operatorname{Im}\mathcal C_3=0$ and $\mathcal C_3=\tfrac32\kappa^2Q_2$
identically in $(\kappa,w,P,P',P'',T,T',T'',\nu,b_{20},b_{11},b_{02})$, $\kappa\nu\neq0$.
*Dictionary, by hand.* M23 Lemma 1(i): the normal block of $\operatorname{Hess}\Phi$ in $(n,b)$ is
$G=\begin{pmatrix}-P&-T\\-T&P\end{pmatrix}$. As a complex map, $Gv=\Gamma\bar v$ with $\Gamma=-(P+iT)$ (frame angle 0).
The normal Hessian of $\chi_2=\operatorname{Re}(Q\bar\zeta^2)$ is $v\mapsto2Q\bar v$ (and $s$ contributes no normal-normal
block). So $Q=\Gamma/2$, rotated by $e^{2i\alpha}$. $g$ then follows from its definition with $K'=(\kappa'+i\kappa\tau)e^{i\alpha}$.
*Grade:* **ACCEPTED (exact)**: the lane's symbolic identity is reproduced, and an independent engine with independent
inputs (above) finds the same constants by solving for them.
*What it means.* It is an identity between two *internal* derivations in different formulations: M126's level-3 row
(strong QS, multipoles of the potential) and M23/X28's second-order condition (Garren-Boozer form, $|\mathbf B|$
prescribed). It upgrades the "correspondence" of M126 REVIEW l.403 to an identity.

**D. JSL20b's printed second order (Result D; `checks/jsl_*.py`).**
- **D1, typo in eq. (30)** (the $\cos\theta$ coefficient of the $\rho^3$ part of $\phi$ is $\pi B_0F_0\sigma-\kappa'/\kappa$,
  printed $\pi B_0F_0-\kappa'/\kappa$): **ACCEPTED (exact)**. My hand derivation: Laplace at order $\rho$ in JSL's metric
  gives $9\Phi_3+\partial_\omega^2\Phi_3-6\kappa\cos\theta\,\Phi_2-\kappa\partial_\omega(\cos\theta\,\partial_\omega\Phi_2)+
  B_0\partial_s(\kappa\cos\theta)=0$. With $\Phi_2=\operatorname{Re}(c_2e^{2i\theta})$, $c_2=\frac{B_0}2(A+iB_c)$, the $m=1$ part
  is $8\Phi_3^{(1)}=2\kappa\operatorname{Re}(c_2e^{i\theta})-B_0(\kappa'\cos\theta+\kappa\tau\sin\theta)$, so
  $\Phi_3^{(1)}=\frac{B_0\kappa}4[(\pi B_0F_0\sigma-\frac{\kappa'}\kappa)\cos\theta-(\pi B_0F_0\frac{\bar\eta^2}{\kappa^2}+\tau)\sin\theta]$,
  for every $\bar\eta$ ($B_0$ constant). `jsl_typos_indep.py` (a) confirms it by machine. The printed value makes Laplace
  fail at order $\rho$ by $\nu\kappa(1-\sigma)/2$ (reproduced). The lane finds that eq. (34) agrees with the corrected
  value, so the typo is only in the display (reproduced in `jsl_compare`).
- **D2, typo in eq. (36), $M_3[4,3]$** (should be $3\kappa^2\sigma'/(2\bar\eta^2)$, printed $3\kappa^2\sigma/(2\bar\eta^2)$):
  **ACCEPTED (exact)**. Three independent reasons.
  - *Dimension.* $\sigma$ is dimensionless and $\bar\eta\sim\kappa\sim1/L$, so the printed entry is dimensionless. Every
    other entry of $M_3$, and the equation $\Psi_3'=M_3\Psi_3+\dots$ with all four $\psi_{3m}$ of the same dimension,
    requires $1/L$.
  - *Hand derivation.* In the $\sin3\theta$ part of $\nabla\phi\cdot\nabla\psi$ at $\rho^3$, $\psi_{33}^c$ enters in two places:
    1. $\partial_s\psi_3$ at fixed $\omega$, which gives $\psi_{33}^{s\prime}+3\tau\psi_{33}^c$;
    2. $6\Phi_3\psi_2$, through $\phi_{33}^s\ni F_0\psi_{33}^c$ (eq. (33)) times the $m=0$ part
       $\frac12(\kappa^2(1+\sigma^2)+1/\kappa^2)$ of $\psi_2$.

    The products of $\Phi_2$ with $\psi_{33}$, and of $\psi_2$'s $m=2$ part with $\phi_{33}$, have harmonics 1 and 5 only.
    I re-derived $\phi_{33}^s\ni+F_0\psi_{33}^c$ from (31) at $m=2$:
    - the $\phi_{33}$ terms of $\mathbf B\cdot\nabla B$ are $3\kappa(\phi_{33}^c\cos2\theta+\phi_{33}^s\sin2\theta)$;
    - those of $\mathbf e_s\cdot(\nabla\psi\times\nabla B)$ are $3\kappa(\psi_{33}^c\sin2\theta-\psi_{33}^s\cos2\theta)$.

    Hence $\psi_{33}^{s\prime}=-3(\tau+\tfrac\nu2(\kappa^2(1+\sigma^2)+\kappa^{-2}))\psi_{33}^c+\dots=\tfrac32\kappa^2\sigma'\psi_{33}^c+\dots$
    by the Riccati equation. The machine check is `jsl_typos_indep.py` (b), which also gives $M_3[4,4]=0$ as printed.
  - The lane's own Mercier derivation reproduces every other printed entry and App. A, and finds the same single
    difference (reproduced).

  Scope of D1 and D2: arXiv:2003.06388**v1**, the only arXiv version (checked on the abstract page). The journal version
  (NF 60, 076021) was not seen by the lane or by me. Whether JSL's numerics used the typo is unknown.
- **D3, forward check** (local solutions of $Q_2=0$, i.e. $\mathcal C_3=0$, satisfy JSL's corrected system and the
  lane's own Mercier system): **CLAIM** (numerical on instances), reproduced exactly and float-free. What
  "numerical, on instances" covers:
  - two instances, through 9 Taylor orders (6 compatibility conditions beyond the 3 initial values) for `jsl_vs_c3`,
    and 8 orders (72 equations, 54 unknowns) for `jsl_derive`;
  - the controls ($\kappa'''$ shifted by $1/10$) are inconsistent.

  The instances are hand-picked small rationals, not random. $\tau$ is a polynomial of degree 2 or 3, so
  $\tau^{(4)}\equiv0$ on both, and $\tau'''\equiv0$ on instance 0. The test is therefore not generic in the $\tau$-jet. It
  is not a symbolic identity and says nothing at exceptional parameters.
- **D4, converse near the instances** (`jsl_converse.py`): **CLAIM, conditional.** Correct and reproduced:
  - at both instances the corrected compatibility condition $C$ has $\kappa^{(6)}$ as leading derivative with
    $\partial C/\partial\kappa^{(6)}\neq0$;
  - $(b_{20},b_{11},b_{02})\mapsto(\kappa''',\kappa'''',\kappa^{(5)})$ has an invertible Jacobian (exact determinants
    $107917496018431/162570240000$ and $-5351449573583/11333560500000$).

  Not shown: "the two families coincide near the instance". That needs the forward inclusion at *every* level-3
  solution near the instance, and D3 tests it only at the instance itself. The conclusion holds if the forward relation
  is an identity, and D3 is evidence for that, not a proof.

**The sympy float pitfall.** Gone from every exact result.
- **Results A-C:** no `lambdify`, `sstr`, `evalf` or numeric printing. All rationals are `sp.Rational`, or symbolic
  divisions. I grepped for Python `int/int` and found none outside comments. The `.txt` outputs contain no decimals.
  My independent versions agree: `c3_q2_indep.py` uses pure Fractions with a constructor that rejects floats, and
  `boozer_indep.py` uses sympy without numeric evaluation.
- **Result D:** `review/float_guard.py` wraps the series class `S` (constructor and coercion) and every function built
  by the exact printer `xl`, and raises on any Python float. With the guard, all four runs give the committed answers
  and report no float: `jsl_vs_c3` with both $M_3$ versions, `jsl_derive` with $\phi_{31}$ both ways, and
  `jsl_converse`. They built 101212, 42704, 43060 and 94390 series objects and made 392, 256, 256 and 346 `xl` calls.
- **Harmless:** the diagnostic `float(...)` prints and `jsl_converse`'s `sp.nsimplify`, which runs on exact input. Only
  `xl` and Fractions enter the ranks. `nsimplify` would hide a float if one ever came in, so I would remove it.

**Group 0, (N) in print: NONE. ACCEPTED as a search verdict.**
- **DZW26** (arXiv:2612.03976v1, 2 Dec 2026, one version). From the full text: Theorem 2's base is $\mathbf B=\mathbf
  e_\phi/R$, and its conclusion is "exact quasi-axisymmetry through degree three forces F = G = 0 at first order". It
  is a first-variation statement for families deforming a circle. Theorem 3 holds on a Zariski-open set of ten
  circular-axis parameters. Both are local and perturbative and quasi-axisymmetric only, so they do not imply (N).
- **BDKM26** (arXiv:2609.09517). Theorem 2, the conclusion's open question (3) on force balance, and the assumption
  $\nabla\psi\neq0$ ("extra care ... near the axis") are as the lane says. The arXiv listing orders the authors Klotz,
  Duignan, Burby, Meiss; the PDF orders them Burby, Duignan, Klotz, Meiss, as the lane writes. RELATED.
- **Plunk-Helander 2018:** the quote "Global QAS is thereby proved impossible for vacuum fields" checked.
- **My own searches** (four web searches, 2019-2026, in other phrasings) found nothing that implies (N). Items the lane
  does not list:
  - López arXiv:2610.29921 and Sengupta et al. arXiv:2610.28466: exact nonsymmetric vacuum fields with nested
    surfaces. Both are already in `refs/`, and the graph records that they are not QS ([796115d9], [2e5d241d]).
  - Sengupta et al. arXiv:2302.13924v4 (Apr 2026), KdV-soliton QS model near the outermost surface, approximate. Read
    as the abstract only. RELATED.
  - A GitHub page "iterativeprogress/garren-boozer", described in a search snippet as a "research checkpoint on exact
    volumetric quasisymmetry, with Lean proofs" (25 Nov 2026). It returned 404, so it is unverifiable and not in print.

**Group 5.**
- **(F1)(a) CITE: ACCEPTED.** BKM Thm alt(iii) (read): u is a quasi-symmetry iff $L_u\Omega=0$, $L_uB=0$, $L_uB^\flat=0$.
  Thm main: then $L_u|B|=0$. Each hypothesis holds for a pair, with $B\neq0$ near $\Gamma$: $\operatorname{div}\mathbf u=0$,
  $[\mathbf u,\mathbf B]=0$, and $L_{\mathbf u}B^\flat=\iota_{\mathbf u}dB^\flat+d(\mathbf u\cdot\mathbf B)=0$ by
  $\operatorname{curl}\mathbf B=0$ and $\mathbf u\cdot\mathbf B=1$. I checked the algebraic route (iii)$\Rightarrow$(ii)$\Rightarrow$
  $L_u|B|=0$ directly:
  - $\beta\wedge L_ub^\flat=(L_u|B|)\Omega$ and $L_ub^\flat=-(L_u|B|/|B|)b^\flat$;
  - hence $-(L_u|B|)\Omega=(L_u|B|)\Omega$.

  It needs only $C^1$, so the pair's $C^2$ is enough. The citation covers $\mathbf u(F)=0$; the rest of (F1)(a) stays
  one line each, as the lane says.
- **(F3)(a) CITE: ACCEPTED as classical, but with a wrong pointer.** GB's sentence "any curve with constant nonzero
  torsion and curvature forms a straight helix, and thus cannot form a closed curve" is in **Sec. IV A.3** (p. 2827),
  not IV A.1, which is "Nonzero curvature". It is a remark without proof. Cite the fundamental theorem of space curves
  (textbook) or M147's three lines.

**Groups 1-3. Accepted in outline, as literature verdicts.** Spot checks:
- NY99 Thm 4 and Gabrielov Thm 3: the quotes match.
- Gabrielov's bound at $n=10$, $p=14$, $q=7$ is $2.8\cdot10^{42}$ (the lane says "about $10^{43}$").
- **ADH Lemma 4.4.2:** statement and three-line proof read. $\partial\mathfrak m\subseteq\mathfrak m\Rightarrow\partial\mathcal O\subseteq\mathcal O$
  holds in any valued differential field, hence for $D$ on $\mathbb C(S)$ at a place $v$. The claim "$D$-regular = small
  derivation; the condition $D\mathcal O_v\subseteq\mathcal O_v$ is redundant" is **ACCEPTED (proved)**.
- The stopping rule ($I_\ell=I_{\ell+1}\Rightarrow I_\ell$ is a $D$-ideal) is elementary and correct.
- Chiba, Llibre-Valls, Llibre-Tian and Brunella were not re-read: the verdicts PART and RELATED stay CLAIM-level
  readings. None of them changes the proof.

## Errors and overstatements

1. `result.md` l.58, l.91, l.112, l.492 and `NOTES.md` (Group 5): "(F3)(a) ... Garren-Boozer 1991 Sec. IV A.1". It
   should read **Sec. IV A.3, p. 2827**. IV A.1 is the curvature statement, which is correctly cited for (F1)(b).
2. `result.md` l.31-32 and l.429-431: "The converse also holds near the instances ... So the two families coincide
   there." Correct statement: at the instances the corrected JSL condition is an order-6 ODE in $\kappa$ and level 3
   reaches an open set of its 6-jets. The families coincide near the instance *if* the forward inclusion holds at all
   nearby level-3 solutions, which is tested only at the instances.
3. `result.md` l.102 and l.442: "X28 (refereed in round 3, not in the graph)". This is stale; the phrase comes from
   M126 REVIEW l.399. X28 and M23 are in the graph as [5b666e97] (proved; Thm 2 accepted in outline).
4. `result.md` l.5, l.30, l.372, l.433 and l.625 say "random instances". The instances are hand-picked rationals with
   polynomial $\tau$ ($\tau^{(4)}\equiv0$, and $\tau'''\equiv0$ on instance 0); say so.
5. The evidence paths point to untracked files:
   - `checks/c3_vs_q2.py` l.31 reads `swarm/M150/lane/source_rows/C3.txt`, which is untracked; the tracked
     `swarm/M150/attach/source_rows/C3.txt` is byte-identical (sha256 `56ef5b15...`).
   - `checks/degrees.py` reads `swarm/M150/lane/rows`, also untracked. Its file bodies equal the tracked
     `swarm/M146/attach/rows` (only the header comments differ).

   Point both scripts at the tracked copies.
6. `result.md` l.45, l.107 and l.175: Gabrielov's bound is $\approx2.8\cdot10^{42}$, not $10^{43}$. This is trivial and changes
   nothing.

No result is wrong. No graph fact is contradicted.

## Relation to the graph

- **A (new; proposed fact, side result, tags near-axis/literature).** *"Levels 2 and 3 are first- and second-order
  quasisymmetry in vacuum Boozer coordinates (M151 Results A, B)."*
  - Statement: a vacuum field near a regular axis arc, in Boozer coordinates with $B_0=1$, $\lambda\bar\eta\neq0$
    (formal). Level 2 holds iff $|\mathbf B|$ is QS through order $r$ in some flux label (and helicity); then
    $h_F=-\lambda^2$, $w_0=-4\bar\eta^2\lambda$, $\lambda=(\iota_0-N)/G_0$.
  - Given that, level 3 holds iff $B_{20},B_{2c},B_{2s}$ are constant in some flux label (Garren-Boozer and
    Landreman-Sengupta 2019 second-order QS), with $\omega_F=3+(B_{20}+3B_{2c})/\bar\eta^2$,
    $\omega_G=-3B_{2s}/(\bar\eta^2\lambda)$, $h_{FF}=-\lambda^2(\frac92+(3B_{2c}-B_{20})/\bar\eta^2)$.
  - The freedom is exactly the relabelings $\psi\to\psi+a r^m\cos(m(\theta-\iota_0\varphi))$, $m=2$ at order $r^2$ and
    $m=1,3$ at order $r^3$. On a closed axis the label is unique through $r^3$ iff $\iota_0\notin\frac12\mathbb Z\cup
    \frac13\mathbb Z$.
  - Grade: exact, ACCEPTED (M151 REVIEW, verdict A). The level-2 relabeling step is accepted in outline.
  - Evidence: `swarm/M151/checks/boozer_level3.py`, `boozer_gauge.py`; referee re-derivation in another
    representation (`swarm/M151/review/boozer_indep.py`, not committed).
  - It concerns the definition of the levels, not the rows. Related to (L1) and (L2) of [64f35a61].
- **C (new evidence for [64f35a61] and [5b666e97]).** Note text: *"Under the Frenet-Bishop dictionary
  $Q=-\frac12(P+iT)e^{2i\alpha}$ and the constants of M151 Result A ($\lambda=\nu$, $\bar\eta=G_0=1$), M126's
  $\mathcal C_3$ equals $\frac32\kappa^2$ times M23's $Q_2$, identically (exact, ACCEPTED; M151 `checks/c3_vs_q2.py`;
  referee check by another engine, solving for the constants)."* It replaces the "corresponds to" of M126 REVIEW l.403.
- **D (new side fact, CLAIM).** *"JSL20b (arXiv:2003.06388v1) eqs. (30) and (36) have one typo each ($\sigma$ missing
  in the $\cos\theta$ coefficient of $\phi_{31}$; $M_3[4,3]$ has $\sigma$ for $\sigma'$); exact, ACCEPTED. With the
  correction, local solutions of $\mathcal C_3=0$ satisfy JSL's printed second-order system, and a first-principles
  Mercier derivation, at two instances (numerical: exact rationals, 8-9 Taylor orders); the converse near the
  instances is conditional (M151 REVIEW, verdict D)."*
- **Group 0.** No change. DZW26 is the first outside paper on local rigidity in the Garren-Boozer problem. It can be
  added as a note to (N) [2f15dd88]: it is related and does not imply (N).
- **Groups 1-3.** No fact changes. The ADH redundancy can simplify the definition of $D$-regular in
  `statements/N_proof_nodes.md` Sec. 5 and wherever [1acb4528] states it. That is cosmetic.
- **Group 5.** Citations only (M147, exposition). No graph change.

## Open questions

1. Is level 4 equivalent to QS through order $r^3$ in some flux label? In that equivalence $\iota_2$ and the
   $\psi$-gauge at $r^4$ enter. A yes would put the project's overdetermination at level 4-5 into Garren-Boozer's
   counting language exactly.
2. Does the corrected JSL compatibility condition lie in the differential ideal generated by $Q_2$ (exactly, with the
   constants eliminated)? The answer would make D3 and D4 exact.
3. Does the journal version of JSL20b (NF 60, 076021) still carry the two typos, and did JSL's numerical QS2 solutions
   use the corrected entry?

## What it answers

- **Group 4** (the brief's outside check). The answer is complete at the definition level (A) and the coefficient
  level (C). The link to the *printed* local equations (D) is numerical and needed two corrections of the source,
  which I re-derived independently. So the project's level 3 is the published second-order QS, up to the flux label.
  This is the first check of the levels against the published formulation. It does not change any node.
- **Group 0.** No ready statement of (N). The closest current work is perturbative near a circle and
  quasi-axisymmetric only.
- **Groups 1-3.** No criterion applies at every value of the constants. The lane names three missing ingredients:
  - an explicit exceptional set;
  - codimension above one;
  - nonresonant exponents.

  S2-5's valuation lemma has to supply this itself. The premise was right: this lane was the place to establish that.

## Tools and techniques

- **An exact replacement for `lambdify`.** The lane's `xl`: a printer for Rationals plus an assertion against Float
  atoms. With a runtime guard on the series type (as in `review/float_guard.py`) it should become a shared helper in
  `qslib`. The pitfall silently turned exact consistency into "inconsistent" here, and other lanes use `lambdify` on
  exact data.
- **The definition-level Boozer check.** It relates the levels to $|\mathbf B|$'s Fourier coefficients in Boozer
  coordinates and its gauge freedom to flux relabelings. It is short, independent of every engine, and extends to
  level 4 (Open question 1).
- **Pointwise reading of printed literature equations.** Dimension counting and single-harmonic bookkeeping catch
  typos in printed matrices before any long derivation, as for $M_3[4,3]$.

## Important

Nothing urgent. No accepted fact is shown wrong or incomplete.

## Next steps

1. A short lane (or brief test, 1 h): repeat Result A/B at level 4 in Boozer form (Open question 1). It costs sympy
   minutes, and the result would be the clean statement "levels $n$ = QS through $r^{n-1}$ in some label" for the
   paper.
2. Optional, 1-2 h: the symbolic version of D (Open question 2).
3. In the paper: say that level 3 is the published QS2 (dictionary of Result A); cite BKM for (F1)(a); for (F3)(a)
   cite a textbook, or GB Sec. IV A.3; mention DZW26; note the JSL corrections if JSL's eqs. (30)-(36) are cited.
4. Housekeeping in M151: fix the GB section pointer, the converse wording, the "not in the graph" remark and the
   untracked paths (Errors 1-5).
