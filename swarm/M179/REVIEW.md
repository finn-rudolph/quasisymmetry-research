# M179 referee review · 13 December 2026

## Important

**Accept the degree-seven table and the restrictions $L_1=0$, $2X_0^2+1=0$ at physical level 5.** Two displayed row identities need normalization corrections. The exclusion includes $X_0^2=-1$ without dividing by $1+X_0^2$.

**Use [through8.json](review/through8.json) for the next elimination.** I extended the check to degree eight over $\mathbb Q$ with all profiles symbolic. Eliminate $c_{12}$ in place of $Z_0$ at seven. At eight $I_4$ enters, and the $L_2$ pivot is always a unit. For real profiles degree seven already forces $b_{11}=0$, $c_{21}=c_{03}$ and $Z_0$ real. Retain both signs of the speed and of the tilt. Neither a pole nor a germ has been constructed. I found no false accepted graph fact.

## Scope and verdicts

Use [X28 Theorem B](../X28/theorem.md) in arclength, with pressure and current, the particular $\phi$-independent $\beta$, $I_0=0$, $B_0=\eta=1$, $\nu\ne0$. No symmetry, sign or nonvanishing condition on the pressure coefficients enters. Work over $\mathbb C$ unless specified. At a pole of $k=\kappa$ on the compact normalization of the **generated algebraic lower orbit**, put
$$
t=1/k,\quad x=-\sigma,\quad L=k'/(\nu k^2),\quad z=(\tau_f-I_2)/\nu,\qquad
(X_j,L_j,Z_j)=[t^j](x,L,z).
$$
Assume $x,z$ bounded, $L_0=J/(2\nu)$, $J^2=-1$. Write $X=X_0$, $K=b_{02}-2b_{20}-\mathrm{pp}/2$, $w=c_{21}-c_{03}$ and $\mathrm{pp}=p_\psi(0)$. Physical level $m+1$ uses engine order $m$. The coefficient index in brackets is always the normalized degree, after the Riccati, speed and spin jet pivots unless specified. No residual equation is implicit in those pivots.

### 1. Chart, variations and integrality · ACCEPTED, exact

[lemma.md §§1–3](lemma.md), [signed.py](signed.py), [variation.txt](variation.txt), [topweight.txt](topweight.txt). Physical levels through 4 suffice. $D_s t=-\nu L$. For $f=k^a N$, $t^{a+1}D_sf=\nu L(a+E)N$ with $E=-t\partial_t$. This preserves normalized precision, including rational exponents. For an overestimate $W$ of a row's actual weight $a$, compute to $j+W-a$ before taking degree $j$. M179 used depth 9 for the full degree-seven table and 10 for eight. The raw M23 weights $4,8,10,14,13,16$ reduce to $4,8,9,13,12,14$ even on free Euler jets ([check](review/m23_check.txt)).

Keep $J_s^2=-1$ independent of $J$. With $p=L/t+x$, $u=z+t^2$, $R=p+J_su$, $q=p-J_su$, both $tR,tq$ start with $L_0$. In the signed ring $F=Rq$, $F_i=(D_s/\nu)^i F$, the $F_2$ coefficient of $Q_2$ is $4\nu^4/3$. Use $Q_2=0$ to set the derivative of $F_1$ throughout the recurrence. Multiplication by $R^3$ clears the inverse powers in the resulting $C_{32}$. Both sign choices must vanish on a solution, so the coefficients $C_r,C_i$ of $1,J_s$ vanish separately even for complex profiles. This construction uses differential consequences of $Q_2$. The signed entries have their own defined representatives away from solutions.

I recomputed the signed recurrence and the six raw rows with [Q5's disk curl and volume equations](../../rounds/R22/strategy/review/rows.py). On independent $E^iL,E^iz$ the exact weights of $C_r,C_i$ are 7 and 8. For each highest-weight polynomial set $L=L_0$, all positive Euler jets to zero and differentiate in the directions $\delta E^i(L,z)=(-d)^i(\delta L,\delta z)$. The constant terms vanish. [disk_check.py](review/disk_check.py) checks the following as polynomials in $d$ in column order $X_d,L_d,Z_d$, with Riccati from $LE x=t(1+x^2+t^4+2t^2z)$.

| Row | $X_d$ | $L_d$ | $Z_d$ |
|---|---|---|---|
| Riccati | $-dJ/(2\nu)$ | 0 | 0 |
| $Q_2$ | 0 | $-J\nu(d-1)(d-2)/3$ | 0 |
| $C_r$ | 0 | $-Z_0(d-2)(d^2-8d+4)/(32\nu)$ | $-Jd(d-2)(d-3)/(128\nu^2)$ |
| $C_i$ | 0 | $J(d-1)(d-2)(d-6)/(128\nu^2)$ | 0 |

The positive resonances of the triangular system are $1,2$ for speed and $2,3$ for spin. $Z_0$ is initially free. At the first noninteger Puiseux exponent products of earlier terms have integer exponents, so the first three rows give an invertible triangular homogeneous system, a contradiction. Algebraicity gives convergence. If $t$ had order $e>1$, the valuations of all rational functions of these series, $k$ and their arclength derivatives would be multiples of $e$, impossible for the normalized valuation of the field they generate. Thus $t$ is a uniformizer there. Integrating $-1/(\nu L)$ gives $s-s_0=2Jt+O(t^2)$ and $k=2J/(s-s_0)+O(1)$. This conclusion concerns the generated field and need not hold on a further ramified cover.

### 2. First compatibility, table and controls · ACCEPTED, exact

[lemma.md §4](lemma.md), [build.py](build.py), [exact_all.txt](exact_all.txt). After Riccati alone, before spin or residual constraints,
$$
-6Q_2[2]/\nu^2=(8-4X^2)K-12b_{11}X+12b_{20}-4L_1^2-18L_1X+6\mathrm{pp}-12X^2-1.
$$
$Q_2[0]=Q_2[1]=0$. In the disk computation Riccati is built into $D_s x$ and the degree-two expression already equals this polynomial. The corresponding lane test uses Ric1 and Ric2.

[Direct replay](review/replay.txt), [disk check](review/disk_check.txt) and [comparison](review/compare.txt) agree. The weights in order $Q_2,C_{32},Q_3,C_{42},C_{43},Q_4,C_r,C_i$ are $4,8,9,13,12,14,7,8$. I verified all 64 coefficients at degrees 0–7, zeros included, the three residuals $Q_2[2], C_r[2], C_r[3]$ (11, 49, 103 terms in the original coordinates), and the ordered 17 pivots. Riccati fixes every $X_j$ for $j>0$, $Q_2$ fixes $L_j$ for $j\ge3$, $C_r$ fixes $Z_1$ and $Z_j$ for $j\ge4$. The indicial pivots are units. Substituting the proposed solved jets into the independent rows and checking all equations therefore verifies their unique values. Agreement is polynomial in the remaining symbols modulo just $J^2+1,\nu\,\mathrm{ni}-1$ after the common substitutions. This includes all profile offsets. No equality of arbitrary off-Riccati extensions is needed.

The [pilot](brief/pilot.py) reproduces at $\nu=1,I_2=2,\mathrm{pp}=4$ with the stated conic profiles. $C_{43}=P_q(-2k^4/5-k^2/10+8209/80)$, so $P_q/k\to J/2$ gives $C_{43}[7]=-J/5$, the only nonzero entry through seven for either sign. This checks the specified point of [S6 §3.4](../../rounds/R22/strategy/strategy.tex#L224). The general conic is covered separately by [Q5 verdict 7](../../rounds/R22/strategy/REVIEW.md). The helical baseline and circular pressure smoke tests in [test_shim.py](test_shim.py) reproduced. These controls validate those outputs only.

### 3. Information through seven · ACCEPTED with the corrections below

[system.json](system.json) contains the correct polynomials with the scale convention below. I derived the following directly from the unscaled replay in [eliminate.py](review/eliminate.py), [transcript](review/eliminate.txt).

* Degrees 0–1 give zero. At two solve $Q_2[2]$ for $b_{20}$ and $C_r[2]$ for $c_{30}$, with pivots $-2\nu^2,-3J/(16\nu^2)$. These are E1 and E2. All other entries through two vanish.
* After E1 and E2 let $F_3=C_r[3]$. It is linear in $w$ with coefficient $a=3(1+X^2)/(8\nu)$ even before setting $L_1=0$. At degrees 3–6 the only nonzero entries besides $F_3$ are $C_i[5]=-6\nu J Z_0 F_3$, $C_i[6]=12\nu^2(X+4L_1)Z_0 F_3$ and **$C_{43}[6]=\nu L_1/2$**. Also $C_{32}[7]=8J\nu^3F_3$ and $C_i[7]$ is a polynomial multiple of $F_3$. These are exact divisibilities for arbitrary $L_1,X$, so there is no earlier lost case.
* Put $L_1=0$ and keep $F_3$ unevaluated. With $O=C_{42}[7]$, the raw normalized identities are
$$
Q_3[7]=-\tfrac{20}{3}\nu O,\qquad Q_4[7]=-4JX O,\qquad
C_{43}[7]-\tfrac89 J\nu O
=-\tfrac15J\nu^2(1+2X^2)-\tfrac8{15}J\nu^3X F_3.
$$
Thus $F_3=O=C_{43}[7]=0$ forces $2X^2+1=0$ everywhere, including a direct contradiction at $X^2=-1$. This also excludes $X=0$ and $X^2=2$. Both remaining tilt signs pass the finite test.
* On $2X^2+1=0$, $a=3/(16\nu)$ is a unit. Solve $F_3=0$ for $w$. The lane's stored $\Omega_7=aO-(\partial_w O)F_3$ has $Z_0$ coefficient $\nu^2(-9K/320+27Xb_{11}/320-45/512)$ and **constant $c_{12}$ coefficient $9/640$**. Solve for $c_{12}$ to retain the entire zero locus of the first coefficient. $L_2,Z_2,Z_3$ remain free through seven.

The equalities in the last two steps use the previous equations. The first new tests at seven are exactly $O=0$ and $2X^2+1=0$.

### 4. Order eight · ACCEPTED, exact replacement for the modular CLAIM

[keep8.txt](keep8.txt), [keep8b.txt](keep8b.txt), [reduce8.txt](reduce8.txt) and [reduce8b.txt](reduce8b.txt) establish sampled modular evidence. I checked those specializations and extended both independent exporters to degree eight in characteristic zero. All 72 coefficients, 20 jet pivots and three residuals agree. There is no parameter specialization in the following reduction.

Use E1–E6 as above with $c_{12}$ eliminated. Let $P=C_{42}[8]$ after substitution. The only nonzero entries at eight are
$$
(C_{42},C_{43},Q_3,Q_4)[8]=P\,(1,4J\nu/3,-20\nu,-3JX),\qquad
P=\tfrac14\nu X L_2-\tfrac{JX}{10\nu}I_4+P_0 ,
$$
where $P_0$ is independent of $L_2,I_4,Z_2,Z_3,e_{ij},\mathrm{pp}_2,j_4$. The [transcript](review/eliminate.txt) prints the full 22-term $P$. The pivot $\nu X/4$ is always a unit. This gives exactly one additional equation, with $Z_2,Z_3$ still free. Both parametrizations in [through8.json](review/through8.json) were substituted back into all 72 entries. There is no contradiction for the finite system with variable profiles. Arbitrary prescribed profiles need not pass the earlier constraints.

### 5. Real profiles · ACCEPTED, additional exact corollary

At seven $b_{20}=-5K/6+Xb_{11}-\mathrm{pp}/2-5/12$. If the profiles including $\nu$ are real, $X=\pm i/\sqrt2$ forces $b_{11}=0$. For complex profiles already the two solved cubic coefficients give
$$
c_{12}+6c_{30}=\tfrac{19}{4\nu}j_2+\tfrac74\nu^2 Z_0+\tfrac{23}{18}K^2
-\tfrac83 KXb_{11}-\tfrac{62}9 K+\tfrac{125}{12}Xb_{11}
-\tfrac74 b_{11}^2+\tfrac{21}8\mathrm{pp}-\tfrac{631}{72}.
$$
Hence fixed profiles and $X$ determine $Z_0$ even where the $\Omega_7$ slope vanishes. With real profiles $Z_0$ is real. The solved $w$ in [through8.json](review/through8.json) then lies in $X\mathbb R$, so $w=0$. Its equation divided by $X$ has $j_2$ coefficient $-32/(3\nu)$, giving
$$
j_2=-\tfrac5{16}\nu^2(K+3)(\nu Z_0+I_2)+\tfrac{\nu}{192}(28K^2+244K+253).
$$
At eight $L_2\in J\mathbb R$. These deductions impose reality on constants alone. The complex place was never assumed real. The remaining real family of finite jets explains why these tests alone cannot prove exclusion.

### 6. Extrapolation · CLAIM

[result.md 70–78, 95–100](result.md#L70). The suggestion of one independent equation at each later degree, the first appearances of $Z_2,Z_3$, and the resource estimates are heuristic. Seven itself has two independent tests. A higher-order calculation or a general differential identity is needed. No claim of continuation, general exclusion or solution of R22 follows.

## Errors and overstatements

| Location | Correction |
|---|---|
| `result.md:4–7,12–15`, `system.md:29–33`, `system.json:9,27,52–55`, `NOTES.md:42–44` | Specify physical level 5 for the main restriction. **Rejected as raw identities** are the extra factor $a$ in the degree-seven difference and the printed exceptional combination. In `reduce7.py:68–77,130–144` each of the four rows is first multiplied by $a$ on $F_3=0$. The stored polynomial is $aO$ there. For $X=sJ$, $s=\pm1$, lines 153–162 instead multiply $C_{43}$ alone by $sJ\nu/4$ because the degrees in $Z_0$ are 1 and 0 for $C_{43},C_{42}$. The correct special identity is $(sJ\nu/4)C_{43}[7]+(2s\nu^2/9)C_{42}[7]=-s\nu^3/20$. Verdict 3 gives a single unscaled proof. |
| `system.md:26,41–45`, `reduce7.py:103–113` | E2 has 56 terms in $w$ (57 before combining $c_{21},c_{03}$). Setting $L_1=0$ before inspecting every order cannot establish when the first constraint on $L_1$ arises. The exact divisions in verdict 3 supply the missing check, including $a=0$. |
| `result.md:23–26,66–77`, `system.md:48–52,60–68`, `reduce8.py:26–40` | **Rejected** is the absence of $I_4$ at eight. It belongs to the physical level-4 data and was sampled in both modular runs. The quadratic in $K$ is a coefficient after clearing powers of the $Z_0$ pivot. It supplies no intrinsic exceptional locus for $L_2$. The variable named `pp` in these reductions is reintroduced by the coordinate change in `reduce7.py:36–39` after specializing pressure. Set it to the sampled value to use the stated $K$. For real profiles the freedom is smaller as in verdict 5. |
| `result.md:33–37,55–56`, `lemma.md:22–24,29–33,43–44`, `NOTES.md:39` | $C_i$ was already computed in [X87 fast_indicial.txt](../X87/fast_indicial.txt). M179 samples $C_r$ only through $d=7$, sufficient by the cubic bound. Only $C_r$ needs the extra signed degree. The unit statements concern $tR,tq$ with $J_s$ independent of the speed sign. The lane's raw “low nonzero” reports are after jet pivots. See verdict 1 for the stronger check. |
| `build.py:202,229–238,264–298`, `final_system.py:1–3` | The final agreement flag checks entries, constraints and solved values. It does not check the printed pivot order, the quadratic test or the low-order diagnostics, and the script exits normally even on disagreement. I checked those items separately. The docstring predates the full exact run. |

## Reproduction and evidence

I read the lane proofs, generators, shim, comparisons and reductions, and checked the cited X28, X87 and S6/Q5 inputs. The disk derivation uses the disk covector pair, its curl and the volume determinant, including the pressure source, independently of M23's terminal recurrence and X87's direct exporter. It uses $k'=\nu k^2 L$, $(E^iL)'=\nu k L E^{i+1}L$ and likewise for $z$, so only coefficient convolutions of regular series are needed. The signed derivation starts afresh in the disk ring with $R,F$. No Singular saturation or cluster output enters.

From the repository root run each script with `SW_CORES=8-11 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run M179 swarm/M179/review/<script>.py`. The first four checks need only tracked sources and the new review scripts. The last two also check local regenerable artifacts.

| Script and transcript | Seconds | Check |
|---|---:|---|
| [replay.py](review/replay.py) · [log](review/replay.txt) | 18.54 + 34.36 | X87 direct, redirected to M179 scratch. Degree 7 reproduces `c9035484…73a1f`. Degree 8 gives `cc261c59…21c75`. Full hashes in log. |
| [disk_check.py](review/disk_check.py) · [log](review/disk_check.txt) | 12.91 | Third exporter, symbolic variations and coefficient checks against the degree-eight replay. |
| [eliminate.py](review/eliminate.py) · [log](review/eliminate.txt) | 1.21 | Native FLINT, exact division, unscaled rows, stored system and both parametrizations. |
| [m23_check.py](review/m23_check.py) · [log](review/m23_check.txt) | 12.61 | Native FLINT rebuild of six M23 rows and free Euler weights. An initial product hit the 2 GB cap. In a copy of the determinant code I split one factor by disk degree $i$ and kept the other through $m-1-i$. Higher degrees cannot contribute to the requested component. |
| [compare.py](review/compare.py) · [log](review/compare.txt) | 3.20 | All nine saved scratch hashes match. Compared the full exact degree-seven data and six modular tables coefficient by coefficient to the new replay, including both degree-eight samples. |
| [rerun.py](review/rerun.py) · [log](review/rerun.txt) | 48.45 total script time | Disposable copies. Pilot, shim controls, jet orders, variations, top weight, three degree-seven reductions, final system and both degree-eight reductions. Timing lines excluded in the two timed transcript comparisons. |

`git ls-files` confirms all 42 original M179 files including the generators, [hash list](scratch_sha256.txt), transcripts and system, and the cited M23, X28, X87 and strategy sources. Scratch JSONs are ignored caches. I verified the existing M179 hashes and independently regenerated the mathematics, skipping a repeat of the 3057 s pure-Python full build. Its command is in [NOTES.md](NOTES.md#L15). The project interpreter worked in this session. The shim reruns used it with the lane's shim on the import path. The new review files are left uncommitted for the orchestrator.

## Relation to the graph

No dictionary is needed for this repository lane. The hierarchy and exporter are [5b666e97](../../knowledge/graph/5b666e97.md) and [a6ca8763](../../knowledge/graph/a6ca8763.md). The following is proposed text for [e8042d77](../../knowledge/graph/e8042d77.md), with a new side result for the level-5 restrictions.

**Existing local lemma, stronger evidence · ACCEPTED, exact.** In X28 Theorem B with the particular $\phi$-independent $\beta$, $I_0=0$, $B_0=\eta=1$, $\nu\ne0$, consider an algebraic lower orbit through physical level 4 at a curvature pole with $x=-\sigma,z=(\tau_f-I_2)/\nu$ bounded and $L=k'/(\nu k^2)\to J/(2\nu)$, $J^2=-1$. In the generated orbit field $t=1/k$ is a uniformizer, $s-s_0=2Jt+O(t^2)$, and the positive speed and spin resonances are respectively $1,2$ and $2,3$. The first compatibility is M179 lemma §4. Evidence M179 verdicts 1–2, X87 [review 2 verdict 5](../X87/REVIEW_2.md#L126) and [Q5 verdict 13d](../../rounds/R22/strategy/REVIEW.md#L256). Q5 already accepted the local conclusion. M179 adds exact signed evidence. The full three-type classification retains its earlier grade.

**New restriction and verified finite system · ACCEPTED, exact.** In the same setting through physical level 5, for complex profiles and either speed sign, $[t]L=0$ and $2x(0)^2+1=0$. All eight normalized rows through degree seven agree with X87's table after jet pivots and before residual constraints. At seven the remaining profile equations solve for $b_{20},c_{30},c_{21}-c_{03},c_{12}$ in coordinates $K=b_{02}-2b_{20}-\mathrm{pp}/2$. At eight a single additional equation fixes $[t^2]L$ with pivot $\nu x(0)/4$, retaining $I_4$. For real profiles already at seven $b_{11}=0$, $c_{21}=c_{03}$ and $z(0)$ is real. The complete substitutions in M179 `review/through8.json` characterize this finite jet test. Evidence M179 verdicts 2–5, `exact_all.txt`, X87 `fast_pole.py`, Q5 `review/rows.py` and M179 `review/{replay,disk_check,eliminate}.py` with transcripts. No exclusion of every fast pole.

The control is known from S6 and Q5. The modular checks add evidence only. The extrapolation in verdict 6 merits no graph assertion.

## What it answers

The brief targets a genuine gap in R22. [121e6f10](../../knowledge/graph/121e6f10.md) leaves varying curvature. On an algebraic orbit that entails some curvature pole. The bounded-speed exclusions [7beb21a4](../../knowledge/graph/7beb21a4.md) and [eff94faa](../../knowledge/graph/eff94faa.md) have bounded $k'/(\nu k)$, whereas here it grows like $Jk/(2\nu)$. The distinction matters even with real profiles. The brief's three requests are answered after the corrections above. The conic shows why the physical level matters.

The surviving jets need more equations and continuation. No argument forces a fast pole. Divergent spin, unbounded tilt, the complete valuation split and [transcendental orbits](../../knowledge/graph/0b7ac780.md) remain separate. [R6_p](../../knowledge/graph/c94dfb8a.md) and [Question 1 with pressure](../../OPEN_QUESTIONS.md#L25) remain open. Other branches, resonant homogeneous modes and global closure receive no new test here.

## Open questions and next steps

1. On the two tilt branches of `through8.json`, do physical level-5 rows at degree nine constrain $Z_2,Z_3$ or force a profile relation? Start with real profiles and the unit pivots above. Keep the complex version as a separate test.
2. Can any remaining jet pass physical level 6? By [f485e47f](../../knowledge/graph/f485e47f.md) and $h=t^2$, fresh level-5 constants can first enter $C_{43},C_{42},Q_4$ no earlier than degrees $10,11,12$ respectively since $x,z,D_sx$ are bounded. Compare these coefficients with the level-6 rows of [384b89d8](../../knowledge/graph/384b89d8.md) before a large elimination.
3. If formal solutions persist, can their poles and the required conjugate places for real profiles belong to one algebraic lower orbit? The degree-seven combination $c_{12}+6c_{30}$ fixes the same $Z_0$ at every such fast pole for a fixed real profile.

## Tools and techniques

The useful additions are the denominator-free degree-seven row combination, the $c_{12}$ pivot, and the joint use of the cubic profile equations for reality. The [disk check](review/disk_check.py) groups Euler monomials by their jet factors and collects each regular coefficient before substituting solved jets. This gives a small independent check for the next table. The M23 determinant truncation is useful when the unfiltered disk product exceeds memory.
