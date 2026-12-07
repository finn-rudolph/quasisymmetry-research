# M145 REVIEW: the near-axis hierarchy, levels 2–5, from the PDE

Referee: Claude Opus 5.5, 2026-12-06. Read: `BRIEF.md`, `BRIEF_NOTES.md`, `NOTES.md`, `result.md`, `hierarchy.md`
(all 247 lines), `hierarchy_check.py` (all), both transcripts. Sources checked: `statements/N_closed_axis.md`,
`swarm/X64/lane/polys/README.md`, X60 `lane/result.md` §1, M126 `lane/result.md` §1, §4.1, §5, Prop. 7.1, X73
`fibers.md` (compatibility lemma), X88 `proof.md` §1 and REVIEW verdict 7. Every file cited as evidence is in git.

**Headline.** No mismatch. A second engine, written by the referee in another formulation (real Bishop coordinates,
real jets, operators from the metric), reproduces C3 and all twelve rows of `res_L45.json` **exactly**, as
polynomials. So the rows now have two symbolic derivations from the equations, and [c0286807] can be graded
ACCEPTED (exact). The text `hierarchy.md` is a correct and complete proof of the hierarchy at levels 2–5 in tube
form. Its genuine-row theorem (H′), the identities (16), the quintupole-free genuine rows (17) and the four-row
corollary for (T) are correct.

## Reruns

| What | Command | Time, memory | Result |
|---|---|---|---|
| Lane checker, copy with `ROOT` fixed | `SW_MEM_GB=1 swarm/sw run M145 swarm/M145/review/hc_copy.py` | 23 s, 103 MB | ALL CHECKS PASS; identical to `hierarchy_check.txt` up to times (`review/hc_copy.txt`) |
| Its four controls | the same with `--neg hFFGG\|laplace\|area\|row` | about 45 s each | identical to `hierarchy_check_neg.txt` up to times (`review/hc_copy_neg.txt`) |
| Brief's first test, copy | `swarm/sw run M145 swarm/M145/review/tube5f_copy.py` | 5.6 s | ALL AGREE (`review/tube5f_copy.txt`) |
| **Referee's engine** | `SW_MEM_GB=1 swarm/sw run M145 swarm/M145/review/indep_real.py` | 17–40 s, 344 MB | ALL CHECKS PASS, 50 checks (`review/indep_real.txt`) |
| Its controls | `--neg hFFGG`, `--neg Qconj` | 35 s, 18 s | fail as expected (`review/indep_real_neg.txt`) |

**The referee's engine** (`review/indep_real.py`, sha256 133644db…, 600 lines) shares no code with the lane, M126, X64
or X73. It is independent of the lane from the equations on: only the definitions are shared.
- **Coordinates and jets.** Real fibre coordinates $(x,y)$. Real jets $k=(k_1,k_2)$, $\gamma=Dk=k'+Mk$ and
  $M=\begin{pmatrix}m_r&m_i\\m_i&-m_r\end{pmatrix}$ with $q_2=\langle M\xi,\xi\rangle/2$, plus $\rho=1/(k_1^2+k_2^2)$.
  Results are kept in the canonical normal form modulo $\rho(k_1^2+k_2^2)=1$.
- **Operators.** The metric $a^2ds^2+dx^2+dy^2$ is derived from $e_j'=-k_jT$. The Laplacian is
  $(1/\sqrt g)\partial_i(\sqrt g g^{ij}\partial_j)$. $W$ is $1/a$ times the $3\times3$ Jacobian determinant. There are
  no complex brackets.
- **Level 2 is derived, not assumed.** With $\gamma'$ free, $R_1=2\langle\gamma'+M\gamma-h_Fk,\xi\rangle$. Its
  vanishing is then used as the derivation.
- **Solves.** Laplace by an ansatz $(x^2+y^2)p$ and a rational linear solve. $c_n=a+ib$ from the real $2\times2$
  system of the $\bar Z^{n-2}$ coefficient of $S_{n-2}$; the determinant is $(2n(n-1))^2|K|^4$ and the pivot
  $-2n(n-1)i\bar K^2$, for $n=3,4,5$.
- **(D).** $h$'s $G$-derivatives through order 4 from a sympy series ansatz, not from the recursion (3). They equal
  the text's list (3).
- **Comparison.** Only at the end does it convert by $K=k_1+ik_2$, $g=\gamma_1+i\gamma_2$,
  $Q_j=(m_{r,j}+im_{i,j})/2$, $u\bar u=\rho$, $Z=x+iy$, with rows as monomial coefficients. Result: C3 and the twelve
  rows equal the files, difference exactly 0.
- **Also checked.** The transport identity (4) holds on its own series at degrees 0–3. $W_{12},W_{21},H_{22}$ built
  with $c_5$ free contain neither $c_5$ nor $c_5'$ and equal the files. $c_5$ enters $H_{13},H_{31}$, and with $c_5'$
  $H_{04},H_{40}$. $KH_{12}-3\bar KH_{03}+iQW_{11}$ is divisible by C3 in the files; without the $iQW_{11}$ term it is
  not.
- **Controls.** `hFFGG` breaks exactly the five L5_H rows, by 1, 2, 3, 2, 1 terms, as the lane's and X73's
  controls do; it also breaks (4) at degree 3. `Qconj` (the conjugate dictionary $Q=(m_r-im_i)/2$) breaks all
  thirteen rows. So the comparison also tests the dictionary of the README.

## Verdicts

1. **Theorem (H)** (`hierarchy.md` l. 8–16, proof §1–4).
   - **Statement.** Let $\chi$ be harmonic near an arc with $\nabla\chi=T$ on the arc, $h,w$ formal series at
     $(1,0)$ satisfying (D) with $w(1,0)\ne0$, and $K\bar K\ne0$ on the arc (complexified: $K,\bar K$ units).
     Then for $n=2,\dots,5$, level $n$ holds iff
     - $h(1,0)=0$ and (L2) holds with $w(1,0)=2i(K\bar g-\bar Kg)$,
     - $c_j=c_j^*$ for $3\le j\le n$,
     - and the file rows of levels $3,\dots,n$ vanish.
   - **Grade: ACCEPTED (exact).**
   - **Evidence, by hand.** I read every step:
     - (D) from $\operatorname{div}B=0$ in $(\chi,F,G)$, with orientation $dF\wedge dG\wedge d\chi=W\,d\mathrm{vol}$;
     - (3) by differentiating (D), and its order-3 list term by term;
     - the metric (5), the operators (6)–(7) (the bracket's sign checked on $[\xi_1,\xi_2]=1$; the determinant
       expanded along the $s$-column), Laplace (8), equal to X60 (3) at $m=1,2$;
     - the decomposition (9) with $\alpha_0,\alpha_1,\alpha_2$; Lemma B, every index range;
     - (11) and $(K\bar g-\bar Kg)'=0$; Lemma M (12);
     - the induction of §4, including $c_n'=Dc_n^*$.
   - **Evidence, by machine.** (13) by two engines (table above), exact over $\mathbb Q(i)$, Laurent in $K,\bar K$.
   - **Scope.** The text has the right scope. $h(1,0)=0$ is part of level 2 ($R_0=-h(1,0)$); the brief's target
     statement leaves it implicit. Real data are the case of conjugate bars.
2. **The rows from the PDE** ((13): C3 and `L4_W11`, `L4_H03..H30`, `L5_W12`, `L5_W21`, `L5_H04..H40`).
   **ACCEPTED (exact).** Two symbolic derivations agree with the files term for term: the lane's
   `hierarchy_check.py` (complex tube operators) and the referee's `review/indep_real.py` (real coordinates, from the
   metric). The X73 referee's sample-point engine also agrees, at 7 + 9 axes. Pure parts: $W_{03}=W_{30}=0$ after
   $c_5^*$, in both engines.
3. **Transport identity (4)** (X60 (7); X73's lemma). **ACCEPTED.** The Cartan proof (l. 61–64) is complete. It needs
   only $\Delta\chi=0$ and (D), no QS. It holds exactly at degrees 0–3 on both engines' series, and the `hFFGG`
   controls break it at degree 3 in both.
4. **Lemma L, Lemma K, (15), Theorem (H′)** (l. 157–174). **ACCEPTED.**
   - **The statement.** Given level $n-1$ and $c_n=c_n^*$:
     - level 3 iff C3 = 0;
     - level 4 iff $W_{11}=H_{03}=0$;
     - level 5 iff $W_{12}=W_{21}=H_{22}=0$.
     Each holds identically along the arc. This is $n-2$ new real conditions.
   - **The proof.** I re-derived Lemma L's degree count and Lemma K's change of variables
     ($K\partial_Z-\bar K\partial_{\bar Z}=-2K\bar K\partial_Y$). The coefficients $1/(2K^2\bar K^2)$, $1/K^3$ and
     $1/(6K^2\bar K^2)$ of $\lambda F_1^{d}$ are correct.
   - **Wording.** One imprecision, see Errors 1.
   - **Prior work.** For $n=3,4$ the content is X60's "leading part of (7)". For $n=5$ it is X73's compatibility
     lemma, which X73 states pointwise with frozen profiles. New here: one uniform statement with proof.
5. **The relations (16)** (l. 176–195).
   - **The explicit top coefficients. ACCEPTED.** I recomputed all four displayed equations, their $\sigma$-images
     and the seven solved forms by hand.
   - **$\Lambda_2=[F_2,R_2]-w_0\omega_GR_2$. ACCEPTED.** Re-derived by hand. At degree 2, $\{F,R\}_2$ is
     $[F_1,R_3]+[F_2,R_2]+P[F_1,R_2]$, and $[F_1,R_2]=0$; $(w_GR)_2=w_0\omega_GR_2$.
   - **"(4) is exactly zero on the file rows" at degrees 1–3. ACCEPTED (exact).** Reproduced by rerun. Logically, it
     also follows from verdicts 2 and 3: the files are the engine's $R,S$, and (4) holds for them.
   - **$\Lambda_3$.** It contains $\mathrm{C3}'$, $W_{11}'$ and $H_{3\cdot}$ without derivatives (checker's "rows
     used").
6. **M126 Prop. 7.1 sharpened** (result.md item 3). $KH_{12}-3\bar KH_{03}+iQW_{11}$ is a multiple of C3; no
   $\mathcal C_3'$, $\mathcal C_3''$ or $w_{11}'$ is needed. **ACCEPTED (exact).** The referee's engine divides the
   file polynomials by C3 directly, remainder 0. The control without $iQW_{11}$ leaves a remainder.
7. **No quintupole in the genuine rows (17).** $W_{12},W_{21},H_{22}$ contain no $c_5$ and no $c_5'$. $c_5$ enters
   $H_{13},H_{31}$, and with $c_5'$ $H_{04},H_{40}$. **ACCEPTED (exact).**
   - **By hand.** It follows from Lemma B and (12): $c_5$ reaches $R_4$ only through
     $\mathcal D(\text{pure }\bar Z^4)+\text{pure}$, i.e. through $\bar Z^4$ and $Z\bar Z^3$ and their conjugates.
   - **By machine.** Both engines.
   - **Every $n\ge5$.** The same hand argument gives a $c_n$-free genuine $H$ coefficient for every $n\ge5$, e.g.
     $H_{23}$ at $n=6$. Accepted in outline: the argument is complete, but no level-6 row was computed.
8. **Corollary (the eight rows of (T))** (l. 197–204).
   - **Statement.** On an irreducible $D$-invariant $S$ of X88's chart, the eight rows vanish in $\mathbb C(S)$ iff
     $H_{03},W_{12},W_{21},H_{22}$ do.
   - **Grade: ACCEPTED.**
   - **The logic.**
     - Evaluation is a differential homomorphism into $\mathbb C(S)$. It kills C3, $W_{11}$ and their derivatives,
       which are solved identically on the chart.
     - (16) at $m=2$ gives $[F_1,R_3]=0$: $\Lambda_2$ is a multiple of C3, and $DS_2=0$. So $R_3=0$ from
       $H_{03}=0$.
     - Then $\Lambda_3=0$, and $D$-invariance gives $W_{12}'=W_{21}'=0$. So $[F_1,R_4]=0$, and $R_4=0$ from
       $H_{22}=0$. Lemma K applies since $K\bar K=1/t\ne0$.
   - **The section $K=1$.** The transfer is one sentence in the text. It holds because every relation in (16) has a
     single frame charge. Normalising by $K^m$ turns the physical derivative into X88's charged derivative
     $D+m(a-2c)$, and that derivative kills a row vanishing on $S$.
   - **Not done.** It was not rerun on X88's field. That is not needed: it is a formal consequence of an identity
     in $\mathcal R$.
9. **"The smallest certified input"** (l. 206–213; result.md l. 9–10). **Accepted with an amendment**, see Errors 2.
10. **The checker as a deliverable.**
    - **Accepted.** It builds everything before reading a file, prints both sha256 (they match the files in git),
      and keeps four controls that fail where the text says. Its tags match the text's equations.
    - **What it does not check.** (10) is machine-checked only for the harmonic part $X_n$; the text says so.
      Laplace is asserted only below degree $n-2$ before each solve and is not re-verified on the final $\chi$.
      The referee's engine does verify it through degree 3.

## Errors and overstatements

1. **`hierarchy.md` l. 159 (Lemma L).** "$\Lambda_m$ is linear in $R_k,\dot R_k$ ($k\le m$) …".
   - **What the proof gives.** The proof (l. 163) shows $\dot R_k$ occurs only for $k\le m-1$. The checker
     confirms this: no derivative of an $H_{3\cdot}$ row at degree 3.
   - **Correct statement.** "linear in $R_k$ ($k\le m$), $\dot R_k$ ($k\le m-1$) and $S_k,\dot S_k$ ($k\le m-1$)".
     The sharper form is what the corollary uses.
2. **`hierarchy.md` l. 206–208 and `result.md` l. 9–10.** "For a formal proof of (T) it suffices to certify, from
   the PDE, the five $\sigma$-classes … 3795 terms."
   - **What else is needed.** That is true for (T) stated with the four genuine rows. (T)'s existing certificates
     (X88 generators, X84/X86 leaves) use all eight file rows. To reuse them, a formal proof also needs the identity
     (16) at degree 3 on the files. This is a pure algebraic identity, no PDE: it puts the file's
     $H_{04},H_{13},H_{31},H_{40}$ in the differential ideal of the genuine rows.
   - **The comparison.** "From 13 rows (15 182 terms)" compares all rows with $\sigma$-classes. Like with like is
     8 $\sigma$-classes, 8812 terms, against 5 classes, 3795 terms.
3. **Not an error.**
   - In the docstring of `hierarchy_check.py`, (8) is listed as a step, but no line of the transcript carries it.
     The text lists (8) as hand only, which is consistent.

## Relation to the graph

- **[c0286807] Level-5 near-axis rows** (now "exact | no referee grade"). New evidence: the symbolic second
  derivation the brief asked for. **Proposed text:**
  > [exact | ACCEPTED] Two symbolic derivations from the equations (M145 and its referee). C3 and all twelve rows of
  > `res_L45.json` agree exactly with each engine: difference 0 as polynomials over Q(i), Laurent in K, Kb. The
  > engines:
  > - M145's `hierarchy_check.py`, in X60's tube-operator form;
  > - the referee's `review/indep_real.py`: real Bishop coordinates and real jets, operators from the metric,
  >   level 2 derived from R_1 = 0, Laplace and multipoles by linear solves, h's G-derivatives from (D) by a series
  >   ansatz. It converts to the file variables only at the end.
  >
  > The two share no code. Controls: h_FFGG + 1 changes exactly the five L5_H rows (1, 2, 3, 2, 1 terms) in both
  > engines; the conjugate dictionary breaks all thirteen rows. The written derivation is M145 `hierarchy.md`,
  > Theorem (H). Files: `swarm/M145/hierarchy.md`, `swarm/M145/hierarchy_check.py`,
  > `swarm/M145/hierarchy_check.txt`, `swarm/M145/review/indep_real.py`, `swarm/M145/review/indep_real.txt`.
  > Verdicts: swarm/M145/REVIEW.md#Verdicts (1, 2).
- **[64f35a61] M126's hierarchy, levels ≤ 4.** Already ACCEPTED at levels ≤ 4. New: a written proof of levels 2–5
  from the statement. **Proposed evidence item:**
  > [exact | ACCEPTED] Theorem (H) (M145 `hierarchy.md`). For any harmonic χ along an arc with ∇χ = T, any formal
  > profile pair satisfying (D) and K Kb ≠ 0: level n (n = 2..5) holds iff
  > - h(1,0) = 0 and (L2) hold, with w(1,0) = 2i(K gb − Kb g);
  > - c_j = c_j^* (the unique solution of the pure parts of (W − w)_{j−2}, pivot −2j(j−1) i Kb^2) for 3 ≤ j ≤ n;
  > - and C3 and the rows of `res_L45.json` vanish.
  >
  > Hand proof in tube form; the machine identities are verdict 2. Verdicts: swarm/M145/REVIEW.md#Verdicts (1).
- **New fact (proposed): "Genuine rows of the near-axis hierarchy, levels 3–5 (M145 Theorem (H′))"**, ACCEPTED (exact):
  > Along an arc with K Kb ≠ 0, given level n−1 and c_n = c_n^*:
  > - level 3 ⟺ C3 = 0;
  > - level 4 ⟺ W11 = 0 and H03 = 0;
  > - level 5 ⟺ W12 = W21 = 0 and H22 = 0;
  >
  > each identically along the arc, n − 2 new real conditions. The reason is the transport identity
  > B.∇S = h_G S + {F,R} − w_G R, whose degree-m part is D S_m − [F_1, R_{m+1}] = Λ_m. Λ_2 = [F_2,R_2] − w_0 ω_G R_2
  > is a multiple of C3; Λ_3 is linear in C3, C3', W11, W11', H_3·. Hence R_{m+1} = λ F_1^{m+1} once S_m ≡ 0.
  >
  > Exact on the files: (4) with the file rows is identically zero at degrees 1–3. The explicit relations are
  > - 2Q W11 − 2i(K H12 − 3Kb H03) = Λ_02, W11' − 4i(K H21 − Kb H12) = Λ_11;
  > - 2Q W12 − 2i(K H13 − 4Kb H04) = Λ_03, W12' + 4Q W21 − 2i(2K H22 − 3Kb H13) = Λ_12;
  >
  > with their σ-images. W12, W21, H22 contain no quintupole.
  >
  > Corollary: on an irreducible D-invariant S of X88's chart, (T)'s eight rows vanish in C(S) iff H03, W12, W21,
  > H22 do.
  >
  > Prior: X60 (the leading part of (7), levels 3–4); X73's compatibility lemma (level 5, pointwise). Files:
  > `swarm/M145/hierarchy.md` §5, `swarm/M145/hierarchy_check.txt`, `swarm/M145/review/indep_real.txt`. Verdicts:
  > swarm/M145/REVIEW.md#Verdicts (4, 5, 7, 8).
- **[7f4c1a9f] M126 Prop. 7.1.** Note: its first relation sharpens to $Ke_{12}-3\bar Ke_{03}+iQw_{11}\in(\mathcal C_3)$,
  exact (verdict 6).
- **[a282cf5c] (T) at $h_F\ne0$.** Note: on a $D$-invariant $S$ the hypothesis "the eight rows" is equivalent to the
  four rows $H_{03},W_{12},W_{21},H_{22}$ (verdict 8). This does not change (T) or its grade.
- **Contradictions:** none. **[2f15dd88] (N):** no change of grade or scope. One failure mode, a wrong row, is now
  closed at ACCEPTED level. Rows → $(X,\Xi_4)$ already has two derivations (X88 verdict 7, exact), so the chain
  PDE → rows → $(X,\Xi_4)$ has two symbolic derivations at every link.

## Open questions

1. **(T) with four rows.** Does X88's degree bound (V) hold with the four genuine outputs in place of the eight?
   - **What the relations give.** By (16), the eight rows through derivative order $j$ lie in the differential
     ideal of the four through order $j+1$, modulo C3, $W_{11}$, which vanish on the chart.
   - **The precise question.** Is the generic affine position-fibre length of $\{H_{03},W_{12},W_{21},H_{22}\}$
     through order 3 still $\le23$ (or 21 at $\omega_F=4$)?
2. **Level 6.** Are $W_{13},W_{22},W_{31}$ and one $H$ coefficient ($H_{23}$, $c_6$-free by verdict 7) the genuine
   level-6 rows? Do X78's nine level-6 rows [195cd454] satisfy (4) at degree 4 exactly? [195cd454] also has no
   referee grade, like [c0286807] before this review.

## What it answers

- **The question.** The brief asked for the chapter that produces C3 and `res_L45.json` from the equations: a
  self-contained text a formalizer can follow, with a checker aligned to its numbered equations. It is delivered and
  correct, within the 250-line target. The brief's three specific items are answered:
  - the genuine rows per level;
  - the relations by hand and as an exact identity on the files;
  - the smallest certified input, with the amendment in Errors 2.
- **The premise.** It is right for the round's aim, an understandable and formalizable proof of (N). The text
  derives the whole shared base (level $n$, (D), $w=w_0e^L$, $|B|=1$, the parallel frame) from the statement. The
  only wording gap, $h(1,0)=0$ in level 2, is handled correctly.
- **What follows.**
  - Every computer step of (N) now stands on input with an ACCEPTED symbolic second derivation: the rows (this
    review) and rows → $(X,\Xi_4)$ (X88 verdict 7).
  - No case of (N) changes: (N) was already proved [2f15dd88]. What changes is the certification of one input.
  - For a formal proof, the hierarchy chapter exists, and (T)'s hypothesis can be stated with four rows.

## Tools and techniques

- **A second exporter in real coordinates** (`review/indep_real.py`).
  - It gives an independent derivation of the rows at modest cost (17–40 s, 344 MB at level 5).
  - The canonical normal form modulo $\rho|K|^2=1$ by flint division (one polynomial, lex order, $k_1$ first) keeps
    the real form small. Without it, $H$ grew to 659k terms and the run exceeded 1 GB.
  - **Reuse.** For level 6, raise MAXN to 6, take $h$ to order 5 and $L$ to order 4, and add the rows. Expect
    several GB.
- **The file-level transport identity** (16).
  - It turns "row X follows from rows Y" into one checkable polynomial identity, with no Gröbner basis.
  - This is the pattern for shrinking certified input at any level. At level 6 it would give $H_{05},\dots,H_{50}$
    from $H_{23}$ and the $W_{\cdot\cdot}$ rows.

## Important

Nothing urgent is wrong. For the graph merge: [c0286807] can be graded **ACCEPTED (exact)**, with the proposed text
above. The two corrections to the text (Errors 1, 2) are wording.

## Next steps

1. **Level-6 symbolic check.** Run the lane's checker raised to MAXL = 6 against regenerated `res_L6.json`
   (`swarm/X78/brief/export_L6.py`, sha256 c691f0f3…, about 140 s). The lane's engine is light: 103 MB at level 5.
   Then run the referee's real engine at level 6 for the second derivation (cluster or SW_MEM_GB ≥ 4). This would
   grade [195cd454] in the same way. About 2 h.
2. **(T) with four rows** (open question 1): rerun X88 `top.py` with the four outputs to derivative order 3. About
   1 h.
3. **Formalization.** Take `hierarchy.md` as the hierarchy chapter, with Errors 1, 2 fixed. Certify the five
   $\sigma$-classes, plus (16) at degree 3 if (T)'s certificates keep eight rows.
