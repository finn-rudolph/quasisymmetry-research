# X141 result — one analytic resonant QA torus in a filled nonsymmetric vacuum

**CLAIM, submitted for independent review.** [Proof](proof.md) with its [elliptic estimates](elliptic.md). For every round reference $0<a<1$ the construction gives a real analytic boundary for every sufficiently small nonzero amplitude of the even-in-$z$, $n=2$ seed. Its period-$2\pi$ harmonic Neumann field has $G=B\cdot\nabla |B|^2=0$ on that boundary, where $|B|$ varies. It admits no local Euclidean Killing symmetry even when the flux label is omitted. It continues to a slightly larger filled solid, with a regular closed center line, all lines closed, and the selected boundary an interior regular flux torus. Take constant pressure.

The answer to [Question 2](../../OPEN_QUESTIONS.md) is positive **under the literal angular definition**, subject to review. The helicity is $(1,0)$ and $\iota=0$. Symmetry on the leaf is parallel to the field. The finite two-term equation and the transverse symmetry field condition both fail there. This does not give quasisymmetry in a volume or with a pressure gradient. No regularity claim about an analytic dependence on amplitude is needed.

**Additional CLAIM.** For sufficiently small fixed $a$ the selected torus can be the *only* quasisymmetric flux torus in the slightly enlarged solid, even with a change of labels. [Proof §9](proof.md) uses a sign and a simple boundary zero for the first variation on one transverse section. This concerns these examples alone. General 2.a and 2.b remain separate questions.

## Main mechanism and review points

The moving-boundary formulation follows [S5](../../rounds/R21/strategy/strategy.tex) and the linear problem agrees with [Plunk and Helander (2018), §3.2](https://arxiv.org/pdf/1801.02990). The convergence argument here does not assume formal solvability or rely on the sampled singular values in the brief.

* [Proof §§1–3](proof.md) derives the physical shape derivative and solves every fixed toroidal frequency by an exact tridiagonal recurrence in a hyperbolic disk. If a forward coefficient vanishes, the earlier finite block is strictly diagonally dominant. The double tail root lies inside the unit circle.
* [Elliptic estimates (E1)–(E4)](elliptic.md) give the interior Dirichlet-to-Neumann operator up to an order-zero error on a full angular strip. Check complex translations of the entire solid chart and the dual estimate from the short collar extension.
* [Proof §§4–5](proof.md) treat unbounded frequencies by a bidiagonal model. Check the sign in (11) for the adjoint. The positive lower bound near $m\asymp n^2$ gives a right inverse controlling the difference $m v_m-(m+1)v_{m+1}$ in signed weighted coefficients. The new time normalization (6) makes the principal perturbation vanish at $s=\pi-iw$ on a strip of width $w$. Thus **the same difference** controls the coupled error in (14) on that edge. The opposite edge follows by $z$ reflection. The estimates retain the entire output of high and low inputs.
* [Proof §§6–7](proof.md) restore field-line coordinates and the time normalization after a normal Newton correction. The choice of inverse is allowed to depend on width. Check the extra mixed derivative norm in (16) and the transformation of $\partial_s D$ by $q'^2$. They bound the change of time caused solely by decreasing the width by $\delta$ by $O(|\epsilon|\delta)$. This prevents repeated reparametrizations from exhausting the strip.
* [Proof §8](proof.md) uses the first variation on a common inner solid for the field-only test. Analytic trace and zero normal data give Cauchy continuation. Reflection reverses the field and forces identity return, as in [X72 §5](../X72/lane/result.md). The enlarged section gives smooth nested levels up to the axis. In flux-normalized polar coordinates on the section, carried along the lines, one has $B=\nabla\psi\times\nabla\vartheta_B$ and $B^\flat=d\varphi_B$ with $\varphi_B=\chi$. This verifies the Boozer criterion directly.

The structural lesson, conditional on the proof, is that the concentration at the inboard equator leaves a surjective operator in the one-trace problem. Its free direction can seed an exact leaf. The analytic estimates exploit the added $z$ reflection and an adjustable time coordinate. Dropping that reflection or prescribing a second good torus is outside the estimates.

## Numerical check and limitations

**CLAIM, numerical, float64, internally checked.** [branch.py](branch.py) and [branch.txt](branch.txt). The computation uses a different formulation from the proof's iteration. It does not certify an exact example at a specified numerical amplitude.

Use the reference disk radius $r$ of proof §1 and physical azimuth $t$. Solve for a graph $r=1+\rho(s,t)$ and a harmonic potential $t+R^{-1/2}\sum c_{mn}y_{mn}(r)\cos(ms)\sin(nt)$, where $0\le m\le M$ and $n=2,4,\dots,2N$. The radial functions use the regular power series of §3. The shape has cosine modes in both variables and zero toroidal mean. A frozen linear right inverse solves the projected tangency equation up to $M$ and the $G$ equation up to $M-1$. The free projection onto the first kernel is fixed by a seed whose linear maximum graph displacement is the printed amplitude. This choice of free modes can differ from the analytic construction.

The checks use more radial terms (34 versus 24), new oversampled angles and unprojected physical quantities. The Hessian is evaluated using $x_i^T(\nabla^2\chi)x_j=\chi_{ij}-B\cdot x_{ij}$ and $G=2 B^T(\nabla^2\chi) B$. The symmetry screen uses six Cartesian translations and rotations and their brackets with **only the field**, sampled over full angular grids at $r=0.25,0.6,0.9$. The defect is the smallest singular value divided by the largest.

At $a=0.2$, seed $0.004$, the sampled maximum $|G|$ falls from $2.42\times10^{-7}$ at $(M,N)=(8,2)$ to $2.95\times10^{-17}$ at $(60,18)$. At the final resolution the sampled maximum $|B\cdot\nu|$ is $5.64\times10^{-18}$, the maximum $|\operatorname{div} B|$ is $1.21\times10^{-17}$, the range of $|B|$ is approximately $0.8333$ to $1.2500$, and the field-only ratio is $1.33\times10^{-3}$. Values at the roundoff floor have no relative accuracy claim.

**What failed.** With a $0.02$ seed, $a=0.2$ and 25 frozen iterations, $|G|$ decreases to $2.61\times10^{-10}$ at $(40,12)$ then rises to $5.26\times10^{-10}$ at $(48,14)$. This run gives no roundoff-level branch there. It is a test of that finite algorithm. There is no inferred obstruction to existence, and the analytic proof gives no explicit admissible amplitude threshold. The proof avoids assuming a frozen inverse is accurate at arbitrarily high frequencies.

Reproduce from the repository root with one thread.

```bash
SW_THREADS=1 swarm/sw run X141 swarm/X141/branch.py > swarm/X141/branch.txt
SW_THREADS=1 swarm/sw run X141 swarm/X141/branch.py --amp 0.02 --steps 25 --sizes 8 2 16 5 24 8 32 10 40 12 48 14 >> swarm/X141/branch.txt
sha256sum swarm/X141/branch.txt
```

Recorded SHA-256 is `2d0abe3c8caa3f76c22f5ace6ddf3e7a94fd3509598b806805f781ecfe415cc6`. Both commands finished. There are no unfinished runs or cluster requests.

## Next work

First, independent re-derivation of the moving inverse and width update, especially (E1), (11), (14), (17). I would budget 2–4 hours for a PDE referee with no cluster resources. A separate check of §9 should take under an hour. I did not pursue validated constants for a specified amplitude, the removal of $z$ reflection, or a general classification of two-trace solutions. For a numerical continuation beyond the small seed I would try a current-Jacobian solve in a moving chart, initially 2–4 hours on 4 cores and 3 GB. Transverse QS requires leaving this small closed-line class because the magnetic time period is a submersion on the disk.
