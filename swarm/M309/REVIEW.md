# M309 review: the strict hierarchy at zero transform on the circle, against Grad–Shafranov

Referee of lane M309, 20 Dec 2026 (Claude Opus 5.5, cores 6–7). I read the brief, `BRIEF_NOTES.md`, `result.md`,
`NOTES.md` and every script that `result.md` cites. I reran all of them on copies. I wrote a second exporter of the
disk rows, my own solve, my own Grad–Shafranov (GS) to Boozer-disk code, and an exact gauge check. My scripts and
logs are in `swarm/M309/review/` (not committed).

**In one paragraph.** The lane's results hold, and I can strengthen them. The lane derived the degree-6 radial
condition itself. The brief writer's guess $j_2R\beta_4=\mathrm{pp4}\,q(S_2-\langle S_2\rangle)$ is right; I also
derive it by hand. The odd line $c_{21}=c_{03}=-f_3$ is **gauge, not genuine**. It is the orbit of
$\vartheta_B\to\vartheta_B+t_1q$. I check this against the exact rotation through degree 5, including the $t_1^2$
terms. My own exporter is written from X162 §1 with other forms of the longitudinal and Jacobian equations. Its rows
equal the lane's X87 rows term by term for $m=2..7$, on the circle with constant data. Its fibres equal the lane's
P5–P8 fibres. My GS code gives the lane's order-3 and order-4 disk data. It also makes **order 5 exact and
symbolic** (0.7 s): strict P8 $=$ GS through $b_5$ in all profiles. That upgrades the lane's CLAIM. It goes **one
order further**: strict P9 $=$ GS through $b_6$. This is the first order where $|B|\ne F/R$ and the GS scaling
breaks, and it still agrees. Two short arguments of mine settle parts of the lane's pattern for **every** $N$:
- On the constant-data circle at $n=0$ the $m$-rows read $b,f$ only through degree $m-2$. So strict $P_N$ never reads
  $b_{N-2},b_{N-1},f_{N-2},f_{N-1}$, and it is strictly larger than the GS truncations at every order $N\ge5$.
- Strict $P_N$ is exactly the image of literal $P_{N+2}$.

The other half of the lag statement is that each new order is fixed to GS's values. It is exact for $N\le9$ and open
beyond.

## Verdicts

| # | Result (hypotheses, scope) | Grade | Evidence | Missing for the next grade |
|---|---|---|---|---|
| 1 | **Radial equation at $n=0$, degrees 6, 7, 8** (`result.md` §1 item 1). Closed forms with $\beta_d(l)$ general. On the strict P5 fibre: $(\mathrm R6)_0$ $j_2R\beta_4=\mathrm{pp4}\,q(S_2-\langle S_2\rangle)$ with $S_2-\langle S_2\rangle=\frac{4b_{20}-1}2(u^2-v^2)$. Likewise $(\mathrm R7)_0$ and $(\mathrm R8)_0$. | **ACCEPTED** | `radial.py`, `radial8.py` rerun identical (44 s, 155 s). Referee: $(\mathrm R6)_0$ by hand. $G_2=-\mathrm{pp}/2=0$, $\omega I=O(q^3)$ since $I_2=0$, so $S_2=[b^{-2}]_2=(3-2b_{20})u^2-2b_{02}v^2$; then use $b_{02}=3b_{20}-2$ and $R\beta_2=0$. Also my own radial residuals (own $S$, $G$, means) inside `review/ref_rows.py`, used by `review/ref_solve.py`, which gives the same fibres. | — |
| 2 | **$(\mathrm R_{N+1})$ and all higher degrees are vacuous at $P_N$** (§1 item 2). | **ACCEPTED** (short argument) | $\beta_{N-1}$ is existential. At odd degree $R$ is invertible ($\det 225$ on degree 5). At even degree every right side has a factor $q$ and zero mean, since $\mathrm{pp}=\mathrm{pp2}=0$. Solve the existential $\beta$'s upward, constants in $l$. | — |
| 3 | **Strict P6 fibre** (§1 item 3, §2): $I_6=j_4+\frac{j_2}4(8b_{20}^2-12b_{20}+7)$; $c_{30}=\frac{96b_{20}^2-68b_{20}+59}{96}$, $c_{12}=-\frac{96b_{20}^2-188b_{20}+61}{32}$, $c_{21}=c_{03}=-f_3$. Not read: $b_4,f_4,b_5,f_5$. | **ACCEPTED** (exact) | `solve.py` rerun identical (16 s). Referee: rows from my own exporter are identical to the lane's as polynomials in all data (`review/ref_compare.txt`). My solve gives the same formulas and rank 4 of 5 at $(\mathrm R6)_0$ (`review/ref_solve_7.txt`). GS gives the same $c_{30},c_{12},I_6$ (verdicts 7, 8). | — |
| 4 | **Strict P7 fibre** (§1 item 4): $e_{31}=e_{13}=4f_3(b_{20}-1)$, $f_4=-f_3(2b_{20}-1)$; $e_{40},e_{22},e_{04}$ explicit in $(b_{20},j_2,j_4,\mathrm{pp6})$, with pp6 existential. | **ACCEPTED** (exact) | As item 3. $(\mathrm R7)_0$ has rank 6 of 7 with pp6 free, and the formulas are identical. | — |
| 5 | **Strict P8 fibre** (§1 item 5, gauge $f_3=0$): $I_8$; $g_{41}=g_{05}=-f_5$, $g_{23}=-2f_5$; $g_{50},g_{32},g_{14}$ explicit, without $j_6$ or pp8. | **ACCEPTED** (exact) | `solve8.py` rerun identical (155 s). Referee: same formulas. I keep $f_3$ free, so $b_5$ also carries the $f_3$, $f_3^2$ terms of the orbit. | — |
| 6 | **The odd lines are gauge** (§1 item 6). | **ACCEPTED** | Lane: `gauge.py` (first order in $t$, $Y_2$ from the engine), rerun identical. Referee, three ways. (a) The gauge keeps the disk normalisation, constant data and the Boozer form ($\beta\to\beta-It'$), so it maps strict jets to strict jets. It moves $c_{21}$ by $t_1\ne0$. The odd part of each fibre is one-dimensional (rank 4 of 5, 6 of 7), so it is the orbit. (b) `review/ref_gauge.py` takes the symmetric point of my P8 fibre and applies the **exact** rotation $X\circ\mathrm{rot}_{-t}$, $t=t_1q+t_2q^2$. All 15 coefficients of $b_3,b_4,b_5$ and $f_4$ equal the strict fibre at $f_3=-t_1$ and $f_5=-t_2-t_1(32b_{20}^2+36b_{20}-59)/32$, with the $t_1^2$ terms included. (c) In GS, the kernel of the disk map in a general gauge is exactly the rotation at degrees 3 and 5 (`review/ref_gs.txt`). | — |
| 7 | **GS → Boozer disk at orders 3, 4** (§1 item 7): $b_{20}=1-C$, $b_3$, even $b_4$, $I_4$, $I_6$ equal strict P6/P7, with $j_2=i_1/2$, $j_4=i_2/4$, pp4 $=P_2$, pp6 $=P_3$. All odd data vanish. | **ACCEPTED** (exact) | `gs3.py` rerun identical (249 s). I re-derived the kinematic inputs myself. $G=F$ exactly. $\partial(\psi,\vartheta_B)/\partial(R,Z)=RB^2/(G+\iota I)$ exactly, because $\nabla\nu$ lies in span$(\nabla\psi,\nabla\vartheta_B)$; this equals $(F/R)(1+O(\rho^6))$ since $I_2=0$. The binormal component is $Z$. And $2\pi I=\iota\int\Delta^*\psi/R\,dA$ by the divergence theorem. `review/ref_gs.py` (python-flint, numeric pivots) gives the same $\psi_3$, the same $F_3$ (toroidal-flux compatibility), and the same $b_3,b_4,I_4,I_6$. | — |
| 8 | **GS at order 5 = strict P8** (§1 item 8, §1a). | Lane: CLAIM (3 sample points). **Referee: ACCEPTED (exact, symbolic in $i_2,i_3,P_2,P_3,P_4$)** | `review/ref_gs.py` gives $b_5,f_5,I_8$ symbolically in 0.7 s. `review/ref_cmp_gs.py` shows that the referee's and the lane's P6/P7/P8 formulas equal GS term by term ($b_3..b_5$, $f_3..f_5$, $I_6$, $I_8$), in the gauge $f_3=f_5=0$. The reduction to $i_1=1$ is valid **through degree 5**: every strict formula there is invariant under $(j,\mathrm{pp})\to(\lambda j,\lambda^2\mathrm{pp})$ (checked). `gs5f.py` at sample 1 rerun identical (168 s). | — |
| 9 | **M278 OQ3, literal form** (§1 item 9). With non-QS $b_5(l)$, a strict P5 jet whose $b_3$ is off the P6 relations has no strict P6 extension. It has a literal P6 extension. | **ACCEPTED** | `rows_b5fun.py`, `oq3.py` rerun identical. Referee, structural check: $b_5$ enters $X_5$ through $N_5$ and $L_5$. At $n=0$, $W_5$ meets the $m=5$ rows only through $X_1\cdot W_5$ and $RX_1\cdot W_5$, which read $DN_5$ and $DL_5$. So the rows read $b_5'$ only, linearly. $(\mathrm R6)$ reads only $S_2$ and $\beta_4,\beta_2$, so it is the QS $(\mathrm R6)_0$. | — |
| 10 | **§3 mechanism, first half**: $\beta_{m-1}$ enters the $m$-rows only as $R\beta_{m-1}/(m+1)$, and $I_{m+1}$ (odd $m$) only as $-I_{m+1}q^{(m-1)/2}$. Any $n$, any axis. | **ACCEPTED** (short argument) | Checked line by line: $E_1(m+1)\ni-q\beta_{m-1}$, and $X_{\le m}$ read $\beta_{\le m-2}$ only. The computed matrices agree ($m=5..8$, also mine). | — |
| 11 | **§3 lag statement**: strict $P_N$ = (GS truncation through degree $N-3$, mod gauge) × (free $b_{N-2},b_{N-1},f_{N-2},f_{N-1}$). | **"Free" half: ACCEPTED for every $N\ge5$** (referee lemma R1). **"Fixed" half: ACCEPTED (exact) for $N=5..9$** (lane to 8, referee P9). Open beyond. | R1 and R3 below. | For the fixed half: a proof that rows $m$ + $(\mathrm R_{m+1})_0$ is GS at degree $m+1$ for all $m$. |

### Referee's own results

| # | Result | Grade | Evidence |
|---|---|---|---|
| R1 | **Reads lemma.** Take the circle at $n=0$, constant data, $\tau=0$, $k$ constant, $I_2=0$ (forced by the degree-1 pairing). Then the $m$-rows read $b$ and $f$ only through degree $m-2$, and $\beta$ through $m-1$. $(\mathrm R_{m+1})_0$ (with $\mathrm{pp}=\mathrm{pp2}=0$) reads $b$ through $m-3$. Hence strict $P_N$ reads $(b,f)$ only through degree $N-3$, for every $N$. | **ACCEPTED** (short proof below; checked $m\le8$) | Proof below. `review/ref_reads.txt` ($m\le7$, only $I_2=\mathrm{pp}=\beta_1=0$ imposed) and the "reads" lists in `review/ref_solve_8.txt` ($m=8$). |
| R2 | **Constant data are forced** through $m=7$. With $b$ QS, $f_{<m}$ and $\beta$ constant, the $m$-rows read $f_m$ only as $c_{m0}\ni\frac m{m+1}f_m'$. So a periodic $f_m$ is constant, and the brief's "constant data" is no restriction. | **ACCEPTED** (exact, $m\le7$) | `review/ref_induction.txt`, on the lane's X87 rows with $l$-dependent $f_m$. This is M294 verdict 6 carried three orders up. |
| R3 | **Strict P9 = GS through $b_6$.** The $m=8$ rows fix $\beta_7$ (rank 8). $(\mathrm R9)_0$ has rank 8 in $(b_6,f_6,\mathrm{pp8})$, with pp8 free. The odd $b_6$ and $f_6$ are fixed multiples of $f_3,f_5$. In the gauge $f_3=f_5=0$ they vanish, and the even $b_6$ equals GS for **general** $i_1$. | **ACCEPTED** (exact) | `review/ref_solve_8.txt`, `review/ref_gs6.py`, `review/ref_cmp_gs6.txt`. Here $|B|=\sqrt{F^2+\iota^2|\nabla\psi|^2}/R$ adds $(-i_1^2/24-P_2/6)q^3$ to $b_6$. This term is not invariant under the GS scaling, and the strict side reproduces it exactly. Only one engine (mine) has rows at $m=8$, so the independence here is GS against the disk equations. |
| R4 | **Strict = two orders up.** On this fibre, strict $P_N$ is the image of literal $P_{N+2}$ in $P_N$ data, for every $N$. The image of literal $P_{N+4}$ (= the image of strict $P_{N+2}$) is the set of GS truncations, for $N\le7$. | **ACCEPTED** (short argument; second clause exact for $N\le7$) | By verdict 10, the $(\beta_{m-1},I_{m+1})$ matrix of the $m$-rows is numeric, $R/(m+1)$ plus an $I$ column of nonzero mean. It has full rank $m$ for every $m$. So any strict $P_N$ jet extends through rows $m=N,N+1$. $(\mathrm R_{N-1})_0,(\mathrm R_N)_0$ are exactly the radial equations of literal $P_{N+2}$ beyond $P_N$. The second clause is R3 with the lane's fibres. |

**Proof of R1.** On constant data with $\tau=0$, $W_j=(kT_j,0,-kN_j)+\sum_{k'\ge1}\omega_{2k'}RX_{j-2k'}$ in
$(N,L,T)$. So in a pairing $X_i\cdot W_j$ or $RX_i\cdot W_j$ of total degree $d$:
- the components of $X_i$ meet those of $X_j$ either as $N\cdot T$ or $T\cdot N$ (the first term),
- or in any combination through $\omega_{2k'}R$, which costs degree $2k'\ge2$; then both indices are $\le d-3$.

Now $T_1=0$, and $T_2=-X_1\cdot W_1/2=0$. So in $N_i T_j$ and $T_iN_j$ the $N$ index is at most $d-3$.

At $d=m$ (Euler$_m$, which gives $T_m$), $N$ and $L$ appear through degree $m-3$. So $T_m$ reads $(N,L)$ through $m-3$,
$T_{<m}$, and $S$ through $m-3$.

At $d=m+1$ (the rows $[\text{angular}_{m+1}-R\,\text{Euler}_{m+1}/(m+1)]/q$), $N$ and $L$ appear through $m-2$, and
$T$ through $m$. The sources there are $[SI]_{m+1}$ and $q[S\beta]_{m-1}$. The first reads $S_{\le m-3}$, which needs
$I_2=0$; the second reads $S_{\le m-2}$.

Finally, $N_j$ and $L_j$ read $b_{\le j}$, $L_j$ reads $f_j$, and $T_j$ reads $b_{\le j-3}$ by induction. So the rows
read $(b,f)$ through degree $m-2$. In $(\mathrm R_{m+1})_0$ the source is
$\sum_{k\ge2}\mathrm{pp}_{2k}q^k(S-\langle S\rangle)_{m+1-2k}$, which reads $b$ through $m-3$. $\square$

Combined with GS, R1 gives "strictly larger" for every $N\ge5$. Fix the rest of a jet. GS's $(b_{N-2},f_{N-2})$
($N$ numbers) then depends only on the profile coefficients that the $P_N$ jet does not carry, and on at most one gauge
parameter. The jet carries $j_{2k}$ for $2k\le N-2$ (rows) and $\mathrm{pp}_{2k}$ for $2k\le N-1$ (radial
equations). So at most one $\iota$ coefficient and one $p_\psi$ coefficient of $\psi_{N-1}$ are missing, which is at
most 3 parameters. The strict fibre leaves all $N$ numbers free.

## Errors and overstatements

No mathematical error found. All transcripts reproduce, and all scratch hashes in `result.md` §7 match.

- `result.md` l. 5–6, 13, 34, 37–50, 90: "order 5 … CLAIM (sample points)". This is superseded. The identity is exact
  and symbolic (verdict 8). The lane graded it correctly with what it had.
- `result.md` l. 15: "So at every fixed order the strict fibre is strictly larger". When written, this was a pattern
  for $N=5..8$, and §4 itself says the general-$N$ statement is not proved. It is now true for every $N\ge5$ (R1). The
  "converges" part of the same paragraph is exact only for $N\le9$.
- `result.md` l. 42 (§1a): "$f_4$ is fixed by toroidal-flux compatibility". This $f_4$ is the $q^4$ coefficient of
  $FF_\psi$ (the `f` list of `gs5f.py`), not the binormal $f_4$ of the jet. Name it differently (e.g. $F_4$).
- `result.md` §1a, l. 39–40: "$i_1=1$ loses nothing". This is true for the disk data through degree 5, because
  $F=1+O(\rho^6)$ and $|\nabla\Psi_p|^2=O(\rho^6)$. It is **false from degree 6 on**: $b_6$ has the non-invariant term
  $(-i_1^2/24-P_2/6)q^3$. Anyone extending `gs5f.py` must keep $i_1$, or add the correction as `review/ref_cmp_gs6.py`
  does.
- `result.md` l. 11 ("the Boozer-disk image of an axisymmetric Grad–Shafranov equilibrium"): this means the formal
  Taylor solution of GS. Realization by an actual equilibrium is not discussed (open question 4). The "strictly
  larger" conclusion does not need it.
- `result.md` §5, l. 122: "Sample 2 … status in NOTES.md" is stale. §1a reports PASS, and the transcript agrees.

## Relation to the graph

No fact in the graph is contradicted. Neither M294's nor M278's results are merged yet (`swarm/sw facts search M294`:
0). M309 builds on M294's proposed items 1–3 (`swarm/M294/REVIEW.md`, "Relation to the graph"), on M278 §1 (the strict
notion), and on `b29712d1` (disk conventions). For the main goal nothing changes: exact fields are rigid (`9bf982ee`).
The circular zero-transform vacuum examples of `365e972e`, item 6, live on the guard locus $j_2=0$. Vacuum forces
$j_2=0$ on the circle fibre, because $2I_4=j_2(k^{-2}+k^2(1+\sigma^2))$ (M294 verdict 6). They have no continuous symmetry, and M309 says nothing about them.

**Proposed new fact** (merge after M294's items 1–3 and M278's strict notion; ACCEPTED as graded):

*Strict jets at zero transform on a circle converge to Grad–Shafranov with a lag of two orders.*
- **Setting.** `b29712d1` disk at $n=w_0/g=0$ about a closed axis with $k>0$, which is then a circle with $k=1$ and
  $\sigma=0$ (M294 Theorem A and the strict P5 fibre). $j_2\ne0$. $b$ QS. Strict $P_N$ = literal $P_N$ + solvability
  of every radial equation whose right side reads only the jet's data (M278 §1). Data along the axis are constant: this
  is assumed, and forced through $m=7$ (R2).
- **Statement.**
  - (a) For every $N\ge5$, the strict $P_N$ conditions read $(b,f)$ only through degree $N-3$. So
    $b_{N-2},b_{N-1},f_{N-2},f_{N-1}$ are free, and strict $P_N$ is strictly larger than the set of $P_N$ truncations
    of formal GS solutions with $\iota(0)=0\ne\iota'(0)$.
  - (b) For $N=5,\dots,9$: on a strict $P_N$ jet, $(b,f)$ through degree $N-3$ and $I$ through $I_{N-1}$ equal the
    Boozer-disk image of the formal GS solution. This holds up to $\vartheta_B\to\vartheta_B+t(\psi)$, with
    $j_{2k}=i_k/2^k$ and $\mathrm{pp}_{2k}=P_k$. The formulas for P6 and P7 are in `swarm/M309/result.md` §2; those for
    P8 and P9 are in `solve8.txt` and `review/ref_solve_8.txt`.
  - (c) In the gauge $c_{03}=0$ (equivalently $f_3=0$, and $f_5=0$ one order up), every up-down odd coefficient
    vanishes through degree 6. The odd freedom is exactly the gauge orbit.
  - (d) Strict $P_N$ is the image of literal $P_{N+2}$ for every $N$. The image of literal $P_{N+4}$ is the set of GS
    truncations, for $N\le7$.
- **Grade.** Exact. (a) and (d) are short proofs (`swarm/M309/REVIEW.md` R1, R4). (b) and (c) are two derivations
  that agree term by term: the disk equations, with the X87 engine and the referee's exporter identical through
  $m=7$, and GS on the Boozer disk (lane `gs3.py`, referee `review/ref_gs.py`, `review/ref_gs6.py`).
- **Answers** M294 REVIEW open question 1 and, at $n=0$ on the circle, M278 REVIEW open question 3. Strict is
  "truncation of an MHS jet **two** orders higher", not one. It equals "truncation of an equilibrium" only in the
  inverse limit.
- **Files.** `swarm/M309/result.md`, `radial*.py`, `rows*.py`, `solve*.py`, `gauge.py`, `gs3.py` and their `.txt`.
  The referee files must be committed if they are cited.

## Open questions

1. **The fixed half for every $m$.** On constant data at $n=0$, after eliminating $\beta_{m-1}$, are the rows $m$ +
   $(\mathrm R_{m+1})_0$ exactly the Boozer-disk image of GS at degree $m+1$? A proof would derive GS from the X162
   disk system on axisymmetric data. R1 already explains why only $b_{m-2},f_{m-2}$ can be fixed.
2. **$n\ne0$ and non-circular axes.** Is the lag also two? There, $R\beta$ becomes $(D+nR)\beta$, and transported
   pairs appear (`b29712d1` §2). The reads lemma uses $T_2=0$ and the $n=0$ form of $W$.
3. **The guard locus $j_2=0$** ($\iota'(0)=0$, vacuum included). Every $(\mathrm R)_0$ loses its $\beta$ pivot, and
   `365e972e` item 6 has non-symmetric circular examples there. What is the strict fibre?
4. **Realization.** Is every formal GS solution with $\iota(0)=0\ne\iota'(0)$ and analytic profiles the Taylor series
   of an actual axisymmetric equilibrium near its axis? Here $p'(\Psi_p)\propto\sqrt{\Psi_p}$. In the $\psi$-form the
   equation degenerates at the axis (coefficient $\iota^2$), so neither standard elliptic theory nor
   Cauchy–Kovalevskaya applies directly. A Fuchsian-type argument may work, since the indicial factor
   $(j^2-m^2)/4+j-1$ never vanishes. This matters only if "truncations of equilibria" is to mean actual equilibria.

## What it answers

- **The brief's question.** Strict P6 fixes $b_3$ to GS's value, mod the gauge $t_1$ (whose parameter is $f_3$). It
  also fixes $I_6$, and $\beta_4$ up to its mean. It leaves $b_4,f_4,b_5,f_5$ free. So it is larger than the GS truncations. P7, P8 and P9 continue the pattern exactly.
  The brief writer's odd line is the gauge $t_1$. The orchestrator's question is settled: the lane derived the
  condition (and it is the guessed one), and the line is gauge.
- **M294 OQ1** ("does up-down symmetry follow?"): yes, mod gauge, order by order, once the strict conditions two
  orders up are imposed.
- **M278 OQ3** at $n=0$ on the circle: the strict notion is the truncation of literal jets two orders up (R4). It
  is not the truncation of strict jets one order up, nor of equilibria. Non-QS $b_5$ changes nothing (verdict 9).
- **Premise.** The brief asked the right question for this side line, and its claims ("(R7) vacuous at P6", the
  form of $(\mathrm R6)_0$) were right. As the brief says, it does not touch the round aim R25 or the main goal. Its
  value is in how M278 Theorem 1 should be read: at fixed order the jet classification describes jets, not
  equilibria (R1). At $w_0=0$ the classification ("axisymmetric") is unaffected.

## Tools and techniques

- **`review/ref_gs.py` / `ref_gs6.py`**: GS on the Boozer disk with python-flint, degree by degree. After
  $F_2=-i_1^2-P_2$ and $i_1=1$ every pivot is numeric. It is exact and symbolic in all profiles in under 1 s through
  shape degree 6. The lane's sympy route took 50 min at order 5 and did not finish. It is reusable for any
  axisymmetric comparison. From degree 6 on, $|B|$ and the Jacobian need the $\iota^2|\nabla\psi|^2$, $F$ and
  $\iota I$ terms, and the GS scaling no longer holds.
- **`review/ref_rows.py`**: a second, small exporter on the constant-data circle at $n=0$. It is written from X162 §1
  with $W\cdot W-\omega\,W\cdot RX$ and $\det(X_u,X_v,W)$ in place of X87's forms. It takes 1 s through $m=8$ and is
  identical to X87 through $m=7$.
- **The reads lemma (R1)**: a pairing count that explains the lag mechanically. It should carry over to other
  constant-coefficient strata.

## Important

1. **Upgrade item 8 from CLAIM to exact.** GS at order 5 equals strict P8 symbolically in all profiles (verdict 8).
   Add P9 (R3).
2. **"Strictly larger at every order" is now proved** for every $N\ge5$ on this fibre (R1), not only seen for
   $N\le8$.
3. Nothing in the graph is wrong. The merge of M309 should follow the merge of M294's items 1–3.

## Next steps

1. **(Small, about an hour.)** Push `ref_rows.py`/`ref_gs6.py` to $N=10$–12. GS then needs the full $|B|$ and
   Jacobian at degree $\ge6$ ($\iota I$, $\iota^2|\nabla\psi|^2$, $F$). This strengthens the fixed half cheaply.
2. **(About a day.)** Prove open question 1 by reducing the X162 disk system on axisymmetric data to GS plus the
   Boozer map.
3. **(Small lane.)** The $j_2=0$ fibre (open question 3). It is the only place at $n=0$ where non-symmetric jets are
   known to exist.
4. I do not recommend more work on the $n=0$ circle beyond these. The user's question is answered.

## Referee files (`swarm/M309/review/`, not committed)

- `rerun/run_chain.sh`: the lane's scripts on copies, with paths redirected to `scratch/M309_ref/`. Logs and times
  are in `rerun/logs/`; all transcripts are identical up to timing lines, and all scratch hashes equal `result.md` §7.
  Lane rerun times: radial 44 s, rows 2 s, solve 16 s, gauge 1 s, gs3 249 s, radial8 155 s, rows8 5 s, solve8
  155 s, gs5f (sample 1) 168 s, rows_b5fun 2 s, oq3 9 s.
- `run_ref.sh`: the referee chain, run after `rerun/run_chain.sh`, all steps through `SW_CORES=6-7 swarm/sw run M309`.
  Its times are in `times_ref.log`: exporter 1 s, compare 145 s, solve 30 s / 98 s, GS under 1 s, comparisons
  1–3 s, gauge 207 s, induction 131 s, reads under 1 s.
  - `ref_rows.py` (exporter) → `myrows_{7,8}.json`.
  - `ref_compare.py` (rows equal X87's) → `ref_compare.txt`.
  - `ref_solve.py` (fibres) → `ref_solve_{7,8}.txt`.
  - `ref_gs.py`, `ref_gs6.py` (GS) → `ref_gs.txt`, `ref_gs6.txt`.
  - `ref_cmp_gs.py`, `ref_cmp_gs6.py` (strict = GS) → `ref_cmp_gs.txt`, `ref_cmp_gs6.txt`.
  - `ref_gauge.py` (exact orbit) → `ref_gauge.txt`.
  - `ref_induction.py` (R2) → `ref_induction.txt`.
  - `ref_reads.py` (R1) → `ref_reads.txt`.
