# M288 · Referee report

Referee: Claude Opus 5.5, 20 Dec 2026, cores 8–9. I read BRIEF, BRIEF_NOTES, INBOX, result.md, NOTES.md,
[rows_identities.md](rows_identities.md) (all of it), [rows_check.py](rows_check.py), [lean/FlatRows.lean](lean/FlatRows.lean),
and the sources: E1b §§0–1, 4–5, B4.5.md §§1–2, rotation.md §1, check.md §3, sources.md §2, proof.md §2 (1),
X186's rows.py, and 34's `ZeroJoinHigh{System,Commute,Closure,Constraint}.lean`.

**Summary.** Every result I checked holds as stated. I re-derived the rows with my own engine and my own code,
independently of rows_check.py and rows.py, in two ways: in abstract names and from scratch in the concrete
coefficients. I also checked (4) in explicit Euclidean geometry. **`lean/FlatRows.lean` compiles:** no errors, no
`sorry`, 27 linter warnings for unused `simp` arguments, 26 s CPU. Its seven theorem statements are equal to my
independently derived rows. Lemma G is now checked by brute force through row 6, both for the full rows and for O's
reduced rows. No mismatch with B4.5. No `GAP`.

Commands (review scripts in [review/](review/), not committed):

| Check | Command | Time |
|---|---|---|
| Re-derivation, layers A and K, Lemma G to row 6 | `SW_MEM_GB=4 swarm/sw run M288 swarm/M288/review/rederive.py --deep=6` → [review/rederive.txt](review/rederive.txt) (163 exact checks) | 126 s, 2.6 GB (0.4 s without `--deep`) |
| (4) in Euclidean geometry | `swarm/sw run M288 swarm/M288/review/euclid.py` → [review/euclid.txt](review/euclid.txt) | 3 s |
| Lean build | `SW_CORES=8-9 swarm/sw lean-pressure M288 lake env lean <copy of FlatRows.lean>` → [review/lean_orig.log](review/lean_orig.log) | 26 s CPU (9 min wall, mostly waiting for a slot) |
| Lean statements vs re-derivation | `swarm/sw run M288 swarm/M288/review/lean_vs_derived.py` → [review/lean_vs_derived.txt](review/lean_vs_derived.txt) | 2 s |
| Lane's checker, rerun | `swarm/sw run M288 swarm/M288/rows_check.py` → [review/rows_check_rerun.txt](review/rows_check_rerun.txt) | 23 s, 199 checks, same transcript up to set order |

**Independence.** [review/dalg.py](review/dalg.py) is a free differential algebra in pure Python, written for this
review: Laurent polynomials as dicts, and T, X, P as derivations on atoms, with no sympy. On it,
[review/rederive.py](review/rederive.py) derives Pe, Xe, Ps, (6), Pr and Pw from (4), the bracket at the modes and the
definitions. It then compares them with formulas I typed from rows_identities.md §§2–5. Layer K starts again from
(4), with the coefficient values typed from rotation.md §1, and reads R.2 and R.4–R.6 directly in the form E1b §0
states them. So it does not specialize the abstract layer. [review/euclid.py](review/euclid.py) (sympy, 60 digits)
does not use the chart, the frame calculus, or the free-derivative model. What all three share with the lane is the
statement of (4) and (1).

Two mutation tests make the checks fail, as they should: a sign of $h$ in (1), and $-5\to-4$ in $c_s$.

## Verdicts

| # | Result (hypotheses, scope) | Grade | Evidence | Missing for the next grade |
|---|---|---|---|---|
| 1 | **Setting H1–H8** (§1). The bracket (Br) follows from H1–H4. No use of $A^{-1}$, of an equilibrium relation, or of $[T,X]$ on coefficients. | ACCEPTED | My derivation uses exactly these hypotheses. The same hypotheses are the fields of `Frame`/`Rows` in the compiled Lean file. I checked by hand that they have a model: functions of $(\psi,m)$, $P=T+\omega D$, $[X,T]=\ell kT$ from $X\log a=-\ell k$. They are consistent and match B4.5 §1 (orthogonal product chart, $X=\partial_\psi$, $T=a^{-1}\partial_m$). | Out of scope: the analytic supply of H6 and H7 with error classes (expansions §2, steps 1–3). |
| 2 | **Layer A, A1–A5 with forcing** (§2). $cPe$, $Pe$, $Xe$, $Ps$, the constraint (6), $Pr$, $Pw$, every coefficient and forcing term explicit. No $De$ in $Ps$. In (6), $Xh$ and $Xs$ appear only as $Hw$ and there is no $r$. In $Pw$ the coefficient of $w$ is $p_u$, and $p_uXh=\bar p\,r$. | ACCEPTED | rederive.py, independent: the direct computation equals the md formulas. The Lean statements are proved by the compiled file and equal my derivation. | none |
| 3 | **R.1–R.5 exactly** (§3). The table $M_1,M_0,M_{-1},M_{-2},M_{-3}$; $m_W^{(0)}$, $m_W^{(1)}$; no $\lambda^1$ in $P\hat w$; $P\hat r=-Am\hat h$; $C_5=J\hat s+H\hat w$, $C_4=C_Y\hat y+C_E\hat e$; $C_5\circ M_1=0$; all of them free of $D$. Both pivots $JD+$($D$-free), with the stated remainders. | ACCEPTED | rederive.py, independent, and in concrete form (layer K, E1b's letters). | $m_W^{(j)}$ for $j\ge2$ and $C_3,\dots,C_0$ are checked only through the whole rows and the weight grading, not term by term (they are transcript output). |
| 4 | **Lemma G** and its consequences: orders $(5,5,6,7,8,9,10)$, $\mathbf m_{i+1}=\mathbf m_iM_1$ for $i\ge1$, $w$-coefficient $(T+p_u)^iH$. The same for O's reduced rows, with $Hw$ dropped before iterating. | ACCEPTED | The two-line proof is correct (re-proved). Brute force in layer A through **row 6** (1,463,650 terms; 5,447 and 24,142 for rows 2–3, the lane's counts), including the $w$-coefficient. Reduced rows 0–6: orders, no $w$, $r$, tops $\mathbf m_{i+1}=\mathbf m_iM_1$. The lane reached row 3. | none |
| 5 | **R.6 structurally** (§4). $L=TC_5+C_5M_0+C_4M_1=L_f+c_s\hat s+JI\hat h+c_w\hat w+HI\hat r$, (F1) $S_1=-2c^{-1}T(cfB)$, (F2) $V_1+C_E=-4m$, $c_s=TJ+p_uJ-5mAH$, $c_w=TH+p_uH$. The slow factor $JI\mathcal G$ on $\ker M_1$. | ACCEPTED | rederive.py: abstract layer, and the concrete layer from scratch (E1b's $L_f=-4\{fB_0\widehat S(\beta d+A\chi u)+m_s(A\chi B_0d+Ju)\}$, $\widehat S=q-t+\eta q/(1+\eta)$, and $L=JI'\mathcal GW$ on E1b's vector). (F1), (F2) and $c_s$ also by hand. | none |
| 6 | **Layer K** (§5). Values, K1–K8, $\widehat S=\tfrac12T\log(cfB_0)=\tfrac12T\log(\vert B_*\vert^2\ell^4)=2q+H/(\rho(1+\eta))$; the printed $M$, $C_d$, $Y_s$, $C_Y$. | ACCEPTED | rederive.py, layer K. | The other printed values ($\epsilon_x,\nu_x,\varsigma_x$, …) were not checked one by one. They are transcript output and are not used by E1b. |
| 7 | **Sources (15), (16)** with any $\widehat C$, $P\sigma=-\widehat CD\sigma$: the leading terms, $o_e$, $o_x$, $o_s=\tfrac12p_df-m_s$ (free of $D$, so $O_0$), $(Q/c)(X^2\sigma+g_cD^2\sigma)$, $o_1$ free of $D,\widehat C,T\widehat C,X\widehat C$, $o_{01},o_{00}$ of degree $\le1$ in $(\widehat C,T\widehat C,X\widehat C)$. | ACCEPTED | rederive.py, layer K. | none |
| 8 | **(4) from the strain equations** (§6), chart and frame. | ACCEPTED | The lane: two exact routes. I checked route 2's connection table by hand ($\nabla_{E_3}T=tE_3$, $\nabla_TE_3=0$, …). Mine: euclid.py solves the linearized system (1) for $(Ty,Tu,Xy,Xd)$ in explicit Euclidean geometry, two flux functions (one asymmetric, one Solov'ev type), three points each, $A(\psi)$ non-constant. It equals (4) with rotation.md's coefficients to $10^{-60}$ (numerical). | none |
| 9 | **§7 inputs.** (5); the transverse $D$-degrees $(0,0,0,0,-)$, $(0,0,1,-,-)$, $(2,1,1,0,-)$, $(2,2,2,1,0)$; $c_u=-3gj_u-Tj_u$ at the join; E2b Step 3 ($p_u-2T\log b=-2H/\rho$, $Jc/Q=2\beta/(b\rho)$); **$j_1=7$** (forcing order $2$ in (6), $3$ in row 1, $\le2+i$ in row $i$). | ACCEPTED | The degrees and forcing orders by rederive.py. $c_u$ and E2b Step 3 by hand. $j_1$: the induction is immediate (P raises the order by one, and $Pw$ brings order 2). | The sentence that the $\varepsilon_i$ enter "with coefficients polynomial in $D$ of degree $\le2+i$" (§7, last item) is not checked. It is incidental, since any fixed degree is a polynomial loss. Grade CLAIM. |
| 10 | **E1b Steps 2–4.** $\det(\varphi_1,\varphi_2)=\Delta$, $\mathbf rM_f=(Br_u,0,0,r_d)$, $\mathbf rM_f^2=(0,\mathbf rN_2,0)$, $\det N_2=-B\Delta$, $q(\mathbf r)=Jr_d^2-B\beta r_u^2$, **$\det\mathcal F=B\,q(\mathbf r)\,q(\mathbf rN_2)$**. | ACCEPTED | By hand, with the sign: one row transposition and an even column permutation. This pins the sign that M280's REVIEW left as $\pm$. | none |
| 11 | **Row orders reconciled.** E1 reads rows 0–5, of orders $(5,5,6,7,8,9)$. O reads rows 0–6, of orders $(5,\dots,10)$. | ACCEPTED | Verdict 4; the same as M280's referee. | none |
| 12 | **`lean/FlatRows.lean`**: `Data`, `Frame`, `State`, `Rows`; `X_one`, `T_one`, `Xci`, `Tci`, `cPe`, `Pe`, `Xe`, `Ps`, `constraint`, `Pr`, `Pw`. | **Compiles** (Lean v4.36.0, the pressure package's Mathlib cache) | review/lean_orig.log: exit 0, no error, no `sorry`, 27 unused-`simp`-argument warnings. Statements equal to the independent derivation ([review/lean_vs_derived.txt](review/lean_vs_derived.txt)). | Not in the pressure package yet. The scaled R.1–R.6, Lemma G and the `Data` instance (K1–K8) are not in Lean. |
| 13 | **34's Lean already proves the homogeneous layer A and the class form of $L$.** `De`, `Ve`, `Ps`, `Pr`, `Pw`, `constraint`, `first`, with $A$ a free field. Limit: these live in `Frame extends Scale.Transport`, and `first` is a class statement. | accepted in outline | I read `ZeroJoinHigh{System,Commute,Closure,Constraint}.lean`. They are compiled in the package cache (oleans of 15 Dec). `Data` has `A` free, and `Rows`/`Identities` carry no zero-pairing hypothesis. | It was not tested whether B4.5's estimates fit `Scale`. |
| 14 | **Small corrections.** In sources.md (15), the $\sigma$-coefficient of the $Ps$ source is $O_0$, which sharpens $O_1$. E1b §5's "order $\le6$ for $h_n$" overcounts: with (3) and $Pr$, $h_n$ enters only as $h$, $r_h$, $w$. | ACCEPTED | Verdict 7; the reading of §§2, 7. | none |

## Errors and overstatements

No mathematical error found. Changes of status and two wording points:

* [result.md](result.md) "Files", "What failed" and "Next steps" 1; [rows_identities.md](rows_identities.md) l. 8, §9
  ("not compiled", "untested Lean"); the header comment of [lean/FlatRows.lean](lean/FlatRows.lean):
  **the file compiles** (verdict 12). Correct statement: "compiled by the referee, Lean v4.36.0, 26 s CPU, no
  errors; 27 unused-simp-argument warnings."
* [result.md](result.md) "What failed", 3rd item, and rows_identities.md §7 ("rows 4–6 rest on the paper proof"):
  rows 4–6 are now checked by brute force too (verdict 4).
* rows_identities.md §4, l. 248: "It has no $\hat y$, $\hat e$ component, because $C_4$ lives on $(\hat y,\hat e)$
  only." The reason is incomplete. Correct: the $y$ and $e$ rows of $M_1$, and the $s$ and $w$ rows of $M_0$, contain no
  $\hat y$, $\hat e$.
* Not M288's error. E1b §0 R.6 writes $L=L_f+c_ss+JI'h+c_wW$. The exact row has the further term $HI'\hat r$, which
  is in $\mathcal E$ because $\vert r_h\vert\le\mathcal E$. A Lean statement of R.6 must carry it, either explicitly or
  in the error. M288 says so (§8).

## Relation to the graph

* All results expand accepted facts: B4.5's sub-companion R and E1b inside
  [cb833b77](../../knowledge/graph/cb833b77.md), with uniform estimates [458d64a3]. Nothing contradicts a fact. The
  evidence is new: so far R.1–R.6 rested only on the assertions of X186's rows.py.
* Proposed text for the graph merge, as an evidence note on cb833b77 (or as a new proved fact used by it):
  > **Rows of the flat frontier as exact identities (M288).** In a commutative ring with derivations $T,X$, a
  > central $D$ with $TD=XD=0$, $P(ab)=(Ta)b+aPb$, the bracket $XP=PX+\kappa P+mD$, and the four relations
  > $cc^{-1}=1$, $Tc=-j_d$, $T\delta=\alpha\delta-cH$, $p_u=A\bar p$, $TA=0$: the rows (4) with arbitrary forcing imply
  > $Pe,Xe,Ps$, the constraint (6), $Pr$, $Pw$ with explicit coefficients and forcing terms, and R.1–R.6 of B4.5
  > exactly. All scaled matrices are $D$-free, $C_5=Js+Hw$, $C_5M_1=0$, $L_f=-2c^{-1}T(cfB)(\beta d+\gamma u)-4m(\gamma
  > Bd+Ju)$, $c_s=TJ+p_uJ-5mAH$, $c_w=TH+p_uH$, and the row orders are $(5,5,6,7,8,9,10)$. At the values of the flat
  > frontier, $\widehat S=\tfrac12T\log(\vert B_*\vert^2\ell^4)=2q+H/(\rho(1+\eta))$. No $A^{-1}$ and no equilibrium
  > relation are used. Grade: proved (exact | ACCEPTED, M288 REVIEW). Evidence: `swarm/M288/rows_identities.md`,
  > `swarm/M288/rows_check.txt`, `swarm/M288/lean/FlatRows.lean` (compiles, layer A), the referee's re-derivation
  > `swarm/M288/review/rederive.txt` (Lemma G through row 6).
* The review scripts and logs are not in git (REFEREE rule). If the merge cites them, commit
  `review/{dalg.py,rederive.py,rederive.txt,euclid.py,euclid.txt,lean_vs_derived.py,lean_vs_derived.txt,lean_orig.log}`.
  `review/FlatRows_orig.lean` is the lane's file unchanged (sha256 `18f0d150…`) and need not be committed.

## Open questions

1. **Lemma G with forcing.** Is there a structural statement, provable in Lean, that the forcing part of row $i$ is a
   finite sum of $D$-free coefficients times $D^k$, $k\le k(i)$, times words of length $\le2+i$ in $T,X,P$ applied
   to $\varphi_1,\dots,\varphi_h$? E1b's error class $\mathcal E$ needs exactly this. M288 gives the orders, not a
   statement.
2. Do 34's `Scale` classes fit B4.5's estimates (9)–(11) (M288's route (a))? Or do the exact $D$-free expansions make
   the classes unnecessary? (My view is under Next steps.)

## What it answers

* The brief asked for (1) the setting, (2) explicit identities with step lists, and (3) a program, plus the "on
  the way" inputs. All are delivered, and all hold. Sub-companion R's algebra is now explicit: E1b no longer rests on
  rows.py's assertions. Through `FlatRows.lean`, layer A is already Lean. The risk the brief named, a convention
  mismatch between rows.py and B4.5, does not occur. The Euclidean check confirms the signs of (1) and the
  coefficients of (4) in a concrete geometry.
* Premise: right. It was the last unexpanded algebraic input of B4.5 (expansions §9). It serves the round's aim, the
  formalization of X186's extension.
* What remains for R in Lean: the scaled R.1–R.5 (mechanical), R.6 (six small certificates, already in the
  transcript), Lemma G for rows 2–6, the forcing bookkeeping (open question 1), and the `Data` instance at the
  values of §5 (K1–K8, `field_simp`).

## Tools and techniques

* **The free-differential-algebra engine** [review/dalg.py](review/dalg.py) (~200 lines, pure Python, exact Laurent
  coefficients): rows 1–6 of (6) in 65 s and 2.6 GB. With sympy, row 3 took 13–17 min, and row 4 was not reached in
  45 min. It is worth a place in `qslib/` for lanes that iterate transports or commute derivations on mode rows
  (X155-type and M186-type rows).
* **Concrete-geometry checks of mode rows.** Solve the linearized strain system in explicit Euclidean geometry,
  with an arbitrary flux function and a non-constant $A(\psi)$, at high precision, and compare with the stated rows.
  It catches sign and orientation conventions that two symbolic routes on the same model could share.
* Parsing a generated Lean statement back into a polynomial and comparing it with an independent derivation
  (lean_vs_derived.py). Cheap, and it shows that the compiled theorems state what the mathematics file says.

## Important

* **`swarm/M288/lean/FlatRows.lean` compiles as it is** (no errors, no `sorry`, 26 s CPU). Its statements equal the
  independently derived rows. The proof writer of B4.5 (`QS.FlatFrontier`) can take it as the layer-A file.
* **What the proof writer should work from:** [rows_identities.md](rows_identities.md) §§1–5 (setting H1–H8, A1–A5,
  the R.1 table, R.3–R.6, K1–K8). All of it is ACCEPTED here. The verdicts above say what was checked term by term
  and what only through whole rows.
* Nothing in the graph is shown wrong.

## Next steps

1. **Move `FlatRows.lean` into the pressure package** (e.g. `QS/Proofs/FlatFrontierRows.lean`), and drop the unused
   `simp` arguments. `constraint` is cheap: the whole file takes 26 s CPU including imports, so no split is needed.
2. **Add R.6** as six `linear_combination ... * p.inv` lemmas (F1, F2, $L_d$, $L_u$, $c_s$, null), with the
   multipliers from rows_check.txt. Then add $L=TC_5+C_5M_0+C_4M_1$ as one `ring` after rewriting $P$ of (6).
3. **Lean route.** I recommend M288's route (b), the unscaled structures of FlatRows with exact $D$-polynomial rows,
   over generalizing 34's `Scale`. Every coefficient is $D$-free and built from finitely many smooth functions and
   $c^{-1}=-b\rho$. So "bounded uniformly in $n$" reduces to finitely many sup bounds on the collar, and E1b's
   abstract "six rows" lemma can be stated for $D$-polynomial rows with a weight. This is a judgment call, not a
   tested comparison.
4. **Lemma G in Lean** for a row given as a finite family $(c_{x,i})$: one lemma by Leibniz and the definition of the
   $M_k$, then iterate it to row 6. Together with open question 1 for the forcing.
5. **The `Data` instance** at the values of §5, and K1–K8, by `field_simp`. Only K1–K4 enter the rows. K5–K8 are the
   dictionary to E1b.
6. Optionally, `dalg.py` into `qslib/` with a test. The homogeneous term counts of rows 1–4, 1,128, 5,447, 24,142
   and 100,717, make a regression test. (The lane's "1,353" for row 1 counts forcing terms as well. Its counts for
   rows 2–3 are homogeneous and agree with mine.)
