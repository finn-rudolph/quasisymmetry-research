Last updated 2026-11-18 23:24 by X37

# AX11R

Decide the outstanding $r_2$ target of invariant vacuum (AX)(ii-a) at stage 11, with both $h_0,g_0$ symbolic, $k_0=1$, $s_0=0$, and $h_0g_0\ne0$. X37 has already decided the complementary $r_2=0$ chart for **all** $h_0$, $g_0\ne0$ at both 65521 and 32009, at stage 10. Its exact $h_0=0$ conditional certificate also holds over Q. [Second chart](../second_chart_proof.md).

**Priority and resources.** Queue one primary experiment at 65521 after current higher-priority jobs. Use 32 cores, 380 GB and 24 h, preemptable, from the repository root through the existing shell-job wrapper. The solver timeout is 82,800 s (23 h) and the remaining hour allows generation and linting.

```bash
bash swarm/X37/cluster/run.sh 65521
```

The driver runs `qslib/cluster/gen_solve.sh` with the generator `python3 swarm/X37/generate.py --line plane --level 11 --form ratio_h --prime 65521 --out swarm/X37/runs/AX11R_p65521/L11_nr2.ms`. The generated file is its single target. It uses strict linting, exact linear algebra, a 2,000-pair cap and the reduced basis. The project Python needs python-flint. If the raw export is missing, the generator recreates it independently from the M31 equations and installs the completed cache by atomic rename.

The chart rescales the remaining nonsymmetric jet coefficients by the invertible $r_2$ and has the single inverse $h_0g_0r_2t-1$. At 65521 the generator produced 50 equations in nine variables in 13.69 s at 346 MiB after the initial raw export. The SHA-256 is `55bb5c461a08380da8063ab7df36fd3b9acd252881c2e94eeb8f62e86e93d52b`. On $g_0=6$ the chart reached degree 14 at 986 MiB within 180 s versus native M27 degree 13 at 1210 MiB. At common degree 13 the normalized matrix had 4.69 times fewer entries. The extended local run still failed at degree 16 under a 3 GiB address limit. The stage-11 diagonal first chart returned units at both primes. On the actual two-parameter first input, the local pilot at 65521 reached degree 14 and timed out at 180.143 s with 1504 MiB peak RSS. The pending-pair count was still increasing during its last degree-14 batches. This is an exploratory request.

A unit excludes $r_2\ne0$ on the specified parameter domain over the algebraic closure at that prime. If 65521 is unit, request the same run at the second prime.

```bash
bash swarm/X37/cluster/run.sh 32009
```

If the reduced basis is proper, retain it and eliminate to $(h_0,g_0)$ to find the parameter image. A crash, empty output, memory kill or timeout leaves the target open. Please return the generator metadata, final F4 selections, solver exit code, wall time and peak RSS. Two units would give the complete two-prime (ii-a) implication on $h_0g_0\ne0$ through stage 11. Its remaining first-target boundary at $h_0=0$ is already under investigation in M41/CEN3. All $g_0=0$ parameters lie outside this request.
