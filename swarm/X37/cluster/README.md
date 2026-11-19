Last updated 2026-11-18 23:04 by X37

# AX11R

Run the stage-11 invariant vacuum (AX)(ii-a) chart with both parameters symbolic, first at 65521. Keep $k_0=1$, $s_0=0$ and $h_0 g_0\ne0$. The primary target inverts $r_2$ and rescales all the other nonsymmetric jet coefficients by $r_2$. At the 180 s cutoff on $g_0=6$ this formulation reached F4 degree 14 with 986 MiB RSS versus degree 13 with 1210 MiB for native M27. At degree 13 its largest matrix had 4.69 times fewer entries. The extended run still crashed at degree 16 under the 3 GiB local address limit. The stage-11 diagonal first chart independently completed at two primes.

At 65521, from a cached raw export, the primary plane generator wrote 50 equations in 9 variables in 13.69 s at 346 MiB. The complementary plane generator wrote 48 equations in 8 variables in 4.72 s at 88 MiB. Every one of the 87 original stage-11 residuals was reconstructed at four deterministic assignments on each chart, reversing 21 affine pivots. The checked input hashes are in the two `plane_s11_*_65521.ms.meta.json` files under `swarm/X37/runs/`.

**Priority and resources.** Queue one primary experiment after current higher-priority jobs, on 32 cores, 380 GB, 24 h, preemptable. The solver limit is 82,800 s (23 h) and the remaining hour allows generation and linting. Use the repository's project Python with python-flint, and msolve 0.11. The generator recreates a missing M31 rational export in the X37 runs directory. Each command below is run from the repository root, in a separate allocation, through the existing shell-job wrapper.

```bash
bash swarm/X37/cluster/run.sh 65521 nr2
```

The driver invokes `qslib/cluster/gen_solve.sh` with exact linear algebra, a 2,000-pair cap, strict linting and the reduced basis. It regenerates `swarm/X37/runs/AX11R_p65521/L11_nr2.ms`. The inverse equation is $h_0 g_0 r_2 t-1=0$. A unit at one prime excludes $r_2\ne0$ on this domain over its algebraic closure. For a proper basis, retain it and eliminate to $(h_0,g_0)$ to distinguish isolated parameters from a component. A crash, empty output, memory kill or timeout leaves the target open. Please return generator metadata, the last 20 F4 selections, solver exit code, wall time and peak RSS.

On a primary unit at 65521, request the same first target at 32009 and the complementary target at 65521. Follow a unit on that complementary target with the second prime.

```bash
bash swarm/X37/cluster/run.sh 32009 nr2
bash swarm/X37/cluster/run.sh 65521 ni2_after_nr2
bash swarm/X37/cluster/run.sh 32009 ni2_after_nr2
```

The complementary generator sets $r_2=0$ and inverts $h_0 g_0 b_1(16h_0+g_0)$. Its stage-5 identity $(16h_0+g_0)b_1=-g_0 y_2$ identifies the target $y_2\ne0$. On $16h_0+g_0=0$ the same identity forces $y_2=0$. Two units in each chart would establish a two-prime stage-11 CLAIM throughout $h_0 g_0\ne0$. The whole $h_0=0$ line is separate. M41 is already investigating it. Every result from this request concerns stage 11.
