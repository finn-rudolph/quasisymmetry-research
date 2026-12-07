# M151 result: what the literature has for the nodes of the proof of (N)

Lane M151, 2026-12-06 23:39 to 02:39, in the repository. A reading lane. The few computations are mine and are run
through `swarm/sw run M151`. Results A-C are exact (sympy, rational or Gaussian-rational coefficients, all constants
symbolic). Result D uses exact rational arithmetic on two hand-picked instances. All are only *internally checked*.
Evidence labels as in `rules/COMMON.md`. Papers downloaded to `scratch/M151/` (not in git).

**Findings, most important first.**
1. **Group 4 is settled, in both directions (exact, internally checked).** Level 3 (the sextupole relation together
   with $\mathcal C_3=0$) is the published second-order quasisymmetry of Garren-Boozer 1991 and Landreman-Sengupta 2019
   ($B_{20},B_{2c},B_{2s}$ independent of $\varphi$ in vacuum Boozer coordinates), up to the choice of the flux label
   (at orders $r^2,r^3$). On a closed axis that label is unique when $\iota_0\notin\frac12\mathbb Z\cup\frac13
   \mathbb Z$; Jorge-Sengupta-Landreman 2020 print the $\frac13$ condition. There are two independent checks, and a
   third against printed local equations (Result D, below).
   - *Definition level*: `checks/boozer_level3.py` and `checks/boozer_gauge.py`. They start from the Boozer form, not
     from our rows.
   - *Coefficient level*: under an explicit dictionary, $\mathcal C_3$ (`source_rows/C3.txt`) $=\tfrac32\kappa^2\,Q_2$
     of M23 Theorem 2, identically (`checks/c3_vs_q2.py`). The brief says this identity had never been checked.

   This is the first check of levels $\le3$ against the Garren-Boozer formulation. Each chain has one internal link:
   - Result C (Sec. 3.4) relies on X28's derivation of the GB recurrence.
   - Result A relies on our rows implementing the definition of the levels (M145, two derivations).

   GB and LS19 print the second order only in a nonlocal form ($B_{20}$ as the output of a periodic ODE).
   - *Against printed local equations (Result D, added 00:55).* Local solutions of $\mathcal C_3=0$ satisfy the
     second-order QS system that Jorge-Sengupta-Landreman print (NF 2020, eqs. (32)-(36) and App. A), after one
     typo there is corrected: $M_3[4,3]$ has $\sigma$ where $\sigma'$ belongs. They also satisfy my own
     first-principles derivation of that system in Mercier coordinates, which reproduces JSL's printed equations
     apart from two typos.
   - Exact rational arithmetic, two hand-picked instances, 8-9 Taylor orders. The controls ($Q_2\neq0$) fail. On
     both instances $\tau$ is a polynomial ($\tau''''\equiv0$; $\tau'''\equiv0$ on instance 0), so the test is not
     generic in the derivatives of $\tau$.
   - Converse, shown at the instances only: there JSL's corrected condition is an order-6 ODE in $\kappa$ (leading
     derivative $\kappa^{(6)}$), and $(b_{20},b_{11},b_{02})\mapsto(\kappa''',\kappa'''',\kappa^{(5)})$ has an
     invertible Jacobian, so level 3 reaches an open set of its 6-jets. That the families coincide near the
     instances is CLAIM, conditional: it needs the forward inclusion at all nearby level-3 solutions, which was
     tested only at the instances.
   - Scope: this is numerical, on instances, and not a proof. It tests X28's link from outside.

   The equivalence also covers level 2, which is first-order QS in some flux label. It closes the converse that M150
   left open. The constants dictionary is exact: $h_F=-\lambda^2$, $w_0=-4\bar\eta^2\lambda$, with
   $\lambda=(\iota_0-N)/G_0$.
2. **Group 0: NONE.** No published statement implies (N). The newest related work is Dai, Zhang and Wu,
   arXiv:2612.03976 (2 Dec 2026), on local rigidity of quasi-axisymmetry near a circular axis (vacuum included). It is
   perturbative and new outside work on the same question, so the orchestrator should know of it. Burby, Duignan,
   Klotz and Meiss, arXiv:2609.09517 (Sep 2026), show that every analytic $|\mathbf B|$ can be realized locally in
   Boozer coordinates. They assume no force balance and stay away from the axis, so this does not touch (N).
3. **Group 1: no criterion applies at every value of the constants.** Effective bounds exist: Gabrielov 1997 Thm 3,
   Novikov-Yakovenko 1999 Thm 4, Ovchinnikov-Pogudin-Vo. They make form (b) of (T\*) a finite computation in
   principle (REPLACE in principle), but the orders are astronomical (about $2.8\cdot10^{42}$, or doubly exponential in
   $n^2\ln n$ with $n=10$). X75's own finite truncation (5547 derivatives) already uses an argument of the same kind: a
   chain of derivative ideals, a stopping rule, and a length bound.
4. **Groups 2 and 3: PART or RELATED only.** No theorem closes a case of the curve or surface half for M146. Two
   points are useful:
   - Aschenbrenner-van den Dries-van der Hoeven's *small derivation* is exactly our "$D$-regular place". Their
     Lemma 4.4.2 makes one half of our definition redundant: $D\mathfrak m_v\subseteq\mathfrak m_v$ already implies
     $D\mathcal O_v\subseteq\mathcal O_v$.
   - The Darboux-polynomial and Kovalevskaya-exponent theorems all need nonresonant exponents. Ours are integers, so
     they say nothing.
5. **Group 5.**
   - (F1)(a) is CITE: Burby-Kallinikos-MacKay 2020, Thm alt(iii) with Thm main. M147's proof is the same Cartan
     calculus.
   - (F3)(a) is CITE: classical, and printed in Garren-Boozer 1991 Sec. IV A.3 (p. 2827).
   - (F1)(b), (F1)(c), (F2), (F3)(b) and (L6) are not in print as stated (RELATED at most).
   - As a cross-check, the Boozer dictionary $h_F=-\lambda^2<0$ agrees with (F2)'s criterion "elliptic iff
     $h_F<0$" and with $W|_\Gamma=w_0\neq0$ of (F1)(c), since $\lambda\neq0$.

No URGENT finding. No node looks false. Nothing found contradicts a node.

## 1. Table

| Node / group | Verdict | Best reference (how read) | Decisive hypothesis: status | Checked against |
|---|---|---|---|---|
| (N), group 0 | NONE | Dai-Zhang-Wu arXiv:2612.03976, Thm 2 (full text); Plunk-Helander JPP 2018, eq. (34) and the conclusion (full text) | Both are perturbations of a circular axis with base field $\mathbf e_\varphi/R$, and quasi-axisymmetric only. (N) allows any closed loop and any helicity: **fails** | `statements/N_proof_nodes.md` Sec. 1 |
| (T\*) form (b) with an explicit order | REPLACE in principle; useless in practice | Novikov-Yakovenko 1999, Thm 4 (full text); Gabrielov 1997, Thm 3 (full text) | Polynomial vector field on $\mathbb C^n$: **holds** on $\mathbb C^{10}$ (`checks/degrees.txt`: $D$ has degree $\le7$, rows $\le14$). NY has one seed polynomial; we have 8 rows. Gabrielov is pointwise and needs $\xi(0)\neq0$. Bound about $10^{43}$ | (T\*)(b); X75 `orbit_closure.md` l.153 |
| (T\*), stopping rule for the chain | elementary (no citation needed) | NY 1999 p.570 (context only) | $I_\ell=I_{\ell+1}$ for $I_\ell=(D^kR_j)_{k\le\ell}$ makes $I_\ell$ a $D$-ideal: **holds**, product rule | X75 `orbit_closure.md` l.153 uses exactly this |
| (T\*), elimination and Nullstellensatz bounds | RELATED | Ovchinnikov-Pogudin-Vo arXiv:1610.04022, Thms 1-3 (Sec. 2 read) | Elimination of unknowns, not invariant subvarieties inside $Z$; bound $d^{(\dots)^{2^{m+1}}}$ | (T\*)(b) |
| (T\*) in the (R4) form: orbits in fibres of $(\Xi_4,\Phi)$ | NONE | none found (M150 the same) | Constancy of $\Xi_4,\Phi$ along an orbit is $D\Xi_4=D\Phi=0$ on $S$: the same shape as $Z$ (a non-invariant subvariety). Jouanolou-type finiteness is codimension one | N_proof_nodes (R4) |
| (T\*), model-theory criteria | RELATED | as M150 (FJM, Hrushovski/Freitag-Moosa, Coutinho-Pereira; not re-read) | Codimension one or generic constants: **fails** | M150 result.md Table |
| (P4), exponent facts | PART | Chiba arXiv:1407.1511, Lemma 2.3, Thm 2.5 (full text); Lemma 3.6, Prop. 3.5 (via the introduction) | (A1) polynomial quasi-homogeneous field: **fails formally** (our field is rational with unit denominators at the balance). The proofs are local and go through | X75 `arclength.md` |
| (P4), Darboux / Yoshida-type | RELATED | Llibre-Valls RCD 2017, Thm 2; Llibre-Tian JMAA 2021, Thm 22 (full texts) | $\mathbb Z$- or $\mathbb N$-independent exponents: **fails** (exponents $-1,0,0,1,1,2,2,3,4$) | X75 `arclength.md` |
| (P4), face classification | RELATED (method) | Grigoriev-Singer TAMS 1991 (abstract only) | Single ODE; our system is not one | X73 `curvature_ends.md` |
| (P3.1) | PART (surfaces) | Brunella arXiv:math/0212082, Sec. 2, definition of $\operatorname{tang}$ (full text) | A non-invariant curve is transverse at its generic point: **holds**. "No ordinary Puiseux end at $t=0$" stays ours | X75 `orbit_closure.md` l.191-197 |
| (P3), global index count | RELATED | Brunella survey: $K_{\mathcal F}\cdot C$ formulas, Camacho-Sad (full text) | Needs the self-intersections and the singular points with their CS indices on every boundary curve. That is the local data (P3.2) produces: **not available** without it | proof_map Sec. 5; (P3.2) |
| (P3.2), setting | CITE (definitions) | ADH book, Lemma 4.4.2 and the definition after it, pp. 188-189 (full text) | "$D$-regular" = small derivation: **holds** | N_proof_nodes Sec. 4; X83 `wall.md` |
| (P3.2), no $D$-regular place | NONE | Briot-Bouquet / Poincaré-Dulac (method only) | Nothing found at $h_F\neq0$ that replaces X83/X78 | X83 `wall.md`, X78 `stationary_wall.md` |
| (L2) level 3 = published QS2 | equivalence, exact (definition level) | Garren-Boozer 1991; Landreman-Sengupta 2019 eq. (BoozerCoords), l.284-292, 488-520 (full texts) | Vacuum Boozer form with $I=\beta=0$: **holds** near an elliptic axis with $\lambda,\bar\eta\neq0$. Flux label unique iff $\iota_0\notin\frac12\mathbb Z\cup\frac13\mathbb Z$ (closed axis); on arcs, local | `checks/boozer_level3.py`, `boozer_gauge.py` |
| (L2), $\mathcal C_3$ coefficients | identity, exact | M23 Thm 2 (internal; GB form by X28 Thm A) | Dictionary below: **holds**, $\mathcal C_3=\frac32\kappa^2Q_2$ | `source_rows/C3.txt`; `checks/c3_vs_q2.py` |
| (L2), against printed local QS2 | PART (the target is printed; the link is ours, on instances) | Jorge-Sengupta-Landreman NF 2020, eqs. (30)-(36), App. A (PDF and arXiv LaTeX source, full) | $\bar\eta=B_0=1$, $\nu=2\pi B_0F_0$: **holds** at 2 hand-picked instances (forward; the converse near them is conditional), once $M_3[4,3]$ is corrected ($\sigma\to\sigma'$). As printed it **fails**, for the controls too | `checks/jsl_vs_c3.py`, `jsl_derive.py`, `jsl_compare.py`, `jsl_converse.py` |
| (L3)-(L5), third order and beyond | NONE beyond counts | GB 1991 p.2826; Jorge-Sengupta-Landreman NF 2020 Sec. 3.4 (full texts) | Only equation counts at order 3 and higher | — |
| (F1)(a) | CITE | Burby-Kallinikos-MacKay JMP 2020, Thm alt(iii) and Thm main (full text) | $L_{\mathbf u}\Omega=0$, $L_{\mathbf u}\mathbf B=0$, $L_{\mathbf u}B^\flat=d(\mathbf u\cdot\mathbf B)=0$: **holds** for a pair | M147 `prop:field`(a), l.166-190 |
| (F1)(a), $\mathbf u\parallel\mathbf B$ on the axis | RELATED (our hypothesis) | Burby et al. JPP 2025 (arXiv:2403.03352), l.480 ("well-known", no proof) | — (it is a hypothesis of our pair) | N_proof_nodes Sec. 1 |
| (F1)(b) | RELATED | Rodríguez-Helander-Bhattacharjee PoP 2020, $\mathbf u=\nabla\psi\times\nabla B/(\mathbf B\cdot\nabla B)$; GB 1991 Sec. IV A.1 ($\kappa\neq0$) | RHB's formula is singular on the axis ($\mathbf B\cdot\nabla B=0$ there); GB's $\kappa\neq0$ is a near-axis statement | M147 `prop:field`(b) |
| (F1)(c) | NONE | — | — | M147 `prop:field`(c) |
| (F2) | RELATED | Burby-Duignan-Meiss JMP 2021, Thm 2.3 (near-axis Boozer coordinates; full text) | MHS pair $(\nabla\times\mathbf B,p)$, not a symmetry $\mathbf u$: **fails as stated** | M147 `prop:box` |
| (F3)(a) | CITE | classical; Garren-Boozer 1991 Sec. IV A.3, p. 2827 (full text) | — | M147 `prop:end` |
| (F3)(b) | RELATED | BKM 2020, Thm killingqs (full text) | Needs $L_{\mathbf u}\mathbf u^\flat=0$, which is not our hypothesis | M147 (C7) |
| (L6) | NONE | — | — | M147 (C6) |

## 2. Recommendations, ranked

1. **Use the group-4 equivalence (cost: a referee's hour).** In the formal proof and in the paper, say that level 3 is
   the published second-order quasisymmetry. Cite GB 1991 and LS19, and give the dictionary of Sec. 3.4 with its
   gauge caveat: the flux label at orders $r^2,r^3$, unique on a closed axis iff $\iota_0\notin\frac12\mathbb Z\cup
   \frac13\mathbb Z$. A referee should rerun `checks/c3_vs_q2.py` and `checks/boozer_level3.py` (seconds each) and check the Bishop/Frenet
   dictionary by hand (half a page). Then (L2) has an outside check. The remaining link from M23's $Q_2$ to the
   printed GB equations goes through X28 (in the graph with M23 as [5b666e97]). The definition-level check does not
   need that link. Result D tests it against JSL's printed local system, on instances only (`checks/jsl_vs_c3.py`,
   about a minute). A paper that cites JSL's eqs. (34)-(36) should use the corrected entry
   $M_3[4,3]=3\kappa^2\sigma'/(2\bar\eta^2)$.
2. **Do not cite effective bounds for (T\*)(b).** Gabrielov, Novikov-Yakovenko and Ovchinnikov-Pogudin-Vo make form (b)
   finite in principle, but at about $2.8\cdot10^{42}$ derivatives or more. The finite order of X75 (5547) is already better
   and uses the same mechanism. Nothing to change. In the paper, one sentence: "the length of such chains is bounded
   [NY99, Gab97]".
3. **(F1)(a) and (F3)(a) become citations (cost: nil).** (F1)(a): BKM 2020, Thm alt(iii) gives "$\mathbf u$ is a
   quasisymmetry", and Thm main gives $L_{\mathbf u}|\mathbf B|=0$; $\mathbf u(G)=\mathbf u(H)=0$ stay one line each.
   (F3)(a): classical, also GB 1991 Sec. IV A.3 (p. 2827). Neither shortens the proof: M147 needs about ten lines for both. The
   rest of (F1)-(F3) and (L6) stay our own.
4. **Use standard names in (P3) (cost: a few lines).**
   - For (P3.2): ADH's "valued differential field with small derivation" and "differential residue field" (Lemma
     4.4.2). Drop the redundant condition $D\mathcal O_v\subseteq\mathcal O_v$ from the definition of $D$-regular.
   - For (P3.1): Brunella's tangency index, for the step "a non-invariant divisor is generically transverse".
   - For (P4)(ii): Chiba's Lemma 2.3 and Thm 2.5 for the exponent facts. Their polynomial hypothesis fails formally,
     but the proofs are local; say so in one line.
5. **Tell the orchestrator about Dai-Zhang-Wu, arXiv:2612.03976 (2 Dec 2026).** It is the closest current work:
   quasi-axisymmetry near a circular axis, local, finitely many derivatives. It does not overlap (N), but a paper on
   (N) must cite it. Their "regular Boozer disk chart" hypothesis is the analogue of our (F2) box.

## 3. The groups

### 3.0 Group 0: is (N) in print?

Verdict **NONE**. The search is in Sec. 4.
- **Plunk and Helander 2018** treat a vacuum field linearized about $\mathbf B=\mathbf e_\varphi/R$, quasi-axisymmetric
  only. Their conclusion (l.459 of the text): "Global QAS is thereby proved impossible for vacuum fields". This is a
  linear statement about one base field. RELATED.
- **Dai, Zhang and Wu, arXiv:2612.03976v1 (2 Dec 2026)**, Theorem 2 (toroidal vacuum, base $\mathbf B=\mathbf
  e_\varphi/R$): "In particular, exact quasi-axisymmetry through degree three forces $F=G=0$ at first order." Their
  Theorem 3: "there exists a single Zariski-open dense subset U" of ten circular-axis parameters such that "for every
  integer |m| ≥ 2, a first-order non-rigid kernel, if present, is obstructed at 2m at second order". This is local
  rigidity of quasi-axisymmetry near a circle, for first-order deformations (abstract: "we construct a single Zariski-open dense set on which every non-rigid resonant
  mode is obstructed at 2m"). It is not non-existence for a general closed loop. RELATED.
- **Burby, Duignan, Klotz and Meiss, arXiv:2609.09517 (8 Sep 2026)**, Theorem 2: "Every positive, analytic function
  B : A → R+ and set of given analytic coefficients F, G, K, L : (ψl, ψu) → R that satisfy ∆ > 0 is locally realizable
  in Boozer coordinates." There is no force balance, and they assume $\nabla\psi\neq0$ ("extra care needs to be taken
  near the axis"). It does not bear on (N), which concerns vacuum fields along an axis. RELATED.
- **Rodríguez, Sengupta and Bhattacharjee 2022** (arXiv:2110.13703, abstract and introduction): "We show that the
  equations satisfied by weakly quasisymmetric magnetic fields can be solved to arbitrarily high order in powers of the
  distance from the magnetic axis. This demonstration does not consider force balance. The existence of solutions
  requires an appropriate choice of parameters, most notably the toroidal current or rotational transform profiles."
  - Without force balance there is no obstruction to all orders. In vacuum the current profile is not free.
  - This is consistent with (N), whose decisive hypothesis is $\operatorname{curl}\mathbf B=0$. RELATED.
- **Sengupta, Paul, Weitzner and Bhattacharjee 2021** (arXiv:2011.08149, abstract via a fetch summary only): exact
  vacuum quasisymmetry near a flux surface (not an axis), near an axisymmetric surface. Local in the surface's normal
  direction, no axis. RELATED.

### 3.1 Group 1: (T\*) as a whole

Verdict: no criterion applies at every value of the constants with $\delta h_F\neq0$. Bounds exist, but the cost is
prohibitive. M150 covered the model-theory side: Freitag-Jaoui-Moosa, Hrushovski's theorem via Freitag-Moosa, and
Coutinho-Pereira. All of them are codimension one or generic constants (M150 result.md, Table rows 2-4). I did not
redo that.

**Effective bounds (full texts read).**
- **Novikov and Yakovenko 1999, Theorem 4** (p.570). The chain is defined by "(1.7) $p_{k+1}=Lp_k$" and
  $I_{k+1}=I_k+(p_{k+1})$. The theorem: "The length of any ascending chain of polynomials generated by iterated
  derivatives along a polynomial vector field as in (1.7)-(1.8), is bounded by a primitive recursive function
  $\ell=\ell(n,d)$ of n (the number of variables) and d (the degree of the derivation L and the seed polynomial
  $p_0$)." With (1.9), $\ell\lesssim d^{2^{O(n^2\ln n)}}$.
  - Hypotheses: a polynomial derivation of $\mathbb C[x_1..x_n]$. This holds on $\mathbb C^{10}$ with coordinates
    $(t,c,d,t^{-1},c^{-1},d^{-1},a,u,v,e)$. `checks/degrees.txt` gives the degrees: the components of $D$ have degree
    $\le7$, the rows $R_0..R_7$ degrees $8..14$.
  - NY take one seed; $J$ has eight. Passing to several seeds is routine (one chain per seed, then sums), but I did not
    check it.
  - With $n=10$ the bound is no computation.
- **Gabrielov 1997, Theorem 3**: "Let P be a polynomial of degree not exceeding $p\ge n-1$, and let ξ be a vector field
  with polynomial coefficients of degree not exceeding $q\ge1$. Then $\mu(P|\gamma)$ does not exceed
  $2^{2n-1}\sum_{k=1}^n[p+(k-1)(q-1)]^{2n}$." Here $\mu$ is the multiplicity of the zero of $P$ on the trajectory
  through a nonsingular point.
  - With $n=10$, $p=14$, $q=7$ this is about $2.8\cdot10^{42}$ (`checks/degrees.py`).
  - It bounds a pointwise order of contact. So the trajectory through a point $p$ with $D(p)\neq0$ lies in $Z$ iff
    $D^kR_j(p)=0$ for all $j$ and all $k$ up to that bound. That is an explicit order for form (b), pointwise, and only
    off the zeros of $D$.
- **Ovchinnikov, Pogudin and Vo**, Theorems 1-3. Theorem 3 (full elimination): $\sqrt{\langle F\rangle^{(\infty)}}\cap
  k[y^\beta]=\sqrt{\langle F\rangle^{(B)}}\cap k[y^\beta]$ with $B=d^{(|\alpha|+|\beta|-m+1)^{2^{m+1}}}$. This is about
  elimination for DAEs, not invariant subvarieties inside $Z$. RELATED, and just as costly.

**The stopping rule.** If $I_\ell=I_{\ell+1}$, where $I_\ell$ is generated by $D^kR_j$ for $k\le\ell$, then
$D(I_\ell)\subseteq I_{\ell+1}=I_\ell$ by the product rule, so $I_\ell=J$. This is elementary and mine.
- NY's remark on p.570 says something else. Seidenberg's and Moreno's bounds stop "until the first equality", while
  Theorem 4 bounds "complete stabilization". So the rule is not to be cited from NY.
- X75 `orbit_closure.md` l.153 uses this rule in a localized ring, together with a Bézout length bound (5544). This
  is a length argument of the same kind as the multiplicity bounds, made local and much sharper. I did not compare it
  with Gabrielov's proof.
- For $\sqrt J$, as in form (b), the plain stopping rule does not transfer: $\sqrt{I_\ell}=\sqrt{I_{\ell+1}}$ does not
  make $\sqrt{I_\ell}$ a $D$-ideal. X75 bounds dimensions through lengths of the ideals themselves, which avoids this.

**Fibres of rational functions, (R4).** Off $\{Da\,Db=0\}$ the orbits in $Z$ are the orbits along which $\Xi_4$ and
$\Phi$ are constant, that is, $D$-invariant $S$ with $D\Xi_4=D\Phi_i=0$ on $S$. A criterion for "no invariant
subvariety inside the fibres of given rational functions that are not first integrals" would be a criterion for
invariant subvarieties inside the non-invariant subvariety $\{D\Xi_4=D\Phi=0\}$: the same problem. The results that
exist are of Jouanolou's type: finitely many invariant hypersurfaces unless there is a rational first integral (M150's
Hrushovski/Freitag-Moosa row). They are codimension one. NONE.

**Algorithmic replacements, not pursued.** Thomas decomposition and Rosenfeld-Gröbner over the parameters would give
explicit exceptional sets. With rows of up to 9443 terms in 10 variables and symbolic constants they are infeasible
(heuristic).

### 3.2 Group 2: curves, (P4)

Verdicts: PART for the exponent facts; RELATED for everything Darboux or Yoshida. Checked against X75 `arclength.md`,
`alt1.md`, `alt2.md` (type (ii) balance, exponents $-1,0,0,1,1,2,2,3,4$, field rational with denominators that are units at the balance)
and X73 `curvature_ends.md` (face classification).
- **Chiba, arXiv:1407.1511** (full text). "Lemma 2.3. (i) λ = −1 is always a Kovalevskaya exponent with the eigenvector
  $(-p_1c_1,\dots,-p_mc_m)^T$. (ii) λ = 0 is a Kovalevskaya exponent associated with $\{c_i\}$ if and only if
  $\{c_i\}$ is not an isolated root of the equation $-p_ic_i=f_i(c_1,\dots,c_m)$." "Theorem 2.5. The K-exponents of
  the system (2.13) coincide with those of (2.1)" (invariance under weighted changes of coordinates).
  - Hypothesis (A1): a polynomial quasi-homogeneous field with positive weights. This fails formally: our field is
    rational, and by (R2) weight-homogeneous only when the constants carry weights.
  - The proofs are local computations at the balance, so they hold where the denominators are units. That is the case
    at X75's type (ii) balance. PART: it gives the "$-1$" and "$0$ iff non-isolated" facts used in (P4)(ii), not the
    analysis.
- **Chiba, Sec. 3**, seen through the introduction's summary (l.60-95 of the text): the system "has formal solutions of
  the form $x_i(z)=c_iT^{-p_i}(1+\tilde h_i(\alpha_2T^{\lambda_2},\dots,\alpha_mT^{\lambda_m},z_0T^r,\varepsilon_0T^s))$
  ... whose coefficients are polynomial in log T ... and $\lambda_2,\dots,\lambda_m$ are Kovalevskaya exponents"
  (Lemma 3.6). Prop. 3.5 gives "a necessary and sufficient condition for it to be the Laurent series without log T".
  - This is the published form of the first-exponent arguments in X75 `arclength.md` ("a noninteger exponent $r$
    would give $(rI-\partial_Uf)U_r=0$") and `alt1.md` l.20-45 and l.96-137 (indicial factors such as $Zr(r-2)(r-3)$).
  - Same hypotheses (A1)-(A2), so again PART: it fails formally for our rational field, and the local proofs go
    through. X75 `alt2.md` uses only these facts via `arclength.md`.
- **Llibre and Valls 2017, Theorem 2**: "(a) If the eigenvalues $(\rho_1,\dots,\rho_n)$ (the Kovalevskaya exponents) of
  M(α) are Z-independent and F(x) is a Darboux polynomial of system (1), then F(x) must have a cofactor K such that
  $K^{(0)}(\alpha)$ is not a rational number. (b) If the Kovalevskaya exponents ... are N-independent ... $K^{(0)}(\alpha)
  \notin\{0,1,2,3,\dots\}$." Llibre-Tian 2021, Theorem 22, repeats it.
  - Darboux polynomials are invariant hypersurfaces, while (P4) is about curves.
  - Our exponents are integers with repetitions, so neither independence holds. Silent. RELATED.
- **Llibre-Tian 2021, Theorem 23**: existence of analytic invariant curves for planar quasi-homogeneous fields. Planar
  only. RELATED.
- **Grigoriev and Singer 1991** (abstract only): a Newton-polygon algorithm for series solutions with real exponents of
  one ODE. X73's face analysis is of this type. RELATED (method), see Sec. 6.

### 3.3 Group 3: surfaces, (P3)

**(P3.1) against X75 `orbit_closure.md` l.191-197.** X75 argues as follows: saturate the foliation; then a prime
divisor over $t=0$ is invariant or generically transverse; a transverse one gives a flow-box disc, that is an
"ordinary Puiseux end", which the end analysis excludes.

Brunella's survey (arXiv:math/0212082, Sec. 2) gives the standard form of the middle step, for surfaces: "tang(F,C,p)
= dim_C O_p/<f, v(f)> ... This index is finite, because C is not F-invariant; it is a nonnegative integer; it is 0 iff
p ∉ Sing(F) and F is transverse to C at p."
- In higher dimension the step is just as elementary.
- The decisive step, that a transverse end contradicts the classification of ends at $t=0$, is ours.

Verdict PART: it cites the generic transversality. It does not shorten the proof.

**A global index count.** The candidates are, from Brunella's survey:
- "$K_{\mathcal F}\cdot C=-C\cdot C+\operatorname{tang}(\mathcal F,C)$" (non-invariant $C$);
- "$K_{\mathcal F}\cdot C=-\chi_{orb}(C)+Z(\mathcal F,C)$" (invariant $C$);
- Camacho-Sad: "$C\cdot C=CS(\mathcal F,C)=\sum_{p\in\mathrm{Sing}(\mathcal F)\cap C}CS(\mathcal F,C,p)$".

For a compactification $\bar S$ of a $D$-invariant surface, a count would need the following for every boundary curve:
- over $t=0$ and $t=\infty$: the components of $\operatorname{div}(t)$;
- over $c,d\in\{0,\infty\}$: the components of $\operatorname{div}(c)$ and $\operatorname{div}(d)$;
- for each such curve: whether it is invariant, its self-intersection, and the singular points of the foliation on it
  with their CS (or Z) indices.

What is available:
- Sign information exists only for fibre components of $t$, by Zariski's lemma: the intersection matrix of a fibre is
  negative semidefinite, with kernel the fibre.
- Over $c,d\in\{0,\infty\}$ nothing is known, and invariance there is not proved.
- For a component $E$ of $\operatorname{div}(t)$, Camacho-Sad is the residue theorem for $(Dt/t)|_E$ on $E$
  (heuristic, mine). It is satisfied automatically once the local data are known.

So a count needs exactly the local data at the places over $t=0$ that (P3.2) produces. Verdict RELATED: it does not
replace the place-by-place analysis. I did not read Baum-Bott or Gómez-Mont-Seade-Verjovsky beyond the survey's
mention; they are of the same kind.

**(P3.2) and the wall.** Our definition: a place is $D$-regular "if $D$ maps its valuation ring $\mathcal O_v$ into
itself and its maximal ideal $\mathfrak m_v$ into itself" (N_proof_nodes Sec. 4, l.176-177).
- ADH, Lemma 4.4.2 (p.188): "Suppose that $\partial\mathfrak o\subseteq\mathfrak o$. Then also $\partial\mathcal O
  \subseteq\mathcal O$." The next paragraph: "The derivation ∂ of K is said to be small if $\partial\mathfrak o\subseteq
  \mathfrak o$; in that case we refer to k with the induced derivation as the differential residue field of K." ADH
  write the maximal ideal as a small script o, here $\mathfrak o$. pdftotext loses the letter; I read it from the
  index entry "Small derivation: $f\prec1\Rightarrow f'\prec1$".
- So "$D$-regular" = "small derivation", and the first condition is redundant. The residue derivation $\partial X=
  1-X^2$ of X83 `wall.md` is ADH's differential residue field.

Verdict: CITE for the setting. For the content of (P3.2), no theorem was found that excludes a $D$-regular place at
$h_F\neq0$. X83's and X78's analysis is of Briot-Bouquet and Poincaré-Dulac type (Euler exponents, resonances, log
terms in $q=e^v$), and no published statement replaces it. Nothing here bears on $h_F=0$.

### 3.4 Group 4: level 3 against the published second order

**Setting** (LS19 eq. (BoozerCoords), full text): "$\mathbf B=\nabla\psi\times\nabla\theta+\iota\nabla\varphi\times
\nabla\psi=\beta\nabla\psi+I\nabla\theta+G\nabla\varphi$". In vacuum $I=0$, $G=G_0$, and $\beta$ can be removed by
$\varphi\to\varphi+g(\psi)$. Further:
- $B_0=1$, $\psi=r^2/2$, $\chi=\theta-N\varphi$, $x=r\cos\chi$, $y=r\sin\chi$, $\lambda=(\iota_0-N)/G_0$;
- $|\mathbf B|=1+\bar\eta r\cos\chi+r^2(B_{20}+B_{2c}\cos2\chi+B_{2s}\sin2\chi)+O(r^3)$, coefficients functions of
  $\varphi$;
- then $\mathbf B\cdot\nabla=(F/G_0)(\partial_\varphi+\iota\partial_\theta)$, the Jacobian is $G_0/B^2$, and
  $W=F(F_xG_y-F_yG_x)$.

LS19 l.284: "four new scalar parameters appear at $O((r/\mathcal R)^2)$ that are independent of φ. One is $p_2$ ...
Also appearing are the numbers $B_{20}$, $B_{2s}$, and $B_{2c}$, describing the variation of B with ϑ". Published QS2
is: these three are constants.

**Result A (exact, definition level; `checks/boozer_level3.py`, `.txt`).** Only the definitions of $F,G,H,W$ and of
the levels are used, not our rows.
- Level 2 with general $B_1=r(B_{1c}\cos\chi+B_{1s}\sin\chi)$ is $L^2B_1=h_FB_1$, where $L=\partial_\varphi/G_0+
  \lambda\partial_\chi$. $W_0$ is then automatically constant (hand computation from the printed equations). For
  $h_F=-\mu^2<0$ the solutions are two rotating modes $r\cos(\chi-G_0(\lambda\mp\mu)\varphi-c_\mp)$. Choose the
  helicity $N$ so that one of them is stationary. Then $\mu=\lambda$, and
  $B_1=\bar\eta r\cos\chi+b\,r\cos(\chi-2\beta)$ with $\beta=(\iota_0-N)\varphi+$const, $h_F=-\lambda^2$,
  $W_0=-4\lambda(\bar\eta^2-b^2)$.
  - The second mode is the change of flux label at order $r^2$ (Result B). A finite rotating area-preserving linear
    relabeling gives amplitudes $(\bar\eta\cosh s,\bar\eta\sinh s)$; this is a hand argument, mine.
  - So **level 2 holds iff $|\mathbf B|$ is QS through order $r$ in some flux label**. Then $h_F=-\lambda^2$ and
    $w_0=-4\bar\eta^2\lambda$ in that label.
  - On a closed axis the second mode is periodic only if $2\iota_0\in\mathbb Z$.
- Given that, level 3 is five linear equations in $B_{20},B_{2c},B_{2s}$ and their derivatives.
  - The two equations of $(W-w)_1$ are the sextupole relation. Modulo them, the $xy$ and $y^2$ parts of $(H-h)_2$
    vanish, and the $x^2$ part remains. This is the $\mathcal C_3$ analogue, with the rank-one form of `C3.txt`.
  - The cubic part of $|\mathbf B|$ drops out.
- Constant coefficients solve level 3 with

  $$h_F=-\lambda^2,\quad w_0=-4\bar\eta^2\lambda,\quad \omega_F=3+\frac{B_{20}+3B_{2c}}{\bar\eta^2},\quad
  \omega_G=-\frac{3B_{2s}}{\bar\eta^2\lambda},\quad h_{FF}=-\lambda^2\Big(\frac92+\frac{3B_{2c}-B_{20}}{\bar\eta^2}\Big).$$

  This confirms M150's hand dictionary exactly. It is invertible for $\lambda\bar\eta\neq0$.
- The homogeneous equations have a four-dimensional solution space. For deviations $\propto e^{s(\iota_0-N)\varphi}$
  the $3\times3$ minors have gcd $32\lambda^4(s^2+1)(s^2+9)$, so the modes are $e^{\pm i(\iota_0-N)\varphi}$ and
  $e^{\pm3i(\iota_0-N)\varphi}$.
- In LS19's gauge ($B_{2c},B_{2s}$ constant), $(W-w)_1[x]$ forces $B_{20}$ to be constant.

**Result B (exact to first order in $a$; `checks/boozer_gauge.py`, `.txt`).** The four level-3 modes are exactly the
changes of flux label $\psi\to\psi+a\,r^3\cos(m\chi-m\beta)$, $m=1,3$, with $\beta=(\iota_0-N)\varphi+$const and
the induced area-preserving change of the Boozer angle ($\varphi_B$, the potential over $G_0$, is fixed).
- Likewise $\psi\to\psi+a\,r^2\cos(2\chi-2\beta)$ changes $|\mathbf B|$ by $-a\bar\eta\,r\cos(\chi-2\beta)$, which
  solves level 2 with $h_F=-\lambda^2$.
- These relabelings are the homogeneous solutions of the leading magnetic differential equation $(\partial_\varphi+
  \iota_0\partial_\theta)\delta\psi=0$. So they express the non-uniqueness of a formal flux function. On an arc
  every vacuum field has many local first integrals. Around a closed axis the formal first integral is unique through
  order $r^3$ unless $m\iota_0\in\mathbb Z$ for some $1\le m\le3$. The case $m=0$ is excluded, because an
  area-preserving rescaling of $\psi$ would rescale $\theta$. The levels are conditions on $\mathbf B$ alone.

Hence: **level 3 holds iff, in some flux label, $|\mathbf B|$ is quasisymmetric through $r^2$** (published QS2), with
the constants above.
- On a closed axis the level-3 modes are periodic only if $\iota_0\in\mathbb Z$ (for $m=1$) or $3\iota_0\in\mathbb Z$
  (for $m=3$). So for $\iota_0\notin\frac12\mathbb Z\cup\frac13\mathbb Z$, levels 2 and 3 are QS1 and QS2 in the
  unique label (the toroidal flux).
- JSL 2020 (NF), end of Sec. 2, citing JSL20a: "in order for a solution for ψ to exist, at this order, the rotational
  transform on axis must not be an integer multiple of one third."
- On an arc, the label is local. This is the exact point where "level 3" and "QS2 in a prescribed label" can differ.
  For a pair it does not matter: the pair's $\psi$ is a function of $(F,G)$ by (F2).

**Result C (exact, coefficient level; `checks/c3_vs_q2.py`, `.txt`).** This is the route the brief proposes.
- M23 Theorem 2 (`swarm/M23/theorem.md` Sec. 2) is X28's GB-form second-order condition $Q_2$, with $|\mathbf B|=1+r
  \cos\theta+r^2(b_{20}u^2+b_{11}uv+b_{02}v^2)$ and $\eta=g=1$.
- The dictionary from M23's Frenet variables to the source rows' Bishop variables: take the Bishop angle $\alpha=0$ at
  the point, with $\alpha'=\tau$. $\mathcal C_3$ is invariant under constant frame rotations (M150 brief,
  `check_c3.py`). Then

  $$K=\kappa,\qquad Q=-\tfrac12(P+iT)e^{2i\alpha},\qquad g=K'+2\bar KQ=\nu\,(\kappa\sigma-i/\kappa)\,e^{i\alpha}.$$

  The second relation is M23 Lemma 1(iii)'s $\Gamma=2Q$ in the Bishop frame. The third is $g=-i\nu M$.
- Constants: as in Result A with $\lambda=\nu$, $\bar\eta=1$, $G_0=1$, and $B_{20}=\frac12(b_{20}+b_{02})$,
  $B_{2c}=\frac12(b_{20}-b_{02})$, $B_{2s}=\frac12b_{11}$.
- Then $\operatorname{Im}\mathcal C_3=0$ and

  $$\mathcal C_3=\tfrac32\,\kappa^2\,Q_2\qquad\text{identically}$$

  as rational functions of $(\kappa,w,P,P',P'',T,T',T'',\nu,b_{20},b_{11},b_{02})$. With $b_{11}\to-b_{11}$ the
  identity fails, so the orientation conventions are pinned down.
- The checks are consistent with each other: $h_F=-\nu^2$ reproduces the source rows' $g'=h_FK-2\bar gQ$, and
  $w_0=2i(K\bar g-\bar Kg)=-4\nu$.

**Result D (exact rational arithmetic on two hand-picked instances, so "numerical" in the labels; `checks/jsl_vs_c3.py`,
`jsl_derive.py`, `jsl_compare.py`, `jsl_converse.py` with `.txt`, parser `jsl_parse.py`).** This compares level 3 with printed *local*
equations.

*JSL's equations.* JSL20b, Sec. 3.3 "Second Order Quasisymmetry" (PDF, and the arXiv LaTeX source, from which
`jsl_parse.py` takes the equations) work in Mercier coordinates $(\rho,\theta,s)$.
- They impose eq. (31): "$(\mathbf B\cdot\nabla B)_2=F_0[(\nabla\psi\times\nabla B)\cdot\mathbf B]_2+F_1[(\nabla\psi
  \times\nabla B)\cdot\mathbf B]_1$". Then: "The cos θ and sin θ first Fourier modes in Eq. (31) are multiplied by
  $F_1$, which yields $F_1=0$".
- Eqs. (32) and (33) give $\phi_{33}^{c,s}$. Eq. (34) is "an additional constraint equation for $\psi_{31}$". Eq. (35)
  is "$\Psi_3'=M_3\Psi_3+M_4$", with $M_3$ in eq. (36) and the rows of $M_4$ in App. A.
- "Second order quasisymmetry can then be achieved by simultaneously solving the set of five equations in Eqs. (34)
  and (35) for the four unknowns". Eliminating $\Psi_3$ leaves one local condition on $(\kappa,\tau,\sigma)$.

*Dictionary.* $\bar\eta=B_0=1$ and $\nu=2\pi B_0F_0$; their eq. (29) is then M23's Riccati equation. $\kappa$, $\tau$
and $\sigma$ are the same. JSL's $\psi$ is $\pi$ times the $\psi$ of `jsl_derive.py`.

*Test.*
- Take a local solution of $Q_2=0$ (M23 Thm 2; this is $\mathcal C_3=0$ by Result C). It is an exact rational Taylor
  series at a point. The data and $(b_{20},b_{11},b_{02})$ are hand-picked rationals (`checks/jsl_derive_data.py`).
  On both instances $\tau$ is a polynomial ($\tau''''\equiv0$; $\tau'''\equiv0$ on instance 0), so the test is not
  generic in the derivatives of $\tau$.
- Write the linear system for $\Psi_3$ (and for $\phi_{33}$ in the derived version) on Taylor coefficients, and ask
  whether it is consistent.
- Control: the same with $\kappa'''$ shifted by $1/10$, so that $Q_2\neq0$.

*Printed system.*
- As printed, the system is inconsistent for the level-3 solutions and for the controls alike.
- Correct **one typo**: $M_3[4,3]=3\kappa^2\sigma'/(2\bar\eta^2)$ instead of the printed $3\kappa^2\sigma/(2\bar\eta^2)$.
  Then it is consistent for both level-3 instances (residuals exactly 0 through 9 Taylor orders). It is inconsistent
  for both controls, with $O(1)$ residuals from the fourth order on.

*Independent derivation (`jsl_derive.py`).*
- It uses $\nabla^2\phi=0$, $\nabla\phi\cdot\nabla\psi=0$ and eq. (31) in the metric $d\rho^2+\rho^2d\omega^2+h^2ds^2$.
  $\phi_{31}$ comes from Laplace's equation, and $\phi_{33}^{c,s}$ and all of $\psi_3$ are left free.
- The first-order checks hold identically, using the Riccati equation:
  - Laplace's equation through $\rho^1$;
  - $\nabla\phi\cdot\nabla\psi$ through $\rho^2$;
  - QS through $\rho^1$.
- The $m=4$ part of second-order QS vanishes identically.
- Result: consistent on both level-3 instances and inconsistent on both controls (8 Taylor orders).

*Comparison (`jsl_compare.py`).* The derived system reproduces JSL's eqs. (32)-(35) and App. A exactly, on the
constraint (34), apart from **two typos**:
- In eq. (30) (at $\bar\eta=B_0=1$), the $\cos\theta$ coefficient of $\phi_{31}$ is $\pi B_0F_0\sigma-\kappa'/\kappa$,
  not the printed $\pi B_0F_0-\kappa'/\kappa$. With the printed value, $\nabla^2\phi$ at order $\rho$ is
  $\nu\kappa(1-\sigma)\cos\theta$, not 0. Their
  eq. (34) agrees with the corrected value and not with the printed one, so the typo is only in the display.
- In eq. (36), $M_3[4,3]$, as above.

*Converse at the instances (`checks/jsl_converse.py`, `.txt`).* Two facts, at both instances:
- **(a) JSL's condition is solved by $\kappa^{(6)}$.** In the corrected compatibility condition, $\kappa^{(6)}$ is the
  leading derivative and has a nonzero coefficient.
  - Changing only the Taylor coefficient $\kappa_6$ of a level-3 solution first breaks consistency at order 3, and
    the order-3 residual is affine in $\kappa_6$ with nonzero slope.
  - Changing only $\kappa_7$ first breaks it at order 4.
- **(b) The constants reach an open set of 5-jets.** The Jacobian of $(\kappa''',\kappa'''',\kappa^{(5)})(0)$ with
  respect to $(b_{20},b_{11},b_{02})$ along $Q_2=0$ is invertible (exact determinants $\approx0.66$ and $-0.47$).

What this shows: at the instances, the corrected JSL condition is an order-6 ODE in $\kappa$, and level 3 reaches an
open set of its 6-jets. Near each instance's jet (fixed $\sigma_0$ and $\tau$), a formal solution of JSL's condition
is fixed by $\kappa,\dots,\kappa^{(5)}$, and by (b) some level-3 solution has the same 5-jet. That this level-3
solution satisfies JSL's condition is the forward inclusion, which was tested only at the two instances. So the
coincidence of the two families near the instances is **CLAIM, conditional** on the forward inclusion at nearby
level-3 solutions.

*Scope.* The forward check holds at two hand-picked instances with polynomial $\tau$, with exact arithmetic and
finitely many Taylor orders (numerical); the converse near them is conditional as just said. It is not a symbolic
identity. With Result C this tests X28's derivation from outside.

*A pitfall of my own, fixed.* The first runs said "inconsistent" for everything. The cause: `sp.lambdify` prints
`Rational(8,3)` as `8/3`, and `sp.sstr` prints a constant `Rational(1,7)` as `1/7`; both are Python floats. These
silently entered the Fraction series. `jsl_vs_c3.xl` now prints rationals as Fractions. Results A-C do not use
lambdify.

Before Result D, what remained between $Q_2$ and the printed equations was X28's derivation of GB's recurrence
(refereed in round 3, `swarm/ORCH/referee_round3.md` l.1155-1340; in the graph with M23 as [5b666e97]). Result A
does not depend on it.
- LS19 write the second order as a periodic linear ODE system for $X_{20},Y_{20}$ with $B_{20}$ as output: "We proceed
  by temporarily relaxing the requirement that $B_{20}$ must be independent of φ ... Then $B_{20}(\varphi)$ is an output
  of the calculation". So their QS2 is a nonlocal condition on the axis, while $\mathcal C_3$ and $Q_2$ are local. The
  two agree because the second-order shape is eliminated in X28. A term-by-term comparison with LS19's printed ODEs
  would need that elimination redone in their variables. I did not do it; it is not needed after Results A and C.

**Secondary: third and higher orders.** The literature only counts.
- GB 1991, p.2826: "a maximum of 14 free functions of φ are available to satisfy the 15 independent φ constraints that
  enter in specifying quasihelical symmetry through third order, which clearly cannot be done."
- JSL 2020 (NF), Sec. 3.4: "While the quasisymmetry constraint in Eq. (18) results in n + 1 equations at each order n,
  there is only freedom to specify two free functions at each successive order ... an overdetermined system is always
  found at n > 2."
- Neither writes the third-order conditions as explicit compatibility equations for a general axis. Dai-Zhang-Wu write
  explicit cubic-jet compatibility equations, but only near a circular axis.

### 3.5 Group 5: the field step and the endgame

Checked against M147 `composition.tex` `prop:field` (l.166-216), `prop:box` (l.218 ff.), `prop:end` (l.336-357),
(C6) and (C7) (l.155-163).
- **(F1)(a): CITE.** BKM 2020: "Theorem (thm:alt). A vector field u is a quasi-symmetry of a magnetic field B iff any
  of the following sets of conditions hold: ... (iii) $L_u\Omega=0$, $L_uB=0$, $L_uB^\flat=0$", and "Theorem
  (thm:main). A vector field u is a quasisymmetry of a magnetic field B iff $L_u|B|=0$, $L_u\beta=0$, $L_ub^\flat=0$."
  - For a pair: $\operatorname{div}\mathbf u=0$ gives $L_{\mathbf u}\Omega=0$, and $[\mathbf u,\mathbf B]=0$ gives
    $L_{\mathbf u}\mathbf B=0$. In vacuum, $L_{\mathbf u}B^\flat=d(\mathbf u\cdot\mathbf B)=0$. All three hold.
  - So $\mathbf u(F)=0$. The rest of (a) is one line each: $\mathbf u(G)=\mathbf B(\mathbf u(F))+[\mathbf u,\mathbf B]F$,
    and $\mathbf u=\mathbf B/F$ on $\Gamma$.
  - M147's proof is the same Cartan calculus.
  - "$\mathbf u\parallel\mathbf B$ on the axis" is part of our definition of a pair. Burby et al. 2025 (l.480) call it
    "well-known that u is parallel to B along a magnetic axis", without proof.
- **(F1)(b): RELATED.**
  - RHB 2020 (l.234): $\mathbf u=\nabla\psi\times\nabla B/(\mathbf B\cdot\nabla B)$, the analogue of
    $W\mathbf u=\nabla F\times\nabla G$. It is singular on the axis, where $\mathbf B\cdot\nabla B=0$. Ours is not, which
    is why $W$ is used.
  - $\nabla F=2F\,T'$ on $\Gamma$ is the classical vacuum identity $\nabla(B^2/2)=\mathbf B\cdot\nabla\mathbf B$.
  - $\kappa>0$: GB 1991 Sec. IV A.1, "The curvature of the magnetic axis must never vanish for plasma equilibria that
    are quasihelically symmetric". That is a statement inside the near-axis expansion. LS19 l.267 likewise: QS fields to
    first order "can be parameterized by the shape of the axis - which can be any curve for which κ never vanishes",
    citing Landreman-Sengupta 2018 (not read here). PART at most.
- **(F1)(c): NONE.** In Boozer form $W|_\Gamma=-4\bar\eta^2\lambda$ (Result A). So (F1)(c) says that a closed elliptic
  QS axis has $\bar\eta\neq0$ and $\iota_0\neq N$. I found neither statement in print as a theorem.
- **(F2): RELATED.** Burby-Duignan-Meiss 2021, Theorem 2.3: "Suppose B is an MHS integrable magnetic field with
  Hamiltonian pair (J = ∇ × B, p) and elliptic magnetic axis γ. Then there is an open set U containing γ and $C^\infty$
  coordinates (x, y, φ) ... such that p = p(ψ), B = $f'(\psi)\nabla y\times\nabla x-g'(\psi)\nabla\psi\times\nabla\varphi$
  ...".
  - Its hypothesis is a pair $(\nabla\times\mathbf B,p)$. In vacuum that is degenerate ($J=0$), and our symmetry
    $\mathbf u$ is not its input. It fails as stated, although the structure ($[\mathbf u,\mathbf B]=0$,
    $\mathbf B\times\mathbf u=\nabla\psi$) is analogous.
  - (F2)'s "elliptic iff $h_F<0$" matches the Boozer dictionary $h_F=-\lambda^2$ (internally checked consistency, not a
    citation).
- **(F3)(a): CITE.** GB 1991 Sec. IV A.3 (p. 2827): "any curve with constant nonzero torsion and curvature forms a straight
  helix, and thus cannot form a closed curve." Classically, the fundamental theorem of curves: constant $\kappa,\tau$
  means a helix (textbook, not re-read here). M147's proof ($V=\tau T+\kappa m$ constant) is three lines.
- **(F3)(b): RELATED.** BKM 2020: "Theorem (thm:killingqs). A quasi-symmetry u is a Killing field iff
  $L_uu^\flat=0$." Its hypothesis is not ours (constant $\kappa,\tau,\tilde Q$). BKM l.449 also say: "The conjecture of
  [GB] is equivalent to u being a Killing field for Euclidean metric g." Our (F3)(b) is M126 Lemma 6.1(ii), with no
  published counterpart found.
- **(L6): NONE.** The near-axis papers at hand (GB 1991, LS19, JSL 2020 ×2) have no statement about axes with
  vanishing potential quadrupole. Internally it corresponds to M23 Lemma 5 and M126 Theorem 6.

### 3.6 References (all used above)

- [ADH] M. Aschenbrenner, L. van den Dries, J. van der Hoeven, *Asymptotic Differential Algebra and Model Theory of
  Transseries*, Annals of Math. Studies 195, Princeton UP, 2017; arXiv:1509.02588. Lemma 4.4.2 and the definition of
  small derivation, pp. 188-189. Read: that section in full, from the arXiv version.
- [BDKM26] J. W. Burby, N. Duignan, T. J. Klotz, J. D. Meiss, "All field strengths are possible locally in Boozer
  coordinates", arXiv:2609.09517 (2026; "under consideration for publication in J. Plasma Phys."). Theorem 2. Read:
  introduction, Thm 2, conclusions.
- [BDM21] J. W. Burby, N. Duignan, J. D. Meiss, "Integrability, normal forms, and magnetic axis coordinates", J. Math.
  Phys. 62, 122901 (2021); arXiv:2103.02888. Theorem 2.3. Read: the statement and the next paragraph.
- [BKM20] J. W. Burby, N. Kallinikos, R. S. MacKay, "Some mathematics for quasi-symmetry", J. Math. Phys. 61, 093503
  (2020); arXiv:1912.06468. Theorems thm:main, thm:conseq, thm:alt, thm:killingqs (tex labels; the source is in
  `refs/`). Read: full text.
- [BKMPP25] J. W. Burby, N. Kallinikos, R. S. MacKay, D. Perrella, D. Pfefferlé, "Characterization of admissible
  quasisymmetries", J. Plasma Phys. (2025); arXiv:2403.03352. l.480 of the tex in `refs/`. Read: that passage.
- [Br] M. Brunella, "Foliations on complex projective surfaces", arXiv:math/0212082 (survey). Sec. 2: the tangency
  index, $K_{\mathcal F}\cdot C$ formulas, Camacho-Sad. Read: Sec. 2 in full.
- [Ch] H. Chiba, "Kovalevskaya exponents and the space of initial conditions of a quasi-homogeneous vector field",
  arXiv:1407.1511. Assumptions (A1)-(A2), Lemma 2.3, Theorem 2.5. Read: full text (the journal data are not verified
  here).
- [DZW26] X. Dai, H. Zhang, T. Wu, "Local nonlinear rigidity of quasi-axisymmetric magnetohydrostatic equilibria near
  a circular axis", arXiv:2612.03976v1 (2 Dec 2026). Theorems 2, 3. Read: full text, the proofs only in part.
- [Gab] A. Gabrielov, "Multiplicity of a zero of an analytic function on a trajectory of a vector field",
  arXiv:math/9702229 (1997). Theorem 3. Read: full text (the published version is not verified here).
- [GB91] D. A. Garren, A. H. Boozer, "Existence of quasihelically symmetric stellarators", Phys. Fluids B 3, 2822-2834
  (1991); DOI 10.1063/1.859916. Sec. IV A.1 and IV A.3 (p. 2827), the third-order count (p.2826), the circular-axis
  count (p.2825). Read: full text (`refs/garren-boozer.pdf`).
- [GS91] D. Yu. Grigoriev, M. F. Singer, "Solving ordinary differential equations in terms of series with real
  exponents", Trans. AMS 327 (1991) 329-351. Read: abstract only.
- [JSL20a] R. Jorge, W. Sengupta, M. Landreman, "Near-axis expansion of stellarator equilibrium at arbitrary order in
  the distance to the axis", J. Plasma Phys. 86, 905860106 (2020); arXiv:1911.02659. Read: in part.
- [JSL20b] R. Jorge, W. Sengupta, M. Landreman, "Construction of quasisymmetric stellarators using a direct coordinate
  approach", Nucl. Fusion 60, 076021 (2020); arXiv:2003.06388. Eqs. (8)-(10), (29)-(36), App. A, Sec. 3.3-3.4. Read:
  full text (arXiv PDF). Eqs. (30)-(36) and App. A were also taken from the arXiv LaTeX source and parsed by machine.
  The journal version was not seen, so whether it has the typos of Result D is unknown.
- [LS19] M. Landreman, W. Sengupta, "Constructing stellarators with quasisymmetry to high order", J. Plasma Phys. 85,
  815850601 (2019); arXiv:1908.10253. Eq. (BoozerCoords), l.284-292, 488-520 of the tex in `refs/`. Read: full text.
- [LT21] J. Llibre, Y. Tian, "A survey on the Kovalevskaya exponents and their applications", J. Math. Anal. Appl.
  504(2), 125576 (2021); DOI 10.1016/j.jmaa.2021.125576. Theorems 22, 23. Read: Sec. 6 and the theorem list (author
  preprint).
- [LV17] J. Llibre, C. Valls, "Darboux polynomials, balances and Painlevé property", Regul. Chaotic Dyn. 22(5),
  543-550 (2017); DOI 10.1134/S1560354717050057. Theorems 1-4. Read: full text (author preprint).
- [NY99] D. Novikov, S. Yakovenko, "Trajectories of polynomial vector fields and ascending chains of polynomial
  ideals", Ann. Inst. Fourier 49 (1999) 563-609; DOI 10.5802/aif.1683. Theorem 4, (1.7)-(1.9), remark p.570. Read:
  full text.
- [OPV] A. Ovchinnikov, G. Pogudin, N. T. Vo, "Bounds for elimination of unknowns in systems of differential-algebraic
  equations", arXiv:1610.04022v7 (2020; the journal version is not verified here). Theorems 1-3. Read: Sec. 2 in full.
- [PH18] G. G. Plunk, P. Helander, "Quasi-axisymmetric magnetic fields: weakly non-axisymmetric case in a vacuum", J.
  Plasma Phys. 84, 905840205 (2018); arXiv:1801.02990. Eq. (34) and the conclusion. Read: full text.
- [RJB24] M. Ruth, R. Jorge, D. Bindel, "The high-order magnetic near-axis expansion: ill-posedness and
  regularization", arXiv:2411.04352 (2024). Read: abstract only.
- [RSB22] E. Rodríguez, W. Sengupta, A. Bhattacharjee, "Weakly quasisymmetric near-axis solutions to all orders",
  Phys. Plasmas (2022), DOI 10.1063/5.0076583 (volume not verified); arXiv:2110.13703. Read: abstract and introduction.
- [SPWB21] W. Sengupta, E. J. Paul, H. Weitzner, A. Bhattacharjee, "Vacuum magnetic fields with exact quasisymmetry
  near a flux surface. Part 1: Solutions near an axisymmetric surface", J. Plasma Phys. (2021), DOI
  10.1017/S0022377821000039; arXiv:2011.08149. Read: abstract, through a fetch summary only (not verbatim).
- [RHB20] E. Rodríguez, P. Helander, A. Bhattacharjee, "Necessary and sufficient conditions for quasisymmetry", Phys.
  Plasmas 27, 062501 (2020); arXiv:2004.11431. l.218-239 of the tex in `refs/`. Read: that section.

## 4. Searches that found nothing (or nothing applicable)

Web searches (2019-2026 emphasized):
- "non-existence exact quasisymmetry vacuum magnetic field near magnetic axis proof Garren Boozer conjecture": found
  DZW26 only.
- "quasisymmetric vacuum field closed magnetic axis no exact solution theorem axis must be circle helix Killing
  symmetry proof 2025 2026 arXiv": nothing new.
- "Garren-Boozer conjecture proof exact quasisymmetry impossible near axis third order vacuum rigorous 2024 OR 2025 OR
  2026": nothing new.
- "Burby quasisymmetry vacuum magnetic field rigidity theorem magnetic axis Killing field nonexistence": BKM-type papers
  only.
- An arXiv API query for Burby, Duignan and Meiss: BDM21 and BDKM26 (Sec. 3.0, 3.5).
- arXiv API, `cat:physics.plasm-ph AND abs:(quasisymmetry OR quasisymmetric OR quasi-symmetric)`, the 50 newest (back to
  Jan 2024), titles read. The only rigidity or non-existence paper is DZW26.
  - Also seen: Ruth-Jorge-Bindel arXiv:2411.04352, abstract: the vacuum near-axis expansion "diverges in vacuum due to
    ill-posedness".
  - Also seen: Sengupta et al. arXiv:2606.04122 (perturbative quasi-axisymmetry), Fu-Bhattacharjee arXiv:2607.06903
    (variational framework).
  - All RELATED at most.
- "near-axis expansion vacuum quasisymmetry third order explicit equations closed magnetic axis 2025 2026": found RSB22
  (weak QS, all orders, no force balance), SPWB21 (vacuum, near a surface), arXiv:2505.20475 (anisotropic pressure),
  arXiv:2008.04715 (Rodríguez et al., overdetermination with pressure; not read). No explicit vacuum third-order
  equations for a general closed axis.
- "algebraic solutions polynomial vector field Kovalevskaya exponents balances algebraic solution Puiseux pole
  weight-homogeneous nonexistence theorem invariant algebraic curve dimension n": only planar results (Demina's
  Puiseux-series method, arXiv:1810.01241, not read) and LT21. Nothing for invariant curves in dimension $n$ with
  integer exponents.
- "Brunella Birational geometry of foliations pdf IMPA tangency index Camacho-Sad": the survey only. The book is not
  free (Sec. 6).
- "Grigoriev Singer ... Newton polygon": abstract only.

In the files at hand (GB 1991, LS19, JSL 2020 both, BKM 2020, RHB 2020, BKMPP25), I grepped three terms. None of the
hits bears on (L6), (F1)(c) or the ellipticity criterion of (F2).
- "quadrupole": no hits.
- "elliptic": only elliptical cross-sections and elliptic PDEs.
- "never vanish": GB Sec. IV A.1, and LS19 l.267 (the $\kappa\neq0$ remark under (F1)(b)).

A wasted download: the MSRI volume 39 file I fetched for differential fields was Marker's "Introduction to model
theory", not useful.

## 5. The remaining items of `rules/LANE.md`

**Results, with evidence and files** (all in `swarm/M151/checks/`, exact, internally checked):
- `boozer_level3.py` / `.txt`: Result A of Sec. 3.4. Levels 2 and 3 in vacuum Boozer form; the constants dictionary;
  the homogeneous modes.
- `boozer_gauge.py` / `.txt`: Result B. The modes are flux-label changes.
- `c3_vs_q2.py` / `.txt`: Result C. $\mathcal C_3=\frac32\kappa^2Q_2$ identically.
- `jsl_vs_c3.py` / `.txt`, `jsl_derive.py` / `.txt`, `jsl_compare.py` / `.txt`, `jsl_converse.py` / `.txt` (with
  `jsl_parse.py` and `jsl_derive_data.py`): Result D. Exact rational arithmetic on two hand-picked instances with
  polynomial $\tau$ (numerical). They
  need the LaTeX source in `scratch/M151/jsl_src/main.tex`, which is not in git: `jsl_vs_c3.py`, `jsl_compare.py`
  and `jsl_converse.py` need it, `jsl_derive.py` does not.
- `degrees.py` / `.txt`: degrees of $D$ and of the rows on $\mathbb C^{10}$, used for the bounds of Sec. 3.1.

**Structure.** In the order of the brief:
- Group 4 is an equivalence at two levels, the definition and the coefficients. There is also a one-direction check
  against JSL's printed local equations, on instances (Result D).
- Groups 1-3 have no ready-made theorem. The core's shape (invariant subvarieties inside a non-invariant $Z$, at every
  value of the constants) is not covered by any criterion found. What is missing is always one of three things: an
  explicit exceptional set, codimension above one, or nonresonant exponents.
- Group 5: one citation each for (F1)(a) and (F3)(a).

**Failures, with exact scope.**
- No term-by-term comparison with LS19's printed second-order ODEs. Result C goes through M23/X28 instead. Result A is
  definition-level and independent of both.
- Result D (JSL) is checked only at two hand-picked instances with polynomial $\tau$, through finitely many Taylor
  orders. The converse jet argument of `jsl_converse.py` is conditional on the forward inclusion at nearby level-3
  solutions. It is not a symbolic identity between JSL's compatibility condition and
  $\mathcal C_3,\mathcal C_3',\mathcal C_3'',\mathcal C_3'''$.
- Gabrielov's bound is not turned into a proof of form (a). The multi-seed version of NY Thm 4 is not checked.
- Baum-Bott and GSV were not read beyond the survey.

**Unfinished runs:** none. **Pending cluster requests:** none.

**Ideas not pursued.**
- A Thomas decomposition of (T\*) over the parameters. It gives explicit exceptional sets, but it is infeasible at
  this size (heuristic).
- The symbolic version of Result D: eliminate $\Psi_3$ from JSL's corrected system ($L_0,\dots,L_3$) and show that
  the result lies in the differential ideal of $\mathcal C_3$ with the constants eliminated. That would make D exact
  everywhere, not only near instances. Probably an hour or more of sympy; not done. A term-by-term LS19 comparison is harder (nonlocal
  $B_{20}$).
- Ghorbal-Platzer-style differential radical invariants (search only planned).
- Goriely's book, Thm 5.7 (Sec. 6).

## 6. Open points (the user)

- **Brunella, *Birational Geometry of Foliations*** (IMPA 2000; Springer IMPA Monographs 1, 2015): paywalled, not
  found free. It would give the singular-surface versions of the tangency and Camacho-Sad formulas for a count over a
  compactification of $S$ (Sec. 3.3). It would not change the verdict RELATED, because the needed boundary data are
  missing.
- **Grigoriev-Singer, Trans. AMS 327 (1991) 329-351**: only the abstract was available (JSTOR/AMS). It would decide
  whether X73 `curvature_ends.md` can cite their Newton-polygon theorem (PART), in particular whether it covers
  systems or one equation only.
- **Goriely, *Integrability and Nonintegrability of Dynamical Systems*, World Scientific 2001, Thm 5.7** (book, not
  online; the source of LV17's Thm 7). Not expected to change anything, because our exponents are integers.
- **Coutinho-Pereira, J. reine angew. Math. 594 (2006) 117-135** (paywalled; M150 had the citation only). Generic
  constants only, so it cannot help unless its exceptional set is explicit. That is what the full text would decide.
- **Journal versions** of Chiba (arXiv:1407.1511), Gabrielov (arXiv:math/9702229) and OPV (arXiv:1610.04022):
  bibliographic data not verified. Needed only for the reference list of a paper.
