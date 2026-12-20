# M294 review: zero transform forces a circle, for jets

Referee of lane M294, 20 Dec 2026 (Claude Opus 5.5, cores 14–15). I read the brief, `BRIEF_NOTES.md`, `result.md`,
`NOTES.md` and every script that `result.md` cites. I reran `run_all.sh` on copies. I rebuilt the decisive rows in a
second implementation (X87's exporter geometry, with my own sources and axis ring) and redid the decisive reductions
with my own code. My scripts and logs are in `swarm/M294/review/` (not committed).

**In one paragraph.** The lane's main theorem holds. At zero axis transform ($n=w_0/g=0$), the terminal rows of shape
degree 2 and 3 *are* X156's energy equation and its two moment equations, exactly, with explicit jet constants. The
ACCEPTED periodic rigidity `68049543` therefore applies to a **literal third-order (P4) jet**: a closed axis with
$k>0$ is a circle, $I_2=0$, and the tilt $\sigma$ is constant. I confirm the rows in a second implementation:
X87's `Geometry` gives the same nine terminal coefficients as polynomials in all free data. I confirm the identities
with a third reduction, after the lane's $h$-chart and pseudo-division: two charts of $\{E'=0\}$ that solve for $y'$
and for $x'$. Together with M278 §3.2 this settles the $w_0=0$ line of M278 Theorem 1 for jets. I can now also accept
M278 §3.2, which its referee had accepted only in outline. The strict circle fibre at $n=0$ is smaller than M278
Theorem 1(a) says: if $j_2\ne0$ the leading section is round. Grad–Shafranov confirms this, including the
$p_\psi$ coefficient $\mathrm{pp4}$. My own extension of the Grad–Shafranov check shows something more: at
$\iota(0)=0\ne\iota'(0)$ the axisymmetric expansion has no free shape data at all through degree 5.

## Verdicts

| # | Result (hypotheses, scope) | Grade | Evidence | Missing for the next grade |
|---|---|---|---|---|
| 1 | **The strict notion at $n=0$** (§1). In `b29712d1`'s disk at $n=0$, the radial equation $(D+\omega R)\beta=p_\psi(S-\langle S\rangle)$ reads, degree by degree, $D\beta_1=-2\,\mathrm{pp}\,u$; $D\beta_2=0$ (at pp $=0$); $D\beta_3=-q(j_2R\beta_1+2\,\mathrm{pp2}\,u)$; $D\beta_4=q[\mathrm{pp2}(S_2-\langle S_2\rangle)-j_2R\beta_2]$; $D\beta_5=q[\mathrm{pp2}\,S_3-2\,\mathrm{pp4}\,qu-j_2R\beta_3-j_4qR\beta_1]$. On a closed axis, once degrees 1–3 hold, every right side is $l$-independent, so it is solvable iff it vanishes. Strict $:=$ P5 + (R4)$_0$ + (R5$_0$)$_0$. Both are conditions on P5 data (with $\exists\,\mathrm{pp4},j_4$ in (R5$_0$)$_0$). | **ACCEPTED** (proof) | `radial0.txt` (rerun identical, 5 s). Referee: an independent sympy derivation (`review/circle_mine.py` §1), with $H$ from $H_\psi=-p_\psi H\langle b^{-2}\rangle+\omega_\psi I$ and the means of monomials integrated exactly. All five degrees agree. It is the literal reading of M278's "(R4): the degree-4 radial equation is solvable" at $n=0$. | — |
| 2 | **Theorem A.** Take a literal P4 jet at $n=0$ about a closed axis with $k>0$ everywhere: $X$ through degree 3, $b$ through degree 3 independent of $l$, $\beta$ through degree 2 with the radial equation through degree 2, the degree-1 pairing, and the rows $c_{20},c_{21},c_{31},c_{32}$. The gauges $c_{03}$ and $\langle\beta_2\rangle$ are free, and embeddedness is not used. Then $k$ is constant and $\tau=I_2=0$: the axis is a circle, and $\sigma$ is constant. | **ACCEPTED** | Proof §2, checked line by line. (i) pp $=0$ and constant $\beta_1,\beta_2$ (verdict 1). (ii) $c_{21}=\tfrac43E'-\tfrac13\beta_{1,u}$ and periodicity give $E'=0$. (iii) $c_{20}=\tfrac{2k}3(f_2'-xf_2)+\dots$ gives $f_2'$; after elimination $c_{31},c_{32}$ contain no $f_2$, and they never contain $f_3$. (iv) Where $E'=0$: $c_{32}=-M_1$ and $c_{31}=-2M_2$, which are equations (1) of `68049543` with constant coefficients. (v) The periodic clause, then closure via the Darboux vector. Rows: lane `free0.txt`, and referee `review/x87_n0.py` (X87 `Geometry`: E1–E4, determinant with $X_l$ in the last slot, own $n=0$ sources). They agree as polynomials in all free data: `review/compare_free0_4.txt`, nine coefficients, $\beta$ constant and $\beta$ functions of $l$, 5 s each. Identities: lane `theorem1.txt` ($h$-chart) and `cert1.txt` (pseudo-division), both rerun identical. Referee `review/moments_chart.txt` (1 s), with two derivations that build $E'=0$ in: $y'=-x(x'+k^2/4)/y$ and $x'=-yy'/x-k^2/4$, plus the flat case. | — |
| 3 | **Orders read.** Theorem A uses exactly the data in item 2; no P5 row, $\beta_3$, (R4) or (R5$_0$). After eliminating $f_2$, $c_{31},c_{32}$ read $(\log k)^{(4)}$, $\tau'''$, $\sigma$, $b_2$, $I_2,I_4,j_2,\beta_1,\beta_2$. QS of $b_3$ is used. | **ACCEPTED** | My reduced rows read $x_0..x_3$, $t_0..t_3$ (`review/moments_chart.txt`). The $b_3$-dependence (`free0_b3fun.txt`) is rerun identical; I did not analyse it further. | — |
| 4 | **Constants are X156's** (§2, "Agreement"). $p=(0,\tfrac{j_2}4,0,\tfrac{3j_2}4)$ follows from $\Psi-\Psi_0=gj_2q^2/4$. Also $\lambda=2I_2$, $C=\lambda-\gamma/2$ with $\gamma=W\lambda=-\beta_{1,v}$, and $\alpha$ is the core value of $V^2\lambda/8$. | **ACCEPTED** for $p,\lambda,C$; CLAIM for $\alpha,\beta$ as $V^2\lambda/8$, $ZV\lambda/8$ | By hand: $\lambda=[I(\partial_l\beta-G_\psi)+G(I_\psi-R\beta)]/(G+\omega I)$ gives $\lambda=2I_2-R\beta_1+O(r^2)$, and $W=\partial_u-\sigma\partial_v$ on linear forms gives $W\lambda=-\beta_{1,v}$. For $\alpha$ I get $\partial_v^2\lambda_2/8=I_4+\beta_{2d}/2$. The term $\beta_{1,v}b_{02}/4$ (a frame correction) I did not derive. Theorem A does not need any of this (`68049543` allows arbitrary constants). It is the cross-check independent from the equations on: two derivations (disk rows and X156's field-line calculus) give the same system. | Derive the frame terms of $\alpha,\beta$. |
| 5 | **Engine validation against X162** (§2). `freen.py` (symbolic $n$) mapped into X162's ring equals X162's `cartesian.py` on all nine coefficients, free axis; its $n=0$ restriction is `free0`. | ACCEPTED as stated; **scope note** | Rerun identical (12 s, 2 s). The comparison substitutes X162's *solved* $f_m$ and *particular* $\beta$, so it does not test the rows' dependence on free $f_m$, nor on $\beta$ off the particular branch. Example: the particular $\beta_1=-2\,\mathrm{pp}\,v/n$ has no $u$-part, so the $\beta_{1,u}$ coefficient of $c_{21}$ is not tested. My X87 comparison (verdict 2) covers all free data. | — |
| 6 | **Task 2 (a): circle fibre at $w_0=0$**, M278 §3.2. Induction: $c_0^{(m)}=\frac{mk}{m+1}f_m'+$const; $c_{i\ge1}^{(m)}$ are free of $f_m$; so everything is constant. Constants: $I_2=\mathrm{pp}=\mathrm{pp2}=0$, $\beta_1=0$, $\beta_{2c}=-j_2k^2\sigma$, $\beta_{2d}=j_2(k^4\sigma^2-k^4+1)/(2k^2)$, $2I_4=j_2(k^{-2}+k^2(1+\sigma^2))$, $\beta_3$ solved (det $9/625$). Free: $k,\sigma,j_2$, $b$ through 4, $f_2,f_3,f_4$. | **ACCEPTED** (exact; induction and constants) | Lane: `circle_fibre.txt` and `vs_circle0.txt` (= `circle0.py` on all nine), both rerun identical. Referee: `review/circle_mine.txt` on my X87-geometry rows, own solve. Same induction, same constants, same $\beta_3$ term by term. Note: `free0.py` and `circle0.py` are two retypings of X162's `raw()`. My engine is the one of a different lineage (X85 referee → X87). | — |
| 7 | **Task 2 (b): ambient check.** M278's own map $X_1..X_4$ with M278's constants satisfies $J=S$, $\lvert B\rvert=b$, $B\cdot X_l=G$ (through 3), $B\cdot X_\theta=I_4q^2$ (through 4), $\beta_1=0$, M278's $\beta_2$, $\operatorname{div}B=0$ and $(\operatorname{curl}B)\times B=O(5)$ through degree 2. | **ACCEPTED** (sufficiency, shape degree $\le3$) | `amb0.txt`, rerun identical (410 s). It does not reach $\beta_3$ or the $m=4$ rows (the lane says so). | — |
| 8 | **Task 2 (c): Grad–Shafranov** with $\iota(0)=0$. pp $=$ pp2 $=0$. If $\iota'(0)\ne0$, then $\psi_2$ is round and $\psi_3=C\rho^2a$ with $C=\mathrm{pp4}/(2\iota_1^2)-1/16$. The Boozer disk then gives $k=1$, $\sigma=0$, $b_{20}=1-C$, $b_{11}=0$, $b_{02}=1-3C$, $f_2=0$, $I_4=j_2$. | **ACCEPTED** (exact) | `gs0.txt`, rerun identical (8 s). The lane's caveat (leading-order Boozer angle) is harmless at these orders. $\varphi_B-\varphi=\nu=O(\rho^4)$ only moves points along $T$. The Boozer Jacobian condition $\partial(\psi,\theta_B)/\partial(a,c)=F/R$ holds up to $R\,B_{\rm pol}\cdot\nabla\nu=O(\rho^6)$. So the quadratic disk map is exact. Independently: `review/gs_free.txt` gives the same $\psi_3$. | — |
| 9 | **Strict circle fibre at $n=0$** (§4). Either $j_2=0$, or $k=1$, $\sigma=0$, $f_2=b_{11}=0$, $3b_{20}-b_{02}=2$ and $\mathrm{pp4}=-j_2^2(16b_{20}-17)/2$. | **ACCEPTED** (exact) | Lane `circle_fibre.txt`. Referee `review/circle_mine.txt` §4, own rows, own radial equation. GS (verdict 8) satisfies every relation, $\mathrm{pp4}=j_2^2(1+16C)/2$ included (also checked in `circle_mine.txt`). | — |
| 10 | **Consequence.** Every P5 jet at $w_0=0$ about a closed axis with $k>0$, literal or strict, is axisymmetric through order four. The $w_0=0$ line of M278 Theorem 1 holds for jets. | **ACCEPTED** | Verdicts 2 and 6. | — |
| 11 | **Correction to M278 Theorem 1(a).** At $w_0=0$, "$k,\sigma,f_2,b$ free" holds for literal jets. For strict jets it holds only if $j_2=0$ (verdict 9). | **ACCEPTED** | Verdict 9. The classification (axisymmetric) is unchanged. | — |
| 12 | §5: at $n=0$ the $f_m$ pivot moves from $c_1^{(m)}$ to $c_0^{(m)}$. $c_{21}$ is the energy equation; $c_{31}$, $c_{32}$ (with $c_{20}$) are the moments. | **ACCEPTED** for the exact part; heuristic for "the reason why zero transform is more rigid" | X162 (4) at $n=0$: the free term contributes $\frac{mk}{m+1}(f'-xf)u^{m-1}$ only. Confirmed by the rows. | — |

Reruns. `review/rerun_all.sh` reran every command of `run_all.sh` on copies, with tables in `scratch/M294_ref/`.
All thirteen transcripts are identical to the committed `.txt`, and the four row tables have the hashes in
`result.md` §9. Times (`review/rerun/times.log`): `free0` 5–10 s, `freen` 53 s, `theorem1` 9 s, `cert1` 1 s,
`xcheck_x162` 12 s, `gs0` 8 s, `amb0` 410 s, the rest below 10 s. Every cited file is in git (`git ls-files`).

## Errors and overstatements

- `result.md` l. 259–261 (§6) says "A pure ideal-membership certificate … was not computed", and l. 287–288 (§8
  item 4) proposes it. Both are stale: `cert1.py` computes it, it is in `run_all.sh`, and l. 12 cites it.
  - What `cert1` shows: $(2x)^aF$ and $(2y)^bF$ lie in $(E',E'',E''')$, and $F=0$ on $\{x=y=0\}$.
  - The conclusion "$F=0$ wherever $E'\equiv0$" still uses a chart and continuity: $\{x\ne0\}\cup\{y\ne0\}\cup
    \operatorname{int}\{r=0\}$ is dense. That is correct. Only the chart that solves for $h$ is gone.
- `xcheck_x162.py` l. 10 says "Agreement for symbolic n != 0 … means my rows are right as polynomials, hence also at
  n = 0". This is overstated. The agreement is on the slice $f_m=$ X162's solved $f_m$, $\beta=$ particular $\beta$
  (verdict 5). It does not test the coefficients of free $f_m$ and free $\beta$ that the $n=0$ argument uses. The
  conclusion is true: the referee's comparison covers all free data.
- `result.md` l. 172 and §3 (a) say "shares no code with `circle0.py`". That is literally true, but `free0.py` and
  `circle0.py` both retype the body of X162's `cartesian.raw()`: the same functions, pivots and order. As a "second
  engine" for M278 verdict 11, it is a second transcription of one recurrence. The X87-lineage engine of this review
  supplies the missing independence of implementation.
- The brief ("Theorem 1 then rests only on (K)") is not repeated in `result.md`, but it is not quite right. M278
  verdict 14 also lists the transfers not rerun: X85 constant curvature with a cubic pair and shear, and X158 Lemma L
  ratios $-2/3,-7/16$ and §5 with $H$. After M294, M278 Theorem 1 rests on (K) and those transfers.

## Relation to the graph

No accepted fact is contradicted. M278's results are not yet merged, so items 2 and 4 below amend M278's proposed
graph text (`swarm/M278/REVIEW.md`, "Relation to the graph", items 3 and 7).

1. **New, proved (exact). ACCEPTED.** *Zero transform forces a circle for third-order QS jets.*
   - **Setting.** `b29712d1`'s real disk conventions: unit axial strength, $b=1+u+O_2$, $l$ the arclength,
     $\omega=n+j_2q+\dots$, $n=w_0/g=0$. A closed axis with $k>0$ everywhere (embeddedness not used). A literal P4
     jet:
     - $X$ through degree 3, $b$ through degree 3 independent of $l$;
     - $\beta$ through degree 2 with the radial equation (X162 (1)) through degree 2;
     - the degree-1 pairing and the terminal rows $c_{20},c_{21},c_{31},c_{32}$.

     Any profiles $j_2,I_2,I_4,\mathrm{pp2}$; the gauges $c_{03}$ and $\langle\beta_2\rangle$ are free.
   - **Statement.**
     - $p_\psi(0)=0$, and $\beta_1,\beta_2$ are constant.
     - $c_{21}=\frac43E'-\frac13\beta_{1,u}$ with $E=(\log k)'^2+(\tau-I_2)^2+k^2/4$, so $E$ is constant.
     - After $f_2'$ is eliminated by $c_{20}$, the rows $c_{32},c_{31}$ are, up to the factors $-1,-2$, the two
       equations of `68049543`. Here $w=k^2$, $x=(\log k)'$, $y=\tau-I_2$, $m=-\sigma$, $\lambda=2I_2$,
       $C=2I_2+\beta_{1,v}/2$, $g=2E^2-\lambda^2E/2$, $p=(0,j_2/4,0,3j_2/4)$,
       $\alpha=(\beta_{1,v}b_{02}+2\beta_{2d}+4I_4)/4$ and $\beta=(3\beta_{1,v}b_{11}-8\beta_{1,u}+12\beta_{2c})/24$.
     - Hence $k$ is constant and $\tau=I_2$. Closure gives $\tau=I_2=0$: the axis is a circle and $\sigma$ is
       constant.
   - **Evidence.**
     - Rows: two implementations agree as polynomials in all free data: `swarm/M294/free0.py` and the referee's
       X87-geometry engine (`swarm/M294/review/x87_n0.py`, `review/compare_free0_4.txt`).
     - The identities are checked three ways: `theorem1.txt`, `cert1.txt` and `review/moments_chart.txt`.
     - The same system arises from X156's field-line calculus (`fa7660ff`), with the same $p_i$, $\lambda$ and $C$.
   - **Uses:** `68049543` (periodic clause), `b29712d1`.
   - **Files:** `swarm/M294/result.md` §2; `free0.py`, `theorem1.py`, `cert1.py` and their `.txt`. The referee
     files must be committed if they are cited.
   - **Note to `365e972e`, item 5.** The zero-transform clause also holds for jets, at literal P4. This answers M278
     REVIEW open question 2 and the gap in M278 §6.
2. **Upgrade (M278 proposed text, item 3, $w_0=0$).** *Over a circular axis at $w_0=0$, every literal P5 jet is
   axisymmetric through order four, with $I_2=\mathrm{pp}=\mathrm{pp2}=0$, $\beta_1=0$,
   $2I_4=j_2(k^{-2}+k^2(1+\sigma^2))$, and $\beta_2,\beta_3$ solved.* **ACCEPTED** (exact).
   - Rows from three transcriptions: `swarm/M278/circle0.py`, `swarm/M294/free0.py`, and the X87-geometry engine.
   - Constants re-solved independently: `swarm/M294/circle_fibre.txt`, `review/circle_mine.txt`.
   - Ambient sufficiency through shape degree 3: `swarm/M294/amb0.txt`.
   - Grad–Shafranov at the round point: `swarm/M294/gs0.txt`.
3. **New, proved (exact). ACCEPTED.** *The strict notion at zero transform and its circle fibre.*
   - **Definition.** At $n=0$, (R4)$_0$ reads $j_2R\beta_2=\mathrm{pp2}(S_2-\langle S_2\rangle)$. (R5$_0$)$_0$ reads
     $\mathrm{pp2}\,S_3-j_2R\beta_3\in q\cdot\mathrm{span}\{u,R\beta_1\}$. Both are conditions on P5 data, and both
     hold for the truncation of every smooth equilibrium.
   - **Fibre.** On the circle fibre of item 2, a strict jet has either $j_2=0$, or $k=1$, $\sigma=0$,
     $f_2=b_{11}=0$, $3b_{20}-b_{02}=2$ and $\mathrm{pp4}=-j_2^2(16b_{20}-17)/2$.
   - **Grad–Shafranov.** At $\iota(0)=0\ne\iota'(0)$ an axisymmetric equilibrium has round leading surfaces and
     Shafranov shift $C$, with $b_{20}=1-C$, $b_{02}=1-3C$, $b_{11}=f_2=0$ and $\mathrm{pp4}=j_2^2(1+16C)/2$. That is
     a point of this fibre.
   - **Files:** `swarm/M294/result.md` §§1, 4; `radial0.txt`, `circle_fibre.txt`, `gs0.txt`.
4. **Correction to M278 Theorem 1(a)** (proposed text, item 7). In the $w_0=0$ clause, "$b$ through 4, $k$, $\sigma$,
   $j_2$ and $f_2,f_3,f_4$ are free" holds for literal jets. For strict jets with $j_2\ne0$ the section is round, as
   in item 3. The stratum table's $w_0=0$ row now cites item 1 (jets) instead of `365e972e` (fields). Theorem 1
   remains conditional on (K) and on the transfers listed in M278 verdict 14.
5. **New evidence for `fa7660ff`.** At $n=0$ the moment system is reproduced, as an exact identity, from the disk
   rows of `b29712d1` with jet constants. This is a second derivation of X156's two moments and energy equation, at
   the jet level and with explicit constants.

## Open questions

1. **Does the strict hierarchy at $n=0$ converge to Grad–Shafranov?** The strict P5 circle fibre with $j_2\ne0$
   still has $b_3$ (4 coefficients), $b_4$ (5), $f_3,f_4$ and $C$ free.
   - Grad–Shafranov at $\iota(0)=0\ne\iota'(0)$ has no free shape data. $\psi_3,\psi_4,\psi_5$ are fixed by the
     profiles and are up-down symmetric (`review/gs_free.txt`, below).
   - So the truncations of actual axisymmetric equilibria form a smaller set, which is up-down symmetric.
   - A sign that the hierarchy goes there: under $Z\to-Z$ ($v\to-v$, $L\to-L$) the odd P5 quantities of order at most
     two are exactly $f_2$ and $b_{11}$. (R5$_0$)$_0$ forces exactly these to vanish, together with one profile
     relation, $3b_{20}-b_{02}=2$. The odd quantities one order up are $b_{21}$, $b_{03}$, $f_3$ and $e_{31}$,
     $e_{13}$, $f_4$.
   - Which P6 conditions ((R6)$_0$, (R7$_0$)$_0$ and the five rows $c_{5i}$ on constant data) cut $b_3$, $f_3$ down
     to it?

   This is M278 open question 3 in a case where everything is constant and computable.
2. **Small $w_0$.** At $n\ne0$ the pivot of $f_m$ is $\propto n$, and P4 admits moving closed families (M277). Do
   closed non-circular P4 axes exist for arbitrarily small $|w_0|$, and how do they degenerate as $n\to0$? Theorem A
   says the limit is a circle.
3. **QS of $b_3$.** Does Theorem A survive if $b_3$ may depend on $l$ (`free0_b3fun.txt`)? This is the jet analogue
   of $E=o(r^2)$ at $w_0=0$. It is not needed for the problem.

## What it answers

- **Task 1.** Answered, and more strongly than asked. The brief asked for strict P5. The proof uses literal P4 and
  lists exactly what it reads. The brief's feared failure point did not occur: translating X156's frame calculus
  into jet statements, for example (3) differentiated before restriction. The translation is not needed, because
  the rows *are* the moment equations.
- **Task 2.** Answered. The induction and the constants are confirmed in second engines. The independent engine of
  this review comes from a different code lineage. M278 verdict 11 can now be upgraded.
- **Premise.** The brief asked what M278 Theorem 1 needed: the jet form of X166 §5. It also asked the lane to define
  the strict notion at $n=0$, which the lane did in the natural way (verdict 1).
- **For the main goal** nothing changes. Exact fields are rigid (`9bf982ee`), and the round aim (R25: the pressure
  theorem's proof and its Lean build) is not touched. This completes one stratum of the jet classification the user
  asked for. After it, M278 Theorem 1 rests on (K) (M293) and on the transfers of M278 verdict 14.

## Tools and techniques

- **X87's `Geometry` at $n=0$** (`review/x87_n0.py`). Supply your own sources, with $\omega=j_2q$ and $\beta$ free,
  and your own axis ring, with $D\sigma=2(I_2-\tau)/k^2$. It is then a second engine at zero transform with no
  division by $n$. It also accepts constant data (circle fibres) and $\beta$ functions of $l$. All $m\le4$ rows take
  6 s.
- **The disk rows at $n=0$ are X156's moment system.** The Lean development of `68049543` (round 24) therefore
  applies to jets directly, with the constants of verdict 2.
- **Chart derivations that build in a first integral** (`review/moments_chart.py`). The derivation solves
  $E'=0$ for $y'$ (or $x'$) in a ring with $1/y$. Every identity "modulo $E',E'',E'''$" is then a plain zero test.
  This is shorter than pseudo-division and gives the same certificate.
- **Grad–Shafranov at zero axis transform** (`review/gs_free.py`, my own idea). On $\rho^je^{im\theta}$ the
  linearised operator for $\psi_j$ is $\iota_1^2\rho^{j+2}\big[(j^2-m^2)/4+j-1\big]$, and this never vanishes.
  - So with $\iota(0)=0\ne\iota'(0)$ the near-axis expansion is fixed by the profiles. This holds formally; it is
    checked by program through $\psi_5$, with full-rank systems at degrees 5, 6, 7.
  - It is the physical side of open question 1. It also explains why the strict conditions produce relations such as
    $b_{11}=0$ and $3b_{20}-b_{02}=2$.

## Important

1. **Theorem A is ACCEPTED.** The $w_0=0$ line of M278 Theorem 1 holds for jets, at literal P4. M278 verdict 11 (circle
   fibre at $w_0=0$) can be upgraded to ACCEPTED. The graph merge of M278 should use items 1–4 above.
2. **M278 Theorem 1(a) overstates the strict freedom at $w_0=0$.** For strict jets with $j_2\ne0$ the section is
   round, with $k=1$, $\sigma=0$, $f_2=b_{11}=0$ and $3b_{20}-b_{02}=2$. M278's proposed graph text (item 7) must not
   be merged with "$k,\sigma$ free" under the strict notion.
3. After M294, M278 Theorem 1 is conditional on (K) **and** on the transfers listed in M278 verdict 14, not on (K)
   alone.

## Next steps

1. **The strict hierarchy at $n=0$ one order up** (small lane, an hour or two). Use X87's `Geometry` with constant
   data on the circle fibre, adding $m=5$ and the radial degrees 6 and 7. Find which of $b_3$, $b_4$, $f_3$, $f_4$
   (R6)$_0$ and (R7$_0$)$_0$ fix, and compare with `review/gs_free.py` carried to the Boozer disk at third order.
   - Prediction: up-down symmetry ($b_{21}=0$, then $f_3=0$) and the profile relations of Grad–Shafranov.
   - This would answer M278 open question 3 at $n=0$.
2. **Lean.** If the Lean form of `68049543` is reused, state the jet corollary with the constants of verdict 2. No new
   analysis is needed.
3. **Small-$n$ asymptotics** (open question 2). This is optional. It matters only if the classification is pushed to
   "uniform in $w_0$".

## Referee files (`swarm/M294/review/`, not committed)

- `rerun_all.sh`, `rerun_all.log`, `rerun/*.py`, `rerun/*.out`, `rerun/times.log`: the lane's scripts on copies.
  Tables went to `scratch/M294_ref/`, with the same sha256 as `result.md` §9.
- `x87_n0.py` (`x87_n0.py [3|4] [betafun]`) → `x87_n0_*.txt` and `scratch/M294_ref/x87_rows_*.json`: the second
  engine. sha256:
  - `x87_rows_3.json` `67717704…`
  - `x87_rows_4.json` `f612d02e…`
  - `x87_rows_4_betafun.json` `62ce6515…`
- `compare_free0.py` → `compare_free0_4.txt`, `compare_free0_4_betafun.txt`: the nine rows equal `free0`'s.
- `moments_chart.py` → `moments_chart.txt`: Theorem A's identities on my rows, in two charts and the flat case.
- `circle_mine.py` → `circle_mine.txt`: my radial equation at $n=0$ (degrees 1–5), the circle-fibre induction and
  constants on my rows, the strict fibre, and the GS values.
- `gs_free.py` → `gs_free.txt`: Grad–Shafranov at $\iota(0)=0$; $\psi_3,\psi_4,\psi_5$ are unique (full rank).
