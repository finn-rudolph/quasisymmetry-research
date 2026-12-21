# M288 · result

**R.1–R.6 hold exactly, with no mismatch against B4.5, and they do not need a large identity.**
They follow from four short relations between about 25 coefficient names, the same names as
`QS.Meridian.High.Data` in 34's Lean. No `URGENT: GAP`.

Files: [rows_identities.md](rows_identities.md) (the mathematics: setting, identities, step lists),
[rows_check.py](rows_check.py) and its transcript [rows_check.txt](rows_check.txt)
(`ALL CHECKS PASSED: 205 exact checks`, 19 min with `--deep=3`; 10–20 s without `--deep`), [lean/FlatRows.lean](lean/FlatRows.lean)
(generated draft, **not compiled**).

Evidence level of everything below: **exact, internally checked** (my program, sympy, free
differential symbols; term-by-term agreement with the referee's rows.py). Not refereed. Nothing was
compiled in Lean.

## Results

1. **The setting** ([§1](rows_identities.md#1-the-setting)). Eight hypotheses H1–H8, each with its
   source in B4.5. The bracket on all of $R$ follows from H1–H4 by one `ring`. Not needed for any
   row: $A$ invertible (J1.3), any equilibrium relation, any commutation of $T$ and $X$ on
   coefficients. rows.py imposes nothing that B4.5 does not supply.
2. **Layer A: the rows with forcing, in abstract coefficients**
   ([§2](rows_identities.md#2-layer-a-the-rows-with-forcing)). $Pe$, $Xe$, $Ps$, the constraint (6),
   $Pr$, $Pw$ with all coefficients and all forcing terms $S_e,S_x,S_s,S_0,S_w$ explicit. Hypotheses:
   the rows (4), the bracket, and $c\,c^{-1}=1$, $Tc=-j_d$, $T\delta=\alpha\delta-cH$, $p_u=A\bar p$,
   $TA=0$. Each row is one `linear_combination` of one bracket instance and the rows; the
   multipliers are printed and checked.
3. **R.1–R.5 exactly** ([§3](rows_identities.md#3-weights-r1r5-exactly)).
   $PU=(\lambda M_1+M_0+\lambda^{-1}M_{-1}+\lambda^{-2}M_{-2}+\lambda^{-3}M_{-3})U$ with the five
   matrices in a table; $P\hat w=p_u\hat w+\sum_{j=0}^5\lambda^{-j}m_W^{(j)}$;
   $(6)=\lambda^5\sum_{j=0}^5\lambda^{-j}C_{5-j}$, $C_5=J\hat s+H\hat w$, $C_4=C_Y\hat y+C_E\hat e$;
   $C_5\circ M_1=0$. All coefficients are free of $D$. A grading lemma (Lemma G) gives the row
   orders $(5,5,6,7,8,9,10)$ and $\mathbf m_{i+1}=\mathbf m_iM_1$.
4. **R.6 structurally** ([§4](rows_identities.md#4-r6-and-the-slow-factor-structurally)).
   $L=TC_5+C_5M_0+C_4M_1$ and
   $L_f=S_1(\beta d+\gamma u)+(V_1+C_E)(\gamma Bd+Ju)$ with two abstract identities:
   $V_1+C_E=-4m$ and $S_1=-2c^{-1}T(cfB)$. So
   $\widehat S=\tfrac12T\log(cfB_0)=\tfrac12T\log(|B_*|^2\ell^4)=2q+H/(\rho(1+\eta))$,
   $c_s=TJ+p_uJ-5m_sAH$, $c_w=TH+p_uH$, and the coefficient of $\hat r$ is $HI'$. The slow factor
   $JI'\mathcal G$ is two lines from these. The 306-term identity of the first test is that
   statement.
5. **Layer K** ([§5](rows_identities.md#5-layer-k-the-concrete-coefficients)): the values of the
   names in $(\rho,b,A,t,z,k,q)$ and relations K1–K8, each one `ring`/`field_simp`. Sources (15),
   (16) with $\widehat C$: explicit $o_e,o_x,o_s,o_1,o_{01},o_{00}$; the $D^2\sigma$ coefficient is
   $(Q/c)g_c$.
6. **(4) from the strain equations, twice** ([§6](rows_identities.md#6-layer-f-4-from-the-strain-equations)):
   in the chart as rows.py does (with the four `linear_combination` multipliers), and in an
   orthonormal frame with the connection coefficients $k,q,t,z$, with no chart. Same four rows.
7. **The other inputs** ([§7](rows_identities.md#7-the-remaining-algebraic-inputs)): (5); the
   $D$-degrees of the transverse rows; both $J$ pivots with $D$-free remainders; E1b Steps 2–3
   ($\det(\varphi_1,\varphi_2)=\Delta$, $\det N_2=-B\Delta$,
   $q(\mathbf r)=\det(\mathbf r,\mathbf rN_2)=Jr_d^2-B\beta r_u^2$) and Step 4
   ($\det\mathcal F=B\,q(\mathbf r)\,q(\mathbf rN_2)$); E2b Step 3; the count: derivatives of
   $\sigma_n$ of order $\le7$ in rows 0–5, so $j_1=7$.
8. **Row orders reconciled**: $d_0=d_1=5$, $d_i=4+i$. B4.5.md lists seven rows because
   sub-companion O reads row 6. E1b lists the six that E1 reads. (M280's referee said the same.)
9. **Agreement with rows.py** (run unchanged inside the program): `Py, Pu, Xy, Xd, Pe` (52 terms),
   `Xe` (48), `Ps` (40), the constraint (351), `Pw` (203 homogeneous + 21 source), `row1` (69),
   `fast` (45), `lead`, `M1`, `M0`, `slow_times_JDelta`: equal as expressions, and at random
   rational points.

## What this says about the structure

* The rows are not special to the flat frontier's coefficients. Any system of the form (4) with
  the four relations has R.1–R.6. The geometry enters only through K1–K4 and, for the *form* of
  $\widehat S$, K7–K8.
* **34's Lean already proves the homogeneous version.** `De`, `Ve`, `Ps`, `Pr`, `Pw`, `constraint`
  (with $C_5$, $C_4$ explicit) and `first` (the row $L$) in `ZeroJoinHighCommute/Closure/Constraint`
  are layer A with the forcing off, and `Data` has $A$ as a free field. M280's "not reusable:
  `ZeroJoinHigh*`" ([expansions §10](../M280/proofs/B4.5_expansions.md#10-library-gaps-for-b45)) is
  too strong for these files. Limits, read from the sources and not from a build: the theorems
  live in a `Frame` that extends `Scale.Transport`, so B4.5 must instantiate `Scale` or copy the
  proofs into a structure without the class fields; and `first`, `obs`, `bRem`, `bPw` are class
  statements. Missing there: the forcing terms, (F1), (F2), K1–K8, the instance of `Data`.
* $A^{-1}$ never appears. $Xh$ and $Xs$ enter (6) only as $Hw$, and $Pw$ only through
  $p_uXh=\bar p\,r_h$.
* The $\lambda^6$ term that rows.py's bound for $P\hat w$ would allow is absent for a reason: the
  $s$ row of $M_1$ is zero, because the $De$ terms of $Ps$ cancel.

## Small corrections to the companions (none changes a result)

* [sources.md](../X186/sources.md) (15): the "$O_1\sigma$" in the $Ps$ term is $O_0$
  ($o_s=\tfrac12p_df-m_s$).
* E1b §5: "order $\le6$ for $h_n$" is a safe overcount. With (3) and $Pr$ substituted, $h_n$ enters
  only as $h$, $r_h$, $w$.

## What failed, and its scope

* **Lean: nothing compiled, no timing.** `swarm/sw lean-pressure M288 lake …` ends with "failed to
  run command 'lake'": no toolchain is reachable from the lane's sandbox. I did not look for
  another way. So `lean/FlatRows.lean` is untested Lean. Checked by the generator: the statements,
  and every `linear_combination` as a polynomial identity under a stated model of the proof state.
  Not checked: that the `simp only [...]` calls reach that state, and four small lemmas.
* A first claim of mine, that $L_d\gamma-L_u\beta=4m\Delta$ closes by `ring` alone, was false when
  $c^{-1}$ is a separate field: it needs a multiple of $cc^{-1}=1$. The transcript has the
  multiplier.
* Lemma G is proved on paper (two lines) and checked by brute force for rows 1–3 only
  (`--deep=3`: 1,353, 5,447 and 24,142 terms; weights $\le5,6,7$, top parts $L$, $L\circ M_1$,
  $L\circ M_1^2$). A run to row 4 was stopped by its 45-minute limit before row 4 was formed.
  Rows 4–6 rest on the paper proof.

## Unfinished runs, cluster

None. No cluster request.

## Not pursued; next steps

1. **Compile `lean/FlatRows.lean`** where a toolchain exists, and time `constraint`, the only large
   `ring` problem (goal 280 monomials, products 530, 102 atoms; `Pw`: 163, 259, 74). If slow, split
   it as 34 does (`VDe`, `DVe` with named tails).
2. **Decide the Lean route**: (a) generalize 34's `Rows` by forcing terms and reuse its proofs, or
   (b) the unscaled structure of `FlatRows.lean`. (a) reuses `first`, `stable` and the class
   calculus; it needs a `Scale` instance for B4.5's estimates (9)–(11), which I did not examine.
3. The instance of `Data` at the values of §5 (K1–K8): small `field_simp` goals, not written in
   Lean here.
4. Lemma G in Lean for general $i$ (or `stable` in 34's style), which E1b's rows 2–5 use.
5. A second engine for the identities (python-flint) was not used. The only non-sympy check is the
   exact evaluation at random rational points.
