# M293 review: hypothesis (K) with shear

Referee (Opus 5.5), 20 Dec 2026, cores 10–11. Read: BRIEF.md, BRIEF_NOTES.md, NOTES.md, INBOX.md, result.md, the engines
(local.py, loc2.py, cplx.py, reality.py, bounded.py, partner34.py, cluster/gb_job.py), and the inputs X158 places.md,
theorem.md §§1–3, algebraicity.md, X151 spin.md, level5.md, mixed.md (Theorem K), M278 §3.5 and REVIEW verdicts 13–14,
X85 constant_curvature.md, X162 cartesian.py. My scripts and logs are in `swarm/M293/review/` (not committed).

**Summary.** (K) is not proved, and the lane says so. Its reduction of (K) to a short list of local computations is
sound. The decisive new computations reproduce, and I re-derived the main ones with a second engine that shares
nothing with the lane's code after the disk equations:
- X162's Cartesian rows (an independent exporter), with $j_2$ free and the cubic kernel added;
- the pairs entered as oscillators, not through X158 (2);
- my own series and my own elimination.

Two checks do not depend on the cluster:
- **The rows.** With $j_2$ free, X162's six reduced rows are *identical* to the X151 rows that every M293 engine uses.
  The pair parts are exactly X158 (1), and they contain no $j_2$.
- **The ratio −1 slices.** The ratio −1 divergent-spin place with third harmonic and shear, real $g$, is the unit ideal
  through order 6 over $\mathbb Q$ at eight slices in my engine: $g=1/3,-3,7/5,-1/7,-1,-1/13,-29/16$, and $g=-1/4$ with
  the half-integer branch. It is also the unit ideal over $\mathbb Q$ at $g=-1/6$ (264 s), where the lane had only
  mod-$p$ answers.
- **Section 3.3.** My engine confirms the bounded $r=-3/4$ data ($X_{4/3}=0$ when $j_2\ne0$). With X151's partner
  equations it excludes the fast and both linear-tilt partners.

The cluster jobs decide only the generic real $g$ (isolated special values off $\Lambda$). Non-real $g$ needs
$j_2=n/4$ exactly. I accept that corollary, but non-real $g$ is still open as a family.

## Verdicts

| # | Result (hypotheses, scope) | Grade | Evidence | Missing for the next grade |
|---|---|---|---|---|
| 0 | **The system.** On a cubic-first P5 solution with shear, the particular rows $Q,C,M,N,A,B$ with $j_2$ free are X151's rows (`load(3)`). The pair parts of $N,A,B$ are X158 (1) and contain no $j_2$. The chart forms of $N,A,B$ in result.md §1 ($E_m$, the $B$ formula) follow from them. | **ACCEPTED** (exact, two exporters) | `review/rows_x162.py` → `rows_x162.txt`: X162 `raw(4, plateau=False)`, reduced, against X151's rows; residual 0 terms for all six rows (3 s). `review/pairs_x162.py` → `pairs_x162.txt`: X162 with $j_2$ free and the transported cubic kernel; pair parts minus X158 (1) = 0, and no $j_2$ in them (1 s). I derived the $B$ formula and $E_m=z^{-m}\exp(-m\int w\,dz/z)$ by hand from (2); `local.py`/`loc2.py` `targets()` match term by term. | — |
| 1 | **(a), slices.** At a logarithmic place with $r=-1$, divergent spin, third harmonic, $H\ne0$, real $g$ ($b_{11}=0$, $c_{03}=c_{21}$ by reality): there is no formal solution through order 6. This holds for every rational slice tested: $1/3,-3,-2,-1/3,1/7,1/2,2,5,-5/7,3/11,-29/16,5/7,-2/9$, and $g=-1,-1/7,-1/13$, the roots of $2g^2+21g+2$, and $g=-1/4$ in $z^{1/2}$ (both branches). | **ACCEPTED** at these values (exact) | Second engine `review/ind.py` (X162 rows with oscillators $a_3,b_3,c_3,d_3$ as $\tfrac12(c_\pm\phi_m^{\pm1})$, $D\phi_m=mSn\phi_m$; own series and elimination; all equations through order 6, guards $j_2\ne0$, $n\ne0$). Unit over $\mathbb Q$ at $1/3$ (160 s), $-3$ (184 s), $7/5$ (266 s), $-1/7$ (506 s), $-1$ (6 s), $-1/13$ (234 s), $-29/16$ (24 s): `review/ind_*_L6.txt`. At $g=-1/4$ in $s=z^{1/2}$ through $z^6$ (`review/ind2.py`), unit in 212 s (`ind2_m1_4_den2.txt`); this contains the brief's profile point. At $1/3$ and $-1/7$ my order-zero shear formula ($j_2$ in terms of $U_1$) equals the lane's $H$. Lane engine rerun: $1/3$ (`elim.py`, 8 s); new slices $2,7/5,-9/4,11/3$ (`batch.py`, 40 s); $-1/4$ den 2 (7 s). Every value is identical. The other listed values were run by the lane's engine only, but the two engines agree wherever both ran. The field $2g^2+21g+2$ ran only in the lane's number-field mode. | A second engine on the field $2g^2+21g+2$ (optional). |
| 2a | **(a) at $g=-1/6$:** no formal solution through order 6. | **ACCEPTED** (exact) | My engine: unit over $\mathbb Q$ (264 s, `review/ind_m1_6_L6.txt`) and mod 32003 (8 s, `ind_m1_6_L6_p32003.txt`). Lane engine: unit mod two or three primes (`out/batch_modp.txt`); over $\mathbb Q$ it gave no answer in 400–1500 s. | — |
| 2b | **(a) on $6g^2+115g+10=0$ and $2g^2+61g+5=0$:** unit mod two or three primes. | CLAIM | `out/batch_quad.txt` (lane engine, number-field mode). Not rerun. | Over $\mathbb Q(g)$ (a cluster job, or `ind.py` with a number-field coefficient ring). |
| 3 | **(a), generic real $g$.** No such place for any real $g\notin\Lambda$. | open (cluster) | Symbolic system `out/sym_real_6.json` (M3 M4 M5 M6 B6 and L1; I checked that none contains $S$ or $n^{-1}$, so both signs of $J$ are covered). At four fixed $g$ it gives the slice answer (`out/gb_test`). | The five cluster jobs; see "What the cluster jobs settle". |
| 4 | **First non-integer exponents at $r=-1$ with shear and pairs**, at any order: only $3/2$ ($g=-1/4$) and $3/5$ ($g=-1$). The $3/5$ branch dies at $6/5$ as in X151. | **ACCEPTED** (argument) | $H$ and the pair enter one order or more above the leading face. So at a first non-integer $R$ the homogeneous system is X151's ($H$-free, pair-free), and X151's minor gcd lists all roots. The pair term in $z^4N$ has exponents $1+$(state exponents), never $R$. At $6/5$ neither $H$ ($\ge 8/5$) nor the pair can enter. | — |
| 5 | **(a′) Non-real $g$, order one (exact).** Reality of $\Delta,c_{30},d,H,b_{20}$ forces $b_{11}=\pm3b$, $P=g/(2g+1)$, $H=1/4$, $d=-9\,\mathrm{Re}\,g-\tfrac12$ and $W$ explicit. The reality system is nonsingular ($\det=b^2|2g+1|^2/4$). **Corollary: a non-real place needs $j_2=n/4$.** It also needs $d=3\Delta+1$ and $W,b_{20}$ fixed by $(\Delta,b_{11})$. | **ACCEPTED** | By hand: with $t=P(2g+1)-g$ one has $d=t/2-9a-\tfrac12$, so $t\in\mathbb R$; $4H=t(2g-1)+1$, so $t=0$. My engine reproduces the order-one inputs with $b_{11}$ complex at $g=1/3,-3,7/5,2,-1/5,5/2,3/7,-7$ (`review/ind_o1.py` → `ind_o1.txt`): $\Delta$, $d$, $4H$ and $72b_{20}$ all agree with X151 spin.md. `reality.py` rerun identical (1 s). | — |
| 6 | **(a′) Non-real slices.** Unit ideal through order 6 at 17 slices $g=a+ib$ (order 5 is enough at six of them). | CLAIM (exact, one engine) | Lane engine rerun at $1/3+i/2$ and at a new slice $2/5+3i/7$: unit (6 s, 5 s). The complex mode of `loc2`/`cplx.py` is not cross-checked by my engine. The ring $\mathbb Q[S,g]/(S^2+1,(g-a)^2+b^2)$ is not a field, but a failed inversion would raise; none did. | A second engine in complex mode. The family itself is **open** (lane: heuristic). |
| 7 | **(b) Bounded places with $m=3$.** Only $r=-3/4$: bounded $r=-1$ would need $h^{1/2}$ in $h^2N$, and $r=-1/2$ has $e=6$. | **ACCEPTED** (argument) | At $r=-1$: $u\sim h^{\pm1/2}$, so $E_3\sim h^{-3/2}$, while the state's exponents lie in the semigroup of $\{1,3/2\}$ (X151 level5.md determinant). | — |
| 8 | **(b) At a bounded $r=-3/4$ place with $j_2\ne0$:** $E=-1/4$, $c_{30}-c_{12}=1/16$, and $X_{4/3}=0$. | **ACCEPTED** (exact, two engines) | Second engine `review/indb.py` (X162 rows, own $h^{1/3}$ series): order 0 gives $b_{02}=b_{20}-1/4+Sb_{11}$ and $c_{30}=c_{12}+1/16+S(c_{03}-c_{21})$. The resonances are $X_{4/3}$ and $V_2$. Riccati, $Q$, $C$, $M$ through $h^{8/3}$, with $j_2\ne0$ and $X_{4/3}\ne0$ added, give the unit ideal (2 s, `indb_8.txt`). This needs only the lower rows. Lane rerun `bounded_small.py 3` gives the printed $M_{4/3},M_{8/3}$. | — |
| 9 | **(c) No ordinary pole of $k$ beside a bounded $r=-3/4$ place** ($m=3$, $H\ne0$). The partners are fast ($H=-65/48$), linear $Y^2=-1/9$ ($H=-245/432$) and $Y^2=5/583$; linear tilt with divergent spin falls under X151 Theorem K. | **ACCEPTED** for the three computed types (exact; bounded side two engines, partner side X151's accepted partner equations). Theorem K step: **accepted in outline** | Rerun `partner34.py 4 0,1`: unit for both linear types (5 s, 13 s). I recomputed the three pinned $H$ from X151's table (2) and the shifts $-H/5$, $H/3$ (and X153 `fast_space.py`'s $c_{30}$ formula). The partner equations use $N$ at order 2 of $z^7N$, where the bounded pair change first enters at $z^7$. **Theorem K with the pair:** it uses $B_1$, $N_{1,2,3}$, $A_3$; the pair enters $z^{10}B$, $z^7N$, $z^8A$ only from orders 9, 7, 8. It carries $R=j_2/n$. **Hybrid check:** my bounded side (`indb.py` engine, with $X_{4/3}=0$ from item 8) plus X151's partner equations, exactly as `partner34.py` forms them. Fast type through $h^5$: unit over $\mathbb Q$ (244 s, `review/hybrid.py` → `hybrid_15.txt`). Linear types through $h^4$: unit (18 s, 66 s, `review/hybrid_lin.py` → `hybrid_lin_12.txt`). | A partner-side engine independent of X151 (Infinity chart); Theorem K rerun with the pair. |
| 10 | **$m=1$: (K) holds with shear** (data on the $\lambda=2$ conic). | **accepted in outline** | Checked: (P1) takes $H$ from $C_0$ (`bounded5.pilot`), not from $N$. At $r=-1,-1/2$ the first harmonic enters $h^2N$ only at $h^{3/2}$, $h^1$; (P1) uses $h^2N$ at $h^0$. "Excluding mixtures" uses $Q,C,M$ at the bounded pole and $N$ below $z^7$ at the partner, and carries $H$. Divergent places are excluded by $N_1=-\tfrac{2i}5g^2H/n\ne0$ against a start at order 3 ($r=-1$), by $e$ ($-3/4$) and by item 11. | Theorem A with shear (item 13). |
| 11 | **Ratios $-2/3$, $-7/16$** ($m=1$, since $e>4$ for $m=3$): excluded as in X158 L §4. | **ACCEPTED** (argument) | $g=(9r+4)/2$ and the indicial minors come from $H$-free leading faces (M278 verdict 13). The required $z^{5/2}$, $z^{12/7}$ in $N/k^4$ cannot occur. | — |
| 12 | **X85 transfer** (constant curvature with a cubic pair and shear: $k,\tau,\sigma$ constant, no pair). | **accepted in outline** | X85's theorem is "for all profile constants" with $j_2\in$ `PROFILES`. X158 T §2 uses the pair only through $\delta Q_4=O(X)$ at poles of $X$, which is $j_2$-free (item 0). | — |
| 13 | **Theorem A with shear** (lower state algebraic over $\mathbb C(k)$). | CLAIM (by reading) | X153 `horizon.py` keeps $j_2$ inside the profile combination. X158's Theorem-A scripts never set $j_2=0$ (grep: only `conic.py`, `curl_check.py`, `logarithmic.py` mention $j_2$). The hypothesis "N a finite Fourier residual" holds with shear by item 0. Not rerun. | Rerun X158's `check_mixed`, `secondary`, `audit` with an assertion that $j_2$ stays symbolic. |
| 14 | **The reduction of (K):** (K) holds once (a) for all real $g$, (a′) at $j_2=n/4$, the two quadratic fields of item 2b and Theorem A with shear are settled. For $m=3$ the data then lie on the $\lambda=4/3$ conic with an index-three pair. | **accepted in outline** | The case split by $m$ and by place type is complete (X158 §§2–3, M278 audit; leading faces $H$-free). The period argument and the regularity of $G,f$ are $H$-free: X158 §5 uses Riccati, X151 §1 places and Fourier periods. | Items 2b, 3, 6 (family), 13. |
| 15 | Incidental: $B_5+\tfrac25M_3=-\tfrac2{4095}g(g+1)(7g+1)(13g+1)L_1$; the resultant cores 1909/1863/2968; the exceptional set $\Lambda$. | CLAIM | Not rerun. $\Lambda$ is the list of inverted factors in `sym_real_6.json`; the slices at $\Lambda$ do not depend on it. | — |
| 16 | Brief's first test: the order-5/2 profile point $(g,P,W,H)=(-\tfrac14,-\tfrac5{14},-\tfrac{59}{56},\tfrac{25}{112})$. | superseded | The $z^{1/2}$ run at $g=-1/4$ (item 1) contains it and is the unit ideal. | — |

## Errors and overstatements

- `result.md` line 21, "(a) The configuration M278 left open is **locally impossible for real $g$**." What is
  established:
  - impossible at every rational $g$ tested, and at $g\in\{-1,-1/7,-1/13,-1/4,-1/6\}$ (over $\mathbb Q$ at $-1/6$
    only through this review) and at the roots of $2g^2+21g+2$;
  - unit only mod primes on the two other quadratic fields;
  - open for generic real $g$ until the cluster answers.

  The sub-bullets say this, but the bold line should read "**locally impossible at every real $g$ tested**".
- `result.md` line 12, "$m=1$: (K) holds with shear … There is no new gap." This rests on Theorem A with shear, which
  was read and not rerun. Better: "no new computational gap; it rests on Theorem A with shear (read)".
- `result.md` §1 calls the pair identities "exact constraints"; that is right. NOTES "Plan" item 1 calls Theorem A with
  shear "weak evidence: reading", which is also right. No error was found in any computation.

## Relation to the graph

Nothing in the graph is contradicted. M278's Theorem 1 and (K) (M278 REVIEW, open question 1) are not yet in the
graph. These results attach to them and to the following facts:
- `ad58b373`: X158 L, which has zero transform derivatives;
- `40380b5f`: Theorem A;
- `8760daf8`: the places of X151;
- `121e6f10`: X85.

The disk of `b29712d1` uses zero transform derivatives with transport. These results live in M278's jet setting,
where $j_2\ne0$ coexists with a cubic pair through P5. Proposed new entries:

1. **Rows with shear and a cubic pair, second exporter** (attach to `b29712d1` as evidence).
   - Statement: X162's Cartesian disk with $j_2$ and $c_{03}$ free gives reduced $Q,C,M,N,A,B$ identical to X151's.
   - With the transported cubic kernel added, the pair parts of $N,A,B$ are exactly X158 theorem.md (1) and contain
     no $j_2$.
   - Grade: exact, ACCEPTED (two exporters).
   - Files: `swarm/M293/review/rows_x162.py`, `pairs_x162.py` and their `.txt` outputs (to be committed by the
     merge).
2. **No ratio −1 divergent-spin place with a third harmonic and shear, at the tested real $g$** (partial).
   - Setting: a cubic-first P5 solution with $H=j_2/n\ne0$, at a logarithmic place with $T/k\to t$, $g=t^2$ real
     ($b_{11}=0$).
   - Statement: Riccati, $Q,C,M$ and the three pair identities of X158 (2), imposed as formal series in $z=t/(nk)$,
     have no solution through order 6, for each of these $g$:
     - $1/3,-3,-2,-1/3,1/7,1/2,2,5,-5/7,3/11,-29/16,5/7,-2/9,7/5,-9/4,11/3$;
     - $-1,-1/7,-1/13,-1/6$, the roots of $2g^2+21g+2$;
     - $-1/4$, including the $z^{3/2}$ branch.
   - On $6g^2+115g+10=0$ and $2g^2+61g+5=0$: unit mod primes only (CLAIM).
   - Non-integer first exponents occur only at $g=-1/4$ ($3/2$) and $g=-1$ ($3/5$, excluded at $6/5$).
   - Grade: exact, ACCEPTED at the listed values. Two engines at $1/3,-3,7/5,-1/7,-1,-1/13,-29/16$ and at $-1/4$
     with its $z^{3/2}$ branch. At $-1/6$: referee engine over $\mathbb Q$, lane engine mod $p$. Elsewhere: lane
     engine.
   - Open: all real $g$ (cluster).
   - Files: `swarm/M293/result.md` §2, `out/batch_*.txt`, `out/loc2_quarter_den2.txt`, `review/ind_*_L6.txt`,
     `review/ind2_m1_4_den2.txt`.
3. **A non-real divergent-spin place of ratio −1 forces $j_2=n/4$.**
   - Statement: at such a place with real profiles and a third harmonic, $g=a+ib$ with $b\ne0$ forces $P=g/(2g+1)$,
     $j_2=n/4$, $d=-9a-\tfrac12=3\Delta+1$, and $W$, $b_{20}$ fixed by $(\Delta,b_{11})$.
   - Grade: exact, ACCEPTED.
   - Files: `result.md` §2.4, `reality.py`, `out/reality.txt`, `review/ind_o1.txt`.
4. **Bounded $r=-3/4$ place with shear.**
   - Statement: at a bounded logarithmic place of ratio $-3/4$ with $j_2\ne0$, $E=-1/4$, $c_{30}-c_{12}=1/16$ and
     $X_{4/3}=0$ (lower rows only).
   - Grade: exact, ACCEPTED (two engines).
   - Beside such a place with a third harmonic, no fast or linear-tilt ordinary pole of $k$ occurs (types
     $Y^2=-1/9$, $5/583$). Grade: exact, ACCEPTED (bounded side two engines; partner side X151's partner
     equations).
   - The fourth type (linear tilt with divergent spin) is excluded by X151 Theorem K, whose orders the pair does not
     reach: accepted in outline.
   - Files: `result.md` §3.3, `bounded.py`, `partner34*.py`, `out/partner34*_*.txt`, `review/indb_8.txt`,
     `review/hybrid_15.txt`, `review/hybrid_lin_12.txt`.
5. **(K) with only the first harmonic holds with shear** ($\lambda=2$ conic): accepted in outline, conditional on
   Theorem A with shear (read).
6. Update to M278's (K) when it is merged:
   - (K) reduces to the items in Open questions 1–4 below;
   - the configuration M278 left open (ratio −1, divergent spin, third harmonic) needs no global (J1)–(J4) step: it
     dies locally at every slice tested.

## Open questions

1. **(a) for all real $g$.** Is the ideal of `sym_real_6.json` (with the guards $H$, $y=n^4$, $\lambda(g)$) the unit
   ideal over $\mathbb Q$? This is the cluster job `gb_real_q`.
2. **Non-real corner.** At $j_2=n/4$, $P=g/(2g+1)$, $d=-9\,\mathrm{Re}\,g-\tfrac12$ and $W(a,b)$, is the order-6
   system the unit ideal for all $(a,b)$, $b\ne0$, off finitely many curves? On which curves must one slice?
3. **The two quadratic fields exactly:** $6g^2+115g+10=0$ and $2g^2+61g+5=0$. The case $g=-1/6$ is settled
   (item 2a).
4. **Theorem A with $j_2$ symbolic:** X158 `algebraicity.md` with an explicit check that no step sets $j_2=0$.

## What it answers

- **The brief's question.** It asked for a proof of (K) or (K$_{\rm closed}$), or a counterexample. Neither came. What
  came is a precise reduction, and the configuration M278 could not handle (third harmonic at ratio −1) turns out to
  be locally rigid. The brief expected a local contradiction to be unlikely there (M278 §3.5); the lane found one at
  order 6.
- **The premise.** The brief was right to list the unaudited items next to the three named steps; three of them
  needed new work, namely L §5 with $H$, the bounded $r=-3/4$ data, and the non-real $g$. It was also right to allow
  (K$_{\rm closed}$), though the lane did not need periodicity.
- **Literal jets (my reading, not a graded claim).** No step of the reduction uses (R4) or (R5$_0$). Everything is in
  Riccati, the P4 rows and $C_{42},C_{43},Q_4$. So the reduction holds for literal P5 cubic-first jets with shear as
  well. That matters if the user ever revisits the literal notion (M278 Proposition 2 concerns only quadratic pairs).
- **For Theorem 1 (strict).** If Open questions 1–4 close, (K) holds, and Theorem 1(b) is exactly $\Gamma_0$,
  $\Gamma_1$, $\Gamma_3$ plus the two non-closing $\lambda=4/3$ points. The arithmetic of meeting angles (M292) and
  M294 (done) remain.
  - Cases still open now: non-real $g$ at the single shear $j_2=n/4$; real $g$ at isolated values off the tested set;
    the two quadratic fields exactly; Theorem A with shear.
  - For a counterexample, all of these are codimension $\ge1$ in profile space. The non-real case is codimension 4.

## What the cluster jobs settle

All five solve the same ideal: `out/sym_real_6.json`, equations M3 M4 M5 M6 B6 and L1, unknowns $R,W,A,y=n^4,P,g$,
guards $H\ne0$, $y\ne0$, $\lambda(g)\ne0$. None of them touches non-real $g$, $\Lambda$, Theorem A or §3.
- **`gb_real_q` (33844849, Singular, char 0).** A `[1]` proves item 3 exactly: no place for any $g\notin\Lambda$
  with $b_{11}=0$, which covers all real $g$. Together with items 1 and 2a, (a) is then closed except on the two
  quadratic fields of item 2b (mod $p$ only).
- **`gb_real_p` (33844568 at 65521, 33844570 at 49157).** `[1]` at both primes is the same statement at CLAIM level
  (unit mod two primes). It would not by itself change the graph.
- **`unit_msolve` (33844572, 33844573).** The same CLAIM from a second solver, which is a useful cross-check of the
  Singular run. It was never tested to an answer on the workstation, so failure modes are likely.
- **NOT UNIT** from any job does not show that a place exists, because only six of the equations are used. The
  leading terms then name the $(g,P)$ component to slice with the full system (`batch.py`, or my `review/ind.py` at
  rational $g$).
- **When results arrive**, check that the job read the committed `sym_real_6.json` (sha256), that the code is the
  committed `gb_job.py`/`unit_job.py` (the commit is logged at start), and that `RESULT` is read from `lead(G)`.

## Tools and techniques

- **Pair identities as exact series constraints at a place.** On cubic-first solutions $N$ lies in
  $\ker(D^2+n^2)(D^2+9n^2)$, with $DN=nA$ and the $B$ identity. At a logarithmic place this gives four constraints per
  order and only three new amplitudes. It replaced X151's global compact-curve argument by a local contradiction.
  The same device applies to any transported pair of known frequency (quadratic pairs, quartic pairs at P6).
- **Reality at a complex place pins global constants.** The order-one profile values are real, which forced $H=1/4$
  here. It is cheap and decisive and worth trying wherever a complex place carries several real profile formulas.
- **A second engine for local places** (`review/ind.py`, `review/indb.py`). X162's rows with the transported kernel,
  the pairs as oscillators through $D$-eigenfunctions, plain truncated Laurent series, and greedy unit-pivot
  elimination. About 300 lines; a slice takes 0.1–8 minutes. It shares nothing with X151, X158 or M293 after the disk,
  and it is easy to move to other charts (`indb.py` is the bounded chart). Worth keeping as the standard cross-check
  for place computations.
- **X162 with $j_2$ free and the kernel added** is a one-second check of any claim that "the pair increments do not
  see $j_2$" (M278 `cubic_shear.txt`, now confirmed by another exporter).

## Important

- No accepted fact is shown wrong.
- The rows behind M278 §3.5, M293 and X151's shear formulas are now confirmed by a second exporter with $j_2$ free. The
  merge should record items 1, 3 and 4 of "Relation to the graph" as ACCEPTED, and item 2 as ACCEPTED at the listed
  slices.
- The headline "(a) locally impossible for real $g$" must not enter the graph unqualified until `gb_real_q` returns
  `[1]`.

## Next steps

1. **Non-real corner symbolic** (lane proposal, small). Take $g$ and $\bar g$ as independent symbols, substitute
   $P=g/(2g+1)$, $H=1/4$, $W(g,\bar g)$, $b_{11}=3S(\bar g-g)/2$ and the $c_{03}$ value, then compute a Gröbner basis
   through order 6 with pivot guards, as result.md §7 proposes. Slices take under 1 s, so this should be smaller than
   the real symbolic run.
2. **The two quadratic fields exactly** ($-1/6$ is done). `ind.py` can be given a number field the way `loc2` is.
   Short cluster jobs are an alternative.
3. **Finish the $(P,g)$ resultant route** (`biv5.py`, killed at the pause) as a workstation alternative to the
   symbolic Gröbner basis. Three polynomials in $(P,g)$ remain, and the gcd of two resultants in $P$ is a finite list
   of $g$ to slice.
4. **Theorem A with shear:** rerun X158's three Theorem-A checks with an assertion that $j_2$ is a free symbol
   throughout (cheap; closes item 13).
5. An independent partner-side engine (Infinity chart) would make item 9 fully two-engine. `ind.py`'s structure moves
   over directly.

## Reproduction (referee files, `swarm/M293/review/`)

```sh
SW_MEM_GB=3 swarm/sw run M293 swarm/M293/review/rows_x162.py      # rows: residual 0 (3 s)
SW_MEM_GB=3 swarm/sw run M293 swarm/M293/review/pairs_x162.py     # pair parts = X158 (1), no j2 (1 s)
SW_MEM_GB=3 swarm/sw run M293 swarm/M293/review/ind.py 1/3 6 0 900   # second engine, slice: UNIT (160 s)
SW_MEM_GB=2 swarm/sw run M293 swarm/M293/review/ind_o1.py 1/3        # order-one formulas with b11 (5 s)
SW_MEM_GB=2 swarm/sw run M293 swarm/M293/review/indb.py 8 600        # bounded r=-3/4: X_{4/3}=0 (2 s)
SW_MEM_GB=3 swarm/sw run M293 swarm/M293/review/ind.py -1/6 6 0 3300     # g=-1/6 over Q: UNIT (264 s)
SW_MEM_GB=3 swarm/sw run M293 swarm/M293/review/ind2.py -1/4 6 2 0 1200 # z^(1/2) branch at g=-1/4: UNIT (212 s)
SW_MEM_GB=3 swarm/sw run M293 swarm/M293/review/hybrid.py 15 1800 0     # fast partner: UNIT (244 s)
SW_MEM_GB=3 swarm/sw run M293 swarm/M293/review/hybrid_lin.py 12 900 0  # linear partners: UNIT (18 s, 66 s)
```
Logs: `rerun1.sh` and `rerun_*.txt` (lane engines); `ind_batch.sh` and `ind_*_L6.txt`; `ind2_m1_4_den2.txt`;
`ind_m1_6_L6_p32003.txt`; `ind_o1.txt`; `indb_8.txt`; `hybrid_15.txt`; `hybrid_lin_12.txt`.

I stopped two runs myself. Neither is a result, and both were redone:
- the first `hybrid_15.txt`, with $X_{4/3}$ left free, at $s^{12}$ for its size; the run with $X_{4/3}=0$ imposed is
  the one reported;
- a first $-1/6$ run, to reorder the queue.
