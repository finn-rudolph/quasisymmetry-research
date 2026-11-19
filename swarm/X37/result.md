Last updated 2026-11-18 23:25 by X37

# X37 — formulation benchmarks for (AX)

All (ii-a) statements below assume invariant vacuum jets, $k_0=1$, $s_0=0$, $g_0\ne0$. Write $r_j=\mathrm{nr}j$ and $y_j=\mathrm{ni}j$. A unit ideal with an inverse for $r_2$ excludes every jet with $r_2\ne0$ on the indicated domain over the algebraic closure of the tested field. Stage 11 imposes additional equations beyond stage 10.

**At stage 10, $r_2=0$ implies $y_2=0$ for every $h_0$ and every $g_0\ne0$ over each of the two tested algebraic closures.** With both parameters symbolic the bulk chart returned a unit in 153.941 s at 65521 and 156.107 s at 32009. The $h_0=0$ boundary also has an **exact certificate over Q**. Only the $r_2\ne0$ chart remains for the full modular (ii-a) on this domain. [Second-chart proof and certificates](second_chart_proof.md).

At the matched 180 s budget, the stage-11 chart rescaled by $r_2$ on $g=6,\ h\ne0$ reached degree 14 at 986 MiB. Native M27 reached degree 13 at 1210 MiB. At degree 13, the largest printed matrix used 4.69 times fewer entries in the rescaled formulation. Both long runs stopped at degree 16 under the local memory limit. This supports a bounded two-parameter cluster experiment. It leaves the symbolic $g=6$ first target open.

## Decided statements

| Line and hypotheses | Stage | Evidence | Result |
|---|---:|---|---|
| All $h$, all $g\ne0$, $r_2=0$ | 10 | **CLAIM**, 65521 and 32009 | $y_2=0$. The bulk units took 153.941 and 156.107 s at 1117.5 MiB. With $h=0$ and $g$ still symbolic the units took 0.024 and 0.022 s. At $16h+g=0$ the raw stage-5 equation forces $y_2=0$. |
| $h=0$, all $g\ne0$, $r_2=0$ | 10 | **exact** over Q, referee pending | $y_2=0$. The archived 1,020,180-byte Singular lift has nine nonzero multipliers, 478 terms. FLINT independently verifies the identity 1. |
| $g=6$, every $h$, $r_2=0$ | 10 | **CLAIM**, 65521 and 32009 | $y_2=0$. The normalized symbolic runs returned units in 1.242 and 1.280 s at 32 MiB, with both boundary cases covered below. |
| $g=-8h,\ h\ne0,\ r_2=r_3=0$ | 9 | **exact** over Q, referee pending | $y_2=0$. FLINT and Singular independently obtain a constant gcd from the same four integer equations. |
| $g=-8h,\ h\ne0$, first target $r_2$ | 11 | **CLAIM**, primes 65521 and 32009 | Unit ideal in 124.59 and 147.27 s, respectively, with 1491 MiB peak RSS at each prime. The independent historical M27 calculation excludes all such jets already at stage 10 at both primes. |
| $g=-8h,\ h\ne0,\ r_2=0$, $r_3$ free | 10 | **CLAIM**, same two primes | $y_2=0$. Native M27 unit in 37.617 and 43.636 s, respectively. After establishing $r_2=0$, run the $y_2$ target immediately. |
| $h=0,\ g=6$, first target $r_2$ | 10 | **CLAIM**, same two primes | First-target units in 0.572 and 0.556 s. With $r_2=0$, the complementary $y_2$ target also gave units in 0.019 and 0.022 s. These decide (ii-a) on the single omitted fibre. |
| $g=-8h,\ h\ne0,\ r_2=r_3=0$ | 9 and 10 | **CLAIM**, independent M27 engine at both primes | $y_2$-inverted units in 0.059 and 0.056 s at stage 9, and 0.075 and 0.074 s at stage 10. |

On $r_2=0$ the raw stage-5 equation reads $(16h+g)b_1=-g y_2$ with $b_1=s_1+y_2$. On $g=6$ invert $h(16h+6)b_1$, scale nonsymmetric coordinates by $b_1$, and eliminate $a_j$ through the T rows. This leaves 21 equations and one inverse in seven variables. At $16h+6=0$ the same identity gives $y_2=0$ directly. At $h=0$ we separately obtain the units in the table. Native M27, with $r_2=0$ appended and $s_1$ inverted, timed out at degree 23 after 180.21 s and 2179 MiB on its smaller domain $h(8h+6)(16h+6)\ne0$. There $(16h+6)s_1=-2(8h+6)y_2$, so the two target inequations are equivalent. M40 independently excluded stage-10 extensions on the entire $g=6$ second chart at 32003 and 65521. [M40's orbit checks](../M40/NOTES.md) · [Second-chart driver](secondary.sh) · [native control](runs/g6_second_65521_probe.txt).

Without appending either jet, native M27's stage-10 diagonal $y_2$ target was still at degree 13 after 180.11 s, with peak RSS 954 MiB (65521). The extra $r_2=0$ equation alone therefore changes the local outcome. The earlier independent $r_3$ jobs took 10 h 31 min and 8 h 22 min, respectively, for a target that (ii-a) does not require.

The characteristic-zero argument starts from the genuine stage-9 Cartesian export, verifies every unit pivot, and reduces the counterexample to four integer polynomials with a total of 69 terms. Three necessary univariate resultants have degrees 31, 33 and 51 after removing powers of the nonzero parameter. The first two have gcd of degree 8 and all three have gcd 1. The Singular checker detects an intentionally planted common root. The rational implication with $r_3$ free remains open. [Written proof](conditional_proof.md) · [archived equations](stage9_equations.json) · [independent checker](verify_resultants.py).

## First target at a fixed budget

Timings and RSS are benchmark CLAIMs from one run per entry. The default prime is 65521. All rows use cores 12–15, four threads, a hard 3 GiB address limit, exact F4 (`-l 2 -g 2 -m 2000 -v 2`) and a solver timeout of 180 s. The timings start at solver launch. Peak RSS is measured in MiB. The degree is the last selected F4 degree, including an unfinished selection. High input degrees can produce larger degrees earlier. Counts include inverse or saturation polynomials.

| Domain and formulation | Stage | Variables / equations | Seconds | MiB | Last degree | Answer |
|---|---:|---:|---:|---:|---:|---|
| $g=-8h$, native M27 | 10 | 11 / 31 | 180.11 | 1327 | 10 | timeout |
| $g=-8h$, $r_2$ chart | 10 | 8 / 22 | 180.09 | 1472 | 17 | timeout |
| $g=-8h$, dilation | 10 | 8 / 22 | 180.13 | 1217 | 9 | timeout |
| $g=-8h$, $r_2$ chart, 65521 | 11 | 8 / 49 | 124.59 | 1491 | 7 | unit |
| Same, 32009 | 11 | 8 / 49 | 147.27 | 1491 | 7 | unit |
| $g=6$, native M27, its three pivot guards | 10 | 11 / 30 | 180.10 | 1210 | 13 | timeout |
| $g=6$, $r_2$ chart, all $h$ | 10 | 15 / 40 | 180.12 | 1470 | 10 | timeout |
| Same, adding $(6-h)(6-3h)\ne0$ | 10 | 15 / 40 | 180.14 | 1741 | 10 | timeout |
| $g=6$, $r_2$ chart, all $h$ | 11 | 17 / 70 | 180.11 | 1499 | 10 | timeout |
| $g=6,\ h\ne0$, $r_2$ chart | 10 | 8 / 23 | 180.09 | 678 | 12 | timeout |
| Same, $r_2$-rescaled | 10 | 8 / 23 | 180.06 | 638 | 12 | timeout |
| $g=6$, identical M27 domain and inverse equations | 10 | 9 / 24 | 180.15 | 1353 | 10 | timeout |
| $g=6,\ h\ne0$, $r_2$ chart | 11 | 8 / 50 | 180.07 | 548 | 11 | timeout |
| Same, $r_2$-rescaled | 11 | 8 / 50 | 180.12 | 986 | 14 | timeout |
| $g=6,\ h\ne0$, rescaled necessary subsystem | 10 | 7 / 18 | 180.12 | 1124 | 14 | timeout |
| Same, necessary subsystem | 11 | 7 / 44 | 180.11 | 616 | 11 | timeout |

The first chart in `generate.py` sets $b_j=s_j+(j+1)y_{j+1}/2$, solves for the $y_j$ using the D rows, and solves for $a_3,\ldots,a_6$ using the named T rows. At stage 11 the same recursion solves the next coefficients. It checks that every affine pivot is an allowed monomial unit. On $g=6$ it needs only $r_2\ne0$ until the optional $h\ne0$ split. The rescaling divides the remaining nonsymmetric jet coordinates by $r_2$. M27 on $g=6$ assumes $h(8h+6)(16h+6)\ne0$. That final guard is exactly the one used for the identical-domain control. On the diagonal the native diagonal generator and our chart both need only $h\ne0$ in addition to the target. The degree-drop guard removes $h=2,6$ on $g=6$ and is already a unit on the diagonal.

At common degree 10 on $g=6$, the largest printed matrices were $6{,}074\times17{,}360$ for native M27 and $30{,}279\times70{,}627$ for the all-$h$ chart. Its stage-10 and stage-11 traces agree in 53 of the first 54 degree, selected-pair and matrix-size records. On the diagonal at common degree 13 the chart used $45{,}721\times62{,}188$, versus native M27's $167{,}191\times236{,}983$. Dilation reduced the diagonal input degree from 26 to 25. On $g=6,\ h\ne0$, rescaling reduced stage-10 input degree from 31 to 26. None of these three stage-10 line probes finished.

The two extended stage-11 runs on $g=6,\ h\ne0$ finished with SIGSEGV. The unscaled chart reached degree 16 with 73 pairs pending in 325.595 s at 2262 MiB. The rescaled chart reached degree 16 with 36 pending in 235.754 s at 2263 MiB. On the rescaled input every completed batch from degrees 10 through 15 added zero new basis elements. Native M27 added 118 elements in its last completed degree-13 batch. The largest printed native degree-13 matrix had $107{,}788\times203{,}261$ entries, versus $66{,}695\times70{,}077$ on the rescaled chart. These are measurements of progress, with no time-to-answer estimate on $g=6$.

The necessary subsystems omit equations involving the last real jet and reduce the remaining equations by earlier rows. Any counterexample must satisfy them. The stage-10 version dropped one row and used a largest degree-13 matrix of $28{,}549\times54{,}239$. At stage 11 it dropped two rows and still had 4,086 pairs pending at degree 11 when the time expired. Neither subsystem decided its target.

The archived stage-10 diagonal first target completed in 7 h 42 min using 172 GB at 65521, and 5 h 58 min at 32009. The archived M27 $g=6$ first target died at 2.0 GB after 507 s. Our M27 generator produced 28 raw equations with up to 5,479 terms of degree 29, matching its original generation log. PRIOR_ART.md records 3,302 terms in the separate 507 s reproduction. M25 variables on $g=5$ exceeded 3 GB in the solver after 177 s. These comparisons do not give a stage-10 time-to-answer ratio for the new chart. [Archived baselines](PRIOR_ART.md).

## Saturation controls

At $p=1073741827$ the $h=1,g=6$ calibration gave a unit in 0.186 s by adding an inverse and 1.017 s using `-S`. The independent M35/qslib generator and Singular also returned a unit on this fibre (48.52 s to generate, 2.15 s to solve). With $h$ symbolic, the inverse run timed out at 180.12 s and 1499 MiB. The matched `-S` run segfaulted at 4.74 s, with peak 194 MiB inside the degree-17 saturation kernel $38{,}760\times38{,}896$.

On the native M27 diagonal at $p=2147483629$, both formulations used the joint guard $h r_2$. A single explicit inverse reached degree 13 and timed out at 180.11 s, 837 MiB. Literal saturation crashed at 5.818 s, 111 MiB, inside the degree-15 kernel $48{,}621\times48{,}643$.

There is a reproducible implementation issue in this installation of msolve 0.11 under the tested exact settings. For $I=(xy)$ the program returns the unsaturated basis $(xy)$ under `-S` with final polynomial $x$, at both 1073741827 and 2147483629. The correct $I:x^\infty=(y)$ follows by cancelling powers of $x$ modulo the prime ideal $(y)$. Three additional known-answer tests also returned the unsaturated ideal with exit code zero. Use explicit inverses for decisions. [Test harness](check_sat.py) · [eight observed outputs](runs/toy_saturation.txt).

## Symbolic input and rational check

The stage-11 first chart for the two-parameter plane was generated locally at 65521 in 13.69 s with peak RSS 346 MiB using the cached M31 export. The strict input contains 49 jet equations and $h_0 g_0 r_2t-1$ in nine variables, with maximum degree 34 and 35,155 terms in the largest equation. Its 10,737,845 bytes have SHA-256 `55bb5c461a08380da8063ab7df36fd3b9acd252881c2e94eeb8f62e86e93d52b`. On this actual two-parameter first input, the 65521 local pilot timed out at degree 14 in 180.143 s with peak RSS 1504 MiB. The complementary stage-11 plane generator at the same prime produced 47 jet equations and a guard in eight variables, 1,567,284 bytes in 4.72 s at 88 MiB. For both plane charts, four evaluations independently reconstructed all 87 stage-11 raw residuals after reversing 21 affine pivots. The metadata is archived and the scripts regenerate both inputs. [Reconstruction results](runs/plane_reconstruction.txt).

For the full first chart on $g=6,\ h r_2\ne0$, the rational generator produced 49 stage-11 rows in seven variables before the inverse. Singular did not finish the rational basis/lift in 90 s. The whole probe took 96.03 s and 497 MiB. For the separate diagonal conditional at stage 10, a fresh Singular lift and FLINT multiplication verified an identity with 13 nonzero multipliers and 667 terms in 20.00 s. The smaller stage-9 resultant argument supplies the archived diagonal certificate. On the stage-10 normalized second chart, the rational Singular computations timed out after 100 s both for the two-parameter plane (193 MiB) and for $g=6$ (69 MiB). The separate $h=0$ exact lift completed and was independently replayed from disk. [Exact boundary proof](second_chart_proof.md). [Rational lift harness](rational.sh).

## Part (i)

For $a_0=0,\ k_0=1,\ g_0=6$ at $p=65521$, M25's native generator with both $h_0$ and $s_0$ symbolic finished stage 9 with eight conditions in 173.1 s. During stage 10 FLINT failed a 17,167,600-byte allocation under the 3 GiB address limit. The generator exited 134 after 220.90 s, with peak RSS 2758 MiB and no solver input. The reported pivot guards included $2h_0+s_0$, $h_0$ and $s_0$. The archived one-parameter control $(1,6,s_0)$ on $s_0(s_0+2)\ne0$ returned a unit at stage 10 at 65521 (68 s to generate, 132 s to solve, 651 MB, F4 degree 12). The new plane benchmark leaves (i) open. [Plane generator run](runs/i_g6_hs_gen.txt) · [native wrapper](part_i.py) · [line control](PRIOR_ART.md).

## Outstanding work

The remaining modular problem for (ii-a) with $g_0\ne0$ is the first chart $r_2\ne0$. Cluster request **X37/AX11R** was registered at 23:24 and is awaiting submission. Its generator targets the first chart with $h_0,g_0$ symbolic, $h_0g_0\ne0$, at stage 11. The other first-target boundary, $h_0=0$ and $g_0$ symbolic, is under independent investigation in M41/CEN3. M41's finite-field censuses detected no stage-10 rational point over $\mathbb F_{37}$ or $\mathbb F_{41}$; the symbolic unit calculations above are what exclude roots over algebraic closures. The local rational first-chart probe and the symbolic part (i) plane remain unresolved. [Cluster generator and request](cluster/README.md) · [M41's notes](../M41/NOTES.md).

## Reproduction

From the repository root run `bash swarm/X37/replay.sh recorded` for the compact logs and historical sources, `bash swarm/X37/replay.sh exact` to regenerate the four diagonal equations, run both resultant checks, and verify the archived $h=0$ rational identity, or `bash swarm/X37/replay.sh benchmarks` to rebuild the solver inputs and rerun the experiments serially. `swarm/sw run X37 swarm/X37/report.py --at-degree 13` displays the common-degree comparison. The per-run `*.probe.json` files contain the command, limits, sampled RSS and F4 matrix dimensions. The corresponding input metadata records its SHA-256. Unit records also retain the prime, the parsed constant basis and the SHA-256 of the solver output. Every msolve input uses qslib's checked writer. [Campaign scripts](replay.sh) · [timing and memory report](report.py) · [complete recorded table](runs/final_table.txt).

