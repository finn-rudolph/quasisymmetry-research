# M278 review: fourth-order quasisymmetric jets with a closed axis

Referee of lane M278, 20 Dec 2026 (Claude Opus 5.5, cores 10–11). I read the brief, `BRIEF_NOTES.md`, `result.md`,
`NOTES.md` and every script that `result.md` cites. I reran the lane's commands on copies, and I rederived the decisive
algebra in a second engine (X162's Cartesian disk, `b29712d1`) with my own code. My scripts and logs are in
`swarm/M278/review/` (not committed).

**In one paragraph.** The lane's main finding holds. If "fourth order" means the literal jet (embedding and $|B|$
through degree 4, $\beta$ through degree 3: the brief's "precise form"), then quadratic-first transport **with shear**
on the matched conic is a two-parameter surface $\Sigma$. That surface is exactly M23's first fourth-order equation
$F_4=0$. The second equation ($D_0$ or $D_1$) is absorbed by the shear. $\Sigma$ has closed, embedded, non-circular
members. I reproduce the closed example in an independent 30-digit Frenet integration. These jets violate the
solvability of the degree-4 radial force equation (R4). So they are not truncations of any MHS jet that carries
$\beta_4$, and they say nothing about fields. Under the strict notion (P5 + (R4) + (R5$_0$)) the expected picture
returns. Cubic-first transport with shear on conics is a curve $\Gamma_3$ plus two isolated points. I confirm this
exactly in the second engine, and I close the lane's gap on negative and higher ratios. The complete strict
classification (Theorem 1) still rests on the open hypothesis (K) and on a field-level citation for $w_0=0$.

## Verdicts

| # | Result (hypotheses, scope) | Grade | Evidence | Missing for the next grade |
|---|---|---|---|---|
| 1 | **(R4).** In `b29712d1`'s disk with $n\ne0$ and $b$ independent of $l$ through degree 4, the degree-4 radial equation $(D+nR)\beta_4=-j_2qR\beta_2+[\text{$l$-independent}]$ has a periodic solution iff $j_2H_2=0$, where $H_2$ is the transported part of $\beta_2$. If $\mathrm{pp}=0$, the same holds at degree 5 with $H_3$ (R5$_0$). This is a condition on P5 data alone. | **ACCEPTED** (proof) | `result.md` §1. I rederived it by hand from X162 disk (1) and `cartesian.py` `data`: the bracket reads $b$ through 4 and the profiles, and $qRH_2$ is in the kernel. The amplitude of the obstruction is $2\lvert j_2V\rvert\sqrt{A^2-1}$, which is 1.8854 at the example. | — |
| 2 | **$\Sigma$ (literal P5).** On the matched conic ($\lambda=n/\omega=1$; $K=A+\sqrt{A^2-1}\cos2n(l-l_0)$, $\sigma=D\log k/n$, $\tau=n(v-1/K)$, $I_2=nv$), take a quadratic pair $(a_{2C}+ib_{2C})Z$ in $\beta_2$, free $j_2$, the mean and cubic gauges, and $p_\psi(0)$ free. Riccati and the six P5 rows hold iff $a_{2C}=0$, $V+j_2=\frac n4(1-2AI_2^2)$, $j_2$ has the stated rational value (pivot $48A^2(3AI_2^2-1)$), and $F_q(A,v,n^2)=0$. | **ACCEPTED** (exact, two engines) | Lane: X87 engine (`quad_shear.txt`, reproduced). Referee: X162 Cartesian engine, symbolic on the conic ring, with my own pivot order (`review/sigma_x162.py` → `review/sigma_x162.txt`, 22 s). The same $j_2$ and $\mathrm{pp}$ come out, $V+j_2-\frac n4(1-2AI_2^2)=0$, and exactly two leftover equations remain, $2n^4v^2F$ and $n^2(2An^2v^2-5)F$ with $F=F_q$. **$F_q=F_4/n$** of M23 Thm 7 (`M23/theorem.md` l. 204, 210: the same two multipliers). | Off the conic, not reduced (lane: open). |
| 3 | **Closed embedded member of $\Sigma$.** $A=1.92060739413504156\ldots$, $v=0.47201723129682578\ldots$, $n=0.81357769253370827\ldots$; 3 periods, $w_0=3/2$, meeting angle $2\pi/3$. Also $j_2=0.8036$, $V=-0.7154$ and $p_\psi(0)=0.2517$. | **ACCEPTED as numerical** (to $10^{-30}$, nondegenerate root) | Lane: 40-digit Newton in the rotating frame of X158 (1) (`sigma_closed_hp.txt`, rerun identical, 91 s). Rows in X162 at 50 digits (`cross_check_sigma.txt`, rerun identical). Referee: plain Frenet equations, mpmath Taylor at 30 digits, $n$ recomputed from $F_q$ (`review/closure_mine.txt`). There $z=8\cdot10^{-32}$, angle$/\pi=0.666666666667$, closure $1.5\cdot10^{-30}$ and Frenet frame defect $1.1\cdot10^{-30}$. Embedding: separations below $\pi/k_{\max}=1.665$ are excluded by Schur. At larger separations the least distance is $0.1534$ (lower bound $0.1526$, sample spacing $3.9\cdot10^{-4}$; `review/embedded_mine.txt`). | Interval enclosure of the root and of the distance (X158 `closure.py` style). |
| 4 | **Meeting curve on $\Sigma$.** The two extremal normal lines meet along a curve in $\Sigma$. On the scanned grid the meeting angle covers $(0.0025,0.9737)\pi$. | CLAIM (numerical) | `sigma_scan.txt`, rerun identical (61 s). | Not needed for the existence statement 3. |
| 5 | **$\Gamma_3$ (cubic-first with shear, on conics).** $\lambda=2$, index-one pair, the index-three pair forced to vanish, $a_C=0$, $j_2=\omega(H\omega^2-1)/2$ with $H=Av^2+5A+6v$, and $F_s=G_s=0$. $\operatorname{Res}_y$ has the irreducible factor $P(A,v)$ of bidegree $(7,13)$. | **ACCEPTED** (exact, two engines) on the conic ansatz | Lane: X87 (`curve.txt`, reproduced 41 s). Referee: X162 symbolic, `review/conic_x162.py 2 1 3` → `conic_x162_2_13.txt` (24 s). The $j_2$ formula is identical. $a_{3C}=b_{3C}=a_C=0$. My level-3 leftover is $W^2F_s$ exactly, and my level-4 leftover agrees with $G_s$ modulo $F_s$ (proportional remainders, the same $(7,13)$ factor: `review/compare_gs.txt`). | (K) for non-conic geometries. |
| 6 | **Sections of $\Gamma_3$.** $j_2=0$ gives X158's point. $b_C=0$ gives X31's $a=2$ point. | **ACCEPTED** (numerical identification, 12 digits) | Referee, on my own equations (`review/gamma3_mine.txt`). The $j_2=0$ point is $(2.05146900195,1.17003901756,0.223127463971)$ with $\mathrm{pp}=0.179457\in(0.1794,0.1795)$ (`ad58b373`). The $b_C=0$ point is $(1.10477756687,0.464008904825)$ with $\omega^2=0.0226128023$ (X31's triple). | — |
| 7 | **$\lambda=4/3$ points.** With an index-three pair, $b_{3C}=4\omega^3/243$, and there are exactly two real points with $A>1$, $\omega^2>0$. Both have skew half-turn lines. | **ACCEPTED** (exact elimination, numerical root selection) | Lane: `conic_solve43.txt`, `res43.py`, `cross_check_43.txt` (rerun identical). Referee: X162 equations (`review/check43.txt`). The lane's points solve them to $10^{-33}$, $b_{3C}=4W^3/243$ holds, and my own resultant count gives exactly these two. My plain Frenet $z=-0.4696,-0.8343$ equals the lane's $z/W$ (`review/closure_mine.txt`). | Interval root isolation. |
| 8 | **Which ratios on a conic.** Only $(\lambda,h)=(2,1)$ and $(4/3,3)$ carry a cubic first pair. | **ACCEPTED**, with a repaired argument | The lane's reason ("particular $C_{43}$ has degree $\le4$ in $k$") is not shown, and negative $\lambda$ is not discussed. Referee: an active index-$h$ pair needs $j=h\lambda/2\in\mathbb Z\setminus0$ (period $\pi/\lvert\omega\rvert$ of the particular rows). Its top coefficient $k^{2\lvert j\rvert}$ is nonzero, and the raw rows have $k$-degree $\le6$ on every conic (`review/kdegree.txt`), so $\lvert j\rvert\le3$. I ran all thirteen remaining cases: $(4,1),(2/3,3),(6,1),(8,1),(8/3,3),(-2,1),(-4,1),(-6,1),(-2/3,3),(-4/3,3),(-2,3),(-2,\{1,3\}),(2,3)$. Each leaves a nonzero constant ($\propto W^2$–$W^4$) or kills the pair (`review/conic_x162_*.txt`). | — |
| 9 | **Meeting points on $\Gamma_3$.** They are discrete and appear infinite. None is at X158's or X31's point. | CLAIM (numerical, RK4) | `closure_scan2.txt` (the lane reran it identically; I did not rerun it). I confirmed one independently: $\alpha$ at $A=1.28124702955$, angle $0.78767664\pi$ (`review/gamma3_mine.txt`). | Intervals. |
| 10 | **Circle fibre, $w_0\ne0$.** Over a circular axis every P5 jet, literal or strict, is axisymmetric through order four, and $2I_2=n(k^{-2}+k^2(1+\sigma^2))$. | **ACCEPTED** | Proof in §3.1, checked line by line. The pair increments with free shear are exact (`circle_pairs.txt`, rerun identical). I confirm independently that no P5 monomial contains $j_2$ with a pair variable (`review/sigma_x162.txt`, `review/conic_x162_2_13.txt`; M277 `pair_parts.txt` at P4). | — |
| 11 | **Circle fibre, $w_0=0$.** The jet is axisymmetric, with $I_2=0$, $\mathrm{pp}=\mathrm{pp2}=0$, $\beta_1=0$ and $2I_4=j_2(k^{-2}+k^2(1+\sigma^2))$. Also $f_2,f_3,f_4$ are free constants. | **accepted in outline** | `circle0.txt` (exact, rerun identical). I checked the logic: periodicity of $\beta$ and of $f_m$, the induction, and the constants against the printed rows. The degree-one pairing and the $Df_m$ coefficient agree with X162 (4) at $n=0$. | A second engine: the lane's $n$-free rewrite of X162's recurrence is not cross-checked. |
| 12 | **Proposition 3 (sinusoid (J4)).** No real moving arc satisfies Riccati and $Q_2=C_{32}=Q_3=0$, for any profile constants and any shear. | **accepted in outline** | `sinusoid*.txt` and the JSON files, all rerun identical (6 s, 87 s, 16 s, 2 s). Parametrization: I checked it against X151 spin.md (J4) ($a=Mc/e^2$, $a^2=m^2v(v-1)$, $r=-1$). The reality argument is checked. All coefficient keys are even in $k$, so treating $k$ as independent is harmless. $z\notin\mathbb Q(T)$ since $m>-1/4$. The rows agree with X162 at one parameter point (`cross_check_sinusoid.txt`). | A symbolic second-engine derivation of the six constraints. Not decisive: (K) stays open anyway. |
| 13 | **Audit of X158 Lemma L with shear.** §3 and ratio $-3/4$ transfer. At ratio $-1$ with divergent spin, $C_1=\frac{n^2}{8t}(-4H+\dots)$ and $N_1-\frac{12Jnt}5C_1=-\frac{2i}5Hn^3$, so a third harmonic is *required*, and $(A'+3JN)_1\equiv0$. | **ACCEPTED** (exact, as a statement about the proof) | `audit_lift.py` and `audit_lift2.txt`, rerun identical. This is consistent with X151 spin.md's local equations ($4H=(2g+1)(2Pg-P-g+1)$). | — |
| 14 | **Theorem 1 (strict classification).** | **accepted in outline, conditional** | Each stratum line is either proved here (items 2, 5–8, 10, 11) or cited correctly by ID. | Three things are missing. First, (K). Second, the jet form of "$w_0=0\Rightarrow$ circle", which `365e972e` proves for fields only (lane §6). Third, the transfers not rerun: X85 constant curvature with a cubic pair and shear, and X158 L ratios $-2/3,-7/16$ and §5 with $H$. |
| 15 | **Proposition 2 completeness on conics.** | CLAIM | It rests on M277's Theorem F (a parallel lane, not yet refereed) and on `quad_shear_m1.txt` (rerun identical). | M277's review. |

Reruns: I ran every command of `result.md` §4 except `closure_scan2.py`, on copies in `review/rerun/` (log
`review/rerun_all.log`, outputs `review/rerun/*.out`). The output is identical to the committed `.txt` up to
timestamps and paths. Run times range from below 1 s to 91 s, and `sigma_scan.py` takes 61 s.

## Errors and overstatements

- `result.md` l. 17: "With the degree-4 radial equation imposed, $\Sigma$ collapses to $\Gamma_1$". The correct
  statement: (R4) is $j_2V=0$, so $\Sigma\cap$(R4) $=\Gamma_0\cup\Gamma_1$, and the transported part is $\Gamma_1$.
- `result.md` l. 14 says the meeting angle "sweeps $(0,\pi)$". The scan covers $(0.0025,0.9737)\pi$. Existence of
  the $2\pi/3$ member is what is shown.
- `result.md` §3.3, "Which ratios": the stated reason is not supported. The raw rows have $k$-degree up to 6 on a
  conic (`review/kdegree.txt`), and negative $\lambda$ is omitted. The conclusion is correct: see verdict 8.
- `result.md` §4: `res43.py`, `points43.py`, `audit_log.py` and `audit_lift.py` are cited, but their outputs are not
  in git as `.txt` (`rules/COMMON.md`). They are needed for the root selection at $\lambda=4/3$ and the §3.5 table.
  My reruns are in `review/rerun/*.out`.
- Theorem 1(b), the $\Gamma_3$ row: $\Gamma_3$ contains the points with $\mathrm{pp}=0$ ($A\approx1.610$ on
  $\alpha$, $A\approx1.1074$ on $\beta$). There (R5$_0$) fails ($j_2b_C\ne0$), so those points are not strict jets.
  This is a minor scope note.
- The brief's table (row "quadratic first … ($j_2=0$ forced)") and BRIEF_NOTES ("X166 §2 forces $j_2=0$ … for
  $j\le2$ at fourth order") carry over a field-level statement to jets. For jets it needs (R4). The lane found this;
  it is not an error of the lane.

## Relation to the graph

No accepted fact is contradicted. Every transport fact (`b29712d1` second entry, `cba99382`, `ad58b373`,
`80be88ca`, `e775be49`, `dca0c785`, `aaa773f7`) is stated at **zero transform derivatives**. For fields that holds
automatically: X162 §2 shows that transport forces a constant-transform plateau. The lane shows that for jets this
hypothesis does real work. Proposed text for the graph merge:

1. **New, proved (exact; numerical closure).** *Literal P5: quadratic-first transport with shear is M23's surface
   $F_4=0$, with closed embedded members.*
   - **Setting.** `b29712d1`'s real disk, with literal P5: embedding and $b$ through degree 4, $\beta$ through
     degree 3, the radial equation through degree 3, the six rows. Take the matched conic of `cba99382`, a quadratic
     pair in $\beta_2$, free $j_2$, and arbitrary pressure jets.
   - **Exact part.** P5 holds iff $F_4(n,A,I_2)=0$ (M23 Thm 7) and $V+j_2=n(1-2AI_2^2)/4$, with $j_2$ fixed by
     $C_{42}$ (pivot $48A^2(3AI_2^2-1)$). The sections $j_2=0$ and $V=0$ give $\Gamma_1$ ($F=D_1=0$) and $\Gamma_0$
     ($F_4=D_4=0$). Exact in two engines: M278 `quad_shear.txt` (X87) and the referee's `review/sigma_x162.txt`
     (X162). **ACCEPTED.**
   - **Closed member.** It has 3 periods, $w_0=3/2$, meeting angle $2\pi/3$, $A=1.920607394135041561$,
     $I_2/n=0.472017231296825781$, $n=0.813577692533708272$. It is embedded. Numerical to $10^{-30}$, a
     nondegenerate root in two independent integrations: `sigma_closed_hp.txt` and `review/closure_mine.txt`. No
     interval certificate.
   - **(R4).** These jets admit no periodic $\beta_4$ ($2\lvert j_2V\rvert\sqrt{A^2-1}\ne0$). So they are not
     truncations of any MHS jet with $\beta$ through degree 4 and the same $b$ through degree 4. **ACCEPTED**
     (proof).
   - Files: `swarm/M278/result.md` §§1, 3.6; `swarm/M278/quad_shear.txt`, `sigma_closed_hp.txt`,
     `cross_check_sigma.txt`.
2. **New, proved (exact).** *Cubic-first transport with shear at P5 on conics.*
   - **Setting.** On a conic with $\lambda=n/\omega$ of either sign, degrees 1 and 2 particular, both cubic pairs,
     free $j_2$.
   - **Result.** P5 holds only on the curve $\Gamma_3$: $\lambda=2$, index one, $j_2=\omega(H\omega^2-1)/2$,
     $F_s=G_s=0$. Or at two isolated points at $\lambda=4/3$ (index three, $b_{3C}=4\omega^3/243$), both with skew
     half-turn lines.
   - **Sections.** $\Gamma_3$ contains `ad58b373`'s point ($j_2=0$) and `3a5e47e5`'s $a=2$ point ($b_C=0$).
   - **Evidence.** Exact in two engines (`curve.txt`; `review/conic_x162_2_13.txt`, `review/compare_gs.txt`). All
     other ratios are excluded exactly (`review/conic_x162_*.txt`). Meeting points of the half-turn lines on
     $\Gamma_3$ are numerical (`closure_scan2.txt`, one checked independently). **ACCEPTED** on the conic ansatz.
   - Whether every cubic-first arc with shear is a conic is the open question (K) below.
3. **New, proved.** *Over a circular axis every fourth-order QS jet is axisymmetric through order four*, in both
   conventions.
   - $w_0\ne0$: **ACCEPTED** (§3.1, `circle_pairs.txt`).
   - $w_0=0$, with $I_2=\mathrm{pp}=\mathrm{pp2}=0$, $\beta_1=0$ and $2I_4=j_2(k^{-2}+k^2(1+\sigma^2))$: **accepted
     in outline** (`circle0.txt`; one engine).
   - This settles item 2 of the brief and the "jet over a circle" gap left by `365e972e`.
4. **New, accepted in outline.** *X151's quadratic-in-a-sinusoid (J4) carries no real third-order solution*, at any
   profile constants and any shear, with or without cubic pairs (they do not enter P4). Files: `sinusoid_p4_gcd.txt`
   and the chain in `result.md` §3.5.
5. **Note to `b29712d1`, exact.** In X162's P5 rows with free shear, no monomial contains $j_2$ together with a
   quadratic or cubic pair variable (`review/sigma_x162.txt`, `review/conic_x162_2_13.txt`). M277
   (`pair_parts.txt`) has the same at P4, including the first pair. So rows with shear and transport together are
   the sum of the two ACCEPTED settings (variable transform; plateau).
6. **Scope notes.**
   - On `cba99382` and `ad58b373`: as statements about jets, "a quadratic first pair forces $j_2=0$" needs (R4). With
     a cubic first pair, $j_2\ne0$ is allowed at P5 even under (R4) when $p_\psi(0)\ne0$.
   - On `b99627ae`: under the literal notion the answer to "can a moving P5 axis close at nonzero pressure slope" is
     yes (item 1). Under the strict notion the question stands as posed, extended by $\Gamma_3$.
7. **Partial (new).** *Classification of strict fourth-order QS jets with a closed embedded axis* (M278 Theorem 1).
   - The axis is a circle and the jet axisymmetric, or it is a point of $\Gamma_0$, $\Gamma_1$ or $\Gamma_3$ where
     the half-turn lines meet at an angle in $\pi\mathbb Q$.
   - This holds conditionally on (K) and on the jet form of "$w_0=0\Rightarrow$ circle". **Accepted in outline.**

## Open questions

1. **(K)** (`result.md` §3.5). With a cubic first pair, $j_2\ne0$ and $p_\psi(0)\ne0$, does every moving real P5
   arc lie on a conic? Three transfer steps are missing:
   - the exclusion of the exponent $3/2$ when the third harmonic enters $N$ from order one;
   - "all infinities have one type" with $H$;
   - X158 L §5 with the profile table at $H\ne0$.

   For closed axes, (K) would follow from M277's (*): every periodic moving particular P4 solution is a conic.
2. **Jet form of X166 §5.** Does a P5 (or P4) QS jet with $w_0=0$ about a closed embedded axis force a circle? The
   proof uses only finite-order inputs (X156 moments), but it is written for fields.
3. **Is the strict notion exactly "truncation of an MHS jet one order higher"?** That is, does every P5 + (R4) +
   (R5$_0$) jet extend to a level-6 MHS jet with $\beta_4$ and a non-QS $b_5$? Only necessity is shown.
4. **Rational meeting angles** on $\Gamma_0,\Gamma_1,\Gamma_3$, and embeddedness at such points (arithmetic residue;
   `b99627ae`, M185).
5. On $\Sigma$, the set where $p_\psi(0)=0$ is a curve. Do closed literal members with $p_\psi(0)=0$ exist? That is
   the literal analogue of `4211353a`.

## What it answers

- **Brief item 1 (cubic-first with shear).** Answered on the conic ansatz: $\Gamma_3$ (one parameter) and two
  points. Closure is arithmetic again, a third residue set, as the brief anticipated. The reduction to conics, (K),
  is open, and the lane says so plainly.
- **Brief item 2 (jet over a circle).** Answered, for $w_0\ne0$ fully and for $w_0=0$ in outline.
- **Brief item 3 (one theorem).** Delivered for strict jets, conditional on (K) and on the $w_0=0$ jet citation.
- **Premise.** The brief was internally inconsistent. Its table is the strict notion (it uses X166 §2, a statement
  about fields). Its "precise form" is the literal notion of the near-axis literature: order $n$ carries $X_n,B_n$
  and $\beta_{n-1}$ (Landreman–Sengupta, `refs/near_axis_quasisymmetry.tex` l. 1580–1590, the $\beta_0$ and
  $\beta_1$ equations inside the second-order construction). The lane found the discrepancy, worked out both
  notions, and recommended strict. I agree.
  - Strict is what any truncation of an actual equilibrium satisfies.
  - The literal non-rigidity is a resonance artefact. A homogeneous $\beta$ term at a rational axis transform,
    detuned by shear, has no continuation. This is the "islands" caveat that Landreman–Sengupta avoid by assuming
    $\iota_{N0}\notin\mathbb Z$ (same file, l. 1612).
  - The user must still pick the convention for "the" fourth-order classification.
- **For the main goal** nothing changes. Exact fields are rigid (`9bf982ee`), and (R4) holds for every field.

## Tools and techniques

- **(R4) as a one-line test.** "A pair of degree $j$ and $j_2$ meet in the radial equation at degree $j+2$" makes the
  admissible shear/transport combinations at any order a matter of bookkeeping. With b QS through degree $d$:
  - for $j\le d-2$, shear and pair exclude each other in strict jets;
  - for $j\ge d-1$ and $p_\psi(0)\ne0$, they can coexist.

  M277's three conventions at P4 are the same rule.
- **$\Sigma=\{F_4=0\}$.** In the literal convention the second scalar compatibility of M23 is spent on the shear.
  The geometry is then cut out by one equation. This explains why the literal family has one more dimension than
  $\Gamma_0,\Gamma_1$, and it predicts where to look at other orders.
- **Second-engine conic ring in X162** (`review/conic_x162.py`, `review/sigma_x162.py`). It takes any ratio
  $\lambda$, any set of pairs and free shear, and gives exact coefficient equations in 10–25 s. It is reusable for
  M277's classification and for checking any conic family without the X87 lineage. It needs no division beyond $n$
  and $\lambda$. On conics, $P_i=D^ip$ and $T_i=D^iY$ come from $p=x(1-1/\lambda)$, $Y=(1-1/\lambda)n(k^{-2}-A)$ and
  $x^2=n^2(2Ak^{-2}-1-k^{-4})$, the same for all $\lambda$.
- **No $j_2$·pair monomials through P5.** This lets two ACCEPTED settings be combined without a new acceptance.

## Important

1. **The user must choose the convention** for "fourth-order QS jet".
   - Literal (the brief's precise form, the near-axis counting): fourth order is **not** rigid on closed axes.
     $\Sigma$ has closed embedded non-circular members (numerical to $10^{-30}$; exact rows).
   - Strict (P5 + solvability of the next radial equation): Theorem 1 gives the expected picture, conditional on
     (K).

   Any statement in the graph or in reports that "P5 forces axisymmetry on a closed axis except arithmetic residues"
   must name the strict notion or the zero-transform-derivative hypothesis.
2. No accepted fact is wrong. The brief-level claim "quadratic first ⇒ $j_2=0$ (forced)" is false for literal jets.
3. The lane's process remark (`result.md` §8) is for the user and the orchestrator. Commands moved to the background
   by the harness run in another process namespace, so the PID rule in `rules/COMMON.md` cannot be followed for
   them, and two of the lane's runs ended only at their limit.

## Next steps

1. **Decide the convention** (user). If literal, certify the $\Sigma$ example: an interval Taylor enclosure of the
   two closure equations plus interval Newton, as X158 `closure.py` did. Also certify the embedding by a
   distance-with-margin enclosure. Half a day.
2. **Prove (K)** (lane proposal, a day, referee-heavy). Do the three transfer steps of `result.md` §3.5 in X158's
   `logarithmic.py` with the third-harmonic term of $N$ (amplitude $-\frac{2i}{5}Hn^3$ at order one) and X151's
   profile shifts $-H/5$, $H/3$. Alternatively prove M277's (*) for periodic data, which is enough for closed axes.
3. **Jet form of X166 §5** (small lane). Redo X156's two moments from P4/P5 jet data at $w_0=0$.
4. Cross-check `circle0.py` in a second engine. For example, take X162 with constant data at symbolic $n$, clear
   $n$-denominators, and compare at $n=0$ where the pivots allow it. Or use an independent $n$-free rewrite.
5. The same bookkeeping one order up, to fix the convention for the graph's P6 facts. There, quartic pairs with
   $j_2$ and $j_4$ meet the radial equation at degrees 6 and 8. P6 literal jets should allow quartic-first with shear
   and cubic-first with $j_2\ne0$ only under (R5)-type conditions.

## Referee files (`swarm/M278/review/`, not committed)

- `rerun_all.sh`, `rerun_all.log` and `rerun/*.out`: reproduction of `result.md` §4 on copies.
- `sigma_x162.py` → `sigma_x162.txt`: $\Sigma$ in X162's engine, symbolic, plus the cross-monomial check.
- `conic_x162.py` (usage `conic_x162.py LAMBDA H...`) → `conic_x162_<tag>.txt` (+ `.pkl`). The tags are:
  - `2_13` for $\lambda=2$ with both pairs;
  - `4_3_3` for $4/3$;
  - `4_1`, `2_3_3` for $2/3$ with $h=3$;
  - `6_1`, `8_1`, `8_3_3`;
  - `-2_1`, `-4_1`, `-6_1`, `-2_3_3` for $-2/3$;
  - `-4_3_3`, `-2_3`, `-2_1_3`, `2_3` for $\lambda=2$ with $h=3$ alone.
- `compare_gs.py` → `compare_gs.txt`: my $\Gamma_3$ equations against the lane's $F_s,G_s$.
- `check43.py` → `check43.txt`: the $\lambda=4/3$ points and the real-root count.
- `kdegree.py` → `kdegree.txt`: the $k$-degrees of the raw rows.
- `closure_mine.py` → `closure_mine.txt`: independent Frenet closure of the $\Sigma$ example and $z$ at the
  $\lambda=4/3$ points.
- `embedded_mine.py` → `embedded_mine.txt`: embedding of the $\Sigma$ example.
- `gamma3_mine.py` → `gamma3_mine.txt`: X158's and X31's points on my $\Gamma_3$, and one meeting point.
