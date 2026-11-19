# Panel answer (Gemini 3.8 Flash)

This document provides six concrete, ranked approaches to resolve parts **(i)** ($s = 0$) and **(ii-a)** ($u_0''(0) = 0$) of Statement (AX), followed by a critical assessment of approaches to avoid.

---

### Summary of System Structure & Bottlenecks

1. **The Algebraic Core**: Stage 10 has 40 equations in 48 unknowns (kernel coordinates levels 3–10). After linear elimination, (i) has 9 variables (with 3 parameters); (ii-a) has 25 conditions of degree $\le 30$ in 8 unknowns ($a_2..a_6, s_1, nr_2, nr_3$) and 2 parameters $(h_0, g_0)$.
2. **The Mechanism (M32)**: The first-order translate along the axis is a tangent vector of the stage-9 scheme (re-centring). Stage 10 conditions on the stage-9 invariant variety reduce to $M(e) r(e) = 0$, where $M(e)$ is a $6 \times 6$ or $7 \times 7$ square matrix of odd equations against odd directions, invertible at invariant jets, and $r(e)$ has $(P + u_{11})$-component equal to $g_0 s$.
3. **The Bottleneck**: Full symbolic Gröbner bases over $\mathbb{Q}(h_0, g_0, s_0)$ stall at F4 degree 21 with $1.07 \times 10^6 \times 3.66 \times 10^6$ matrices because the 338 parasitic non-symmetric points of stage 9 are eliminated at stage 10 through massive, high-degree polynomial syzygies rather than low-degree linear pivots.

---

### Ranked Approaches

#### Rank 1: Pushforward / Resultant of the M32 Transverse Invertibility Matrix on the 0-Dim Stage-9 Scheme
*Target: (i) — Goal (a)/(b)*

- **Idea**: Bypass stage-10 Gröbner basis computation entirely. At stage 9, the system is 0-dimensional of degree 536 (5 equations in 5 unknowns over $\mathbb{Q}(h_0, g_0, s_0)$). By M32, stage 10 is consistent on this variety if and only if $\det M(e) = 0$ (since at invariant jets $M$ is invertible and forces $g_0 s = 0 \implies s = 0$). Statement (i) holds for all parameters if and only if the algebraic hypersurface $\{\det M(e) = 0\}$ contains no component of the stage-9 scheme that projects dominantly onto parameter space with $s \neq 0$. Compute the pushforward/norm of $\det M$ into $\mathbb{Q}(h_0, g_0, s_0)$ via the companion matrix / trace form of the 0-dimensional stage-9 ideal.
- **Why plausible for THIS system**: Slices of $\det M$ mod $p$ take only 20–25 s (M32). Working on a 0-dimensional scheme of degree 536 in 5 variables is well within the capabilities of `msolve` and `python-flint`, completely avoiding the $10^6 \times 3.6 \times 10^6$ F4 linear algebra step of stage 10.
- **First 1-hour test**: Using `swarm/M27/ax9_post.py` at a fixed rational slice $(h_0, g_0) = (1, 6)$, compute the Rational Univariate Representation (RUR) of the 536 roots using `msolve`. Evaluate $\det M$ on each root using `python-flint` to verify that $\det M \neq 0$ on all 338 non-symmetric points and that $\det M$ on the symmetric component factors directly into a non-zero constant times $s$.
- **Likely failure mode**: The univariate resultant of $\det M$ modulo the stage-9 ideal has estimated degree $536 \times 34 \approx 18,200$ in $s_0$, making direct symbolic interpolation over $\mathbb{Q}(h_0, g_0)$ heavy unless factored over primary components first.
- **Deliverable**: Exact elimination polynomial in $(h_0, g_0, s_0)$ proving that $V(\text{stage 10}) \setminus \{s = 0\}$ is empty outside an explicit algebraic discriminant locus.

---

#### Rank 2: Linearization and Minimal Regular Sequence Extraction for (ii-a)
*Target: (ii-a) — Goal (a)/(b)*

- **Idea**: On 79 random rational slices, stage 10 yields *exactly* the linear ideal of symmetric jets (mod $p$ and char 0). Thus, the 8 unknowns ($a_2..a_6, s_1, nr_2, nr_3$) vanish identically. The 25 conditions of degree $\le 30$ are heavily overdetermined (25 conditions for 8 unknowns). Linearize the 25 conditions at the origin $a_i = s_1 = nr_j = 0$ with symbolic $(h_0, g_0)$. Extract an $8 \times 8$ sub-Jacobian matrix $J_8(h_0, g_0)$. If $\det J_8(h_0, g_0)$ is non-zero as a polynomial (divisible only by known guards $g_0, h_0, 8h_0 + g_0$), the symmetric solution is an isolated, reduced zero for all non-guard parameters. Then, prove no other components exist by running `msolve` on these 8 minimal generators saturated by the guards.
- **Why plausible for THIS system**: Dossier K6/K23 proves that a "minimal generator subset (5 of 19)" succeeded before, and appending targets reduced runtimes from 6–10 h to $< 1$ s. The linear terms of the 25 conditions at the origin can be extracted instantly by truncation, requiring zero Gröbner basis steps.
- **First 1-hour test**: Extract the linear coefficient matrix ($25 \times 8$) of `ax9_post.py`'s 25 conditions around the origin in SymPy/Flint. Compute its symbolic rank over $\mathbb{Q}(h_0, g_0)$ and identify the maximal $8 \times 8$ minor with the lowest-degree guard factors.
- **Likely failure mode**: The 8 chosen equations might define an ideal containing extra isolated non-symmetric components that are only cut out by the remaining 17 equations, requiring 1 or 2 auxiliary generators to be added.
- **Deliverable**: A symbolic proof that the tangent space of the stage-10 scheme at the symmetric point has dimension 0 over $\mathbb{Q}(h_0, g_0)$, establishing (ii-a) generically by linear algebra.

---

#### Rank 3: Indicial Resonance and Hyperbolic Velocity Obstruction (Structural / Analytic Proof)
*Target: (i) and (c) — Goal (c)/(a)*

- **Idea**: Synthesize M37 (Lemma H) with Lemma F. By Lemma H, the 2nd jet along the axis is the tangent lift of a curve in $\mathbb{H}^2$, and the strain $s$ is half the hyperbolic velocity ($s = \frac{1}{2} v_{\mathbb{H}^2}$). Stellarator symmetry is an involution reversing the line parameter: $x \mapsto -x$. Under this reflection, an invariant curve in $\mathbb{H}^2$ must cross the symmetric geodesic $\{\text{Re } z = 0, \text{Im } z' = 0\}$ orthogonally or at a stagnation point. Meanwhile, Lemma F establishes that the line ODE system has a regular singular point at the crossing with *universal indicial exponents*. Smoothness of the physical magnetic field across the regular singular point requires that the Frobenius expansion contains no logarithmic terms or fractional powers. Analyze the Frobenius indicial equation at the universal exponents: show that the compatibility condition for regular matching under odd parity forces the initial hyperbolic velocity $v_{\mathbb{H}^2}(0) = 2s$ to vanish identically.
- **Why plausible for THIS system**: Lemma F's indicial exponents are *universal* (independent of $h_0, g_0, s_0$). Furthermore, M21 notes that all conditions are *strictly linear in the strain*. Universal indicial exponents coupled with strict linearity in $s$ are the definitive signature of a Frobenius resonance obstruction: the coefficient of the resonant mode must vanish to prevent a branch cut along the symmetry line.
- **First 1-hour test**: Inspect `swarm/M27/theorem.md` (Lemma F) and `reports/guide.tex` (Sec. 5-6). Write down the lowest-order Frobenius indicial recurrence for the line ODE at $x=0$ with the stage-2 jet normal form, and check if the linear obstruction coefficient at the universal exponent is proportional to $g_0 s$.
- **Likely failure mode**: The resonance might not occur at the 2nd jet level, requiring tracking the recurrence up to order 10 (the stage-10 jet), which may become algebraically unwieldy by hand without computer algebra assistance.
- **Deliverable**: A closed-form, conceptual proof explaining why $s=0$ is forced by the confluence of stellarator parity and regular singularity indicial matching.

---

#### Rank 4: Prolongation to Stage 11 to Induce Linear Syzygy Pruning
*Target: (i) and (ii-a) — Goal (b)*

- **Idea**: Dossier K18 notes: *"going one stage higher: in four cases a statement failed at isolated parameter values at the first deciding stage and held one stage higher, where runs were also cheaper"*. Stage 10 is structurally awkward: 40 equations for 48 unknowns; level-10 coordinates appear in *no* equations, and level-9 appears only linearly. The 338 parasitic stage-9 components fail to lift to stage 10, but detecting this failure requires F4 to reach degree 21 to generate the obstruction. Prolonging the jet to stage 11 introduces level-11 integrability equations that are strictly linear in level-10 coordinates. By computing the prolongation (stage 11), the obstruction to lifting the 338 points is manifested as an immediate rank deficiency in a low-degree linear system rather than a degree-21 syzygy.
- **Why plausible for THIS system**: Each level is strictly linear in its own coordinates. The non-existence of stage-10 lifts for the 338 points is an integrability (curvature) obstruction. In differential algebra, integrability conditions that require high algebraic degrees in an under-prolonged jet system drop to degree 1 or 2 upon one Spencer prolongation.
- **First 1-hour test**: Using `qslib/engines/axis.py` (or `swarm/M35/ax1.py`), generate the stage-11 equations for a single rational slice. Run `msolve` F4 with pair cap 2000. Compare the maximum degree reached in F4 against stage 10 (which reached degree 21).
- **Likely failure mode**: Level 11 adds new kernel unknowns. If linear fraction-free elimination is not performed level-by-level before calling F4, the raw variable count could blow up memory before the linear syzygies take effect.
- **Deliverable**: A reduced formulation where `msolve` or `Singular` terminates in degree $\le 4$, making symbolic runs over $\mathbb{Q}(h_0, g_0)$ feasible on the 1000-core cluster.

---

#### Rank 5: One-Parameter Pencils with GCD Extraction over $\mathbb{Q}(t)$
*Target: (ii-a) and (i) on guard lines — Goal (a)*

- **Idea**: Two-parameter symbolic Gröbner bases over $\mathbb{Q}(h_0, g_0)$ fail due to intermediate coefficient swell. Reduce the parameter space to 1-parameter rational pencils: $(h_0, g_0) = \mathbf{p} + t \mathbf{v}$. Along any pencil, the base field is $\mathbb{Q}(t)$. Compute the elimination ideal for the target variables ($u_0''(0)$ for (ii-a), or $s_0$ for (i)) along 3 linearly independent pencils using `msolve` or `Singular`. By Dossier K19/K23, extraneous primary components depend on the slicing direction, whereas the intrinsic target locus is invariant. Taking the polynomial GCD of the target generators across the 3 pencils eliminates stray branches and isolates the true guard locus.
- **Why plausible for THIS system**: (ii-b) was completely proved over $\mathbb{Q}$ using this exact philosophy (except on the single line $16h_0 + g_0 = 0$, where a $\mathbb{Q}(h_0)$ lift gave target degree 427). For (ii-a), stage 10 has only 8 unknowns, and generic rational slices show degree 1 (the linear ideal). A 1-parameter lift over $\mathbb{Q}(t)$ on the minimal 8 generators will avoid the 2-parameter F4 memory ceiling.
- **First 1-hour test**: Select the pencil $(h_0, g_0) = (1, t)$. Run `msolve` on the minimal generator subset of (ii-a) over $\mathbb{F}_{65521}(t)$. Record the runtime, maximum matrix size, and degree of the target in $t$.
- **Likely failure mode**: High degree in $t$ (analogous to the degree 427 encountered on $16h_0 + g_0 = 0$ in (ii-b)), which could require substantial memory for rational interpolation if done via modular evaluation.
- **Deliverable**: Exact univariate polynomials in $t$ certifying $u_0''(0) = 0$ along generic pencils, establishing (ii-a) for all parameters outside isolated lines via Hilbert Irreducibility.

---

#### Rank 6: Numerical Homotopy Continuation & Certified Real Smale $\alpha$-Theory *(Long Shot)*
*Target: (i) — Goal (a)/(b)*

- **Idea**: Formulate (i) as a certified real root isolation problem. Stage 9 is 0-dimensional of degree 536. Use `HomotopyContinuation.jl` or `Bertini` across the 1000-core cluster to track the 536 paths of Stage 9 under parameter homotopy over a grid of $(h_0, g_0)$. At each parameter point, evaluate $\det M(e)$. Identify candidate points where $\det M(e) = 0$. For all such candidate points, certify whether they can have real coordinates using the Krawczyk operator or Smale $\alpha$-theory via interval arithmetic in `python-flint` (`arb`).
- **Why plausible for THIS system**: Tracking 536 paths takes $< 2$ seconds per core. The cluster provides 1000 cores for 48 hours ($\approx 1.7 \times 10^8$ path evaluations). Crucially, Dossier K8 emphasizes: *"exceptional loci without real points are common"*, and (AX) only concerns *real* invariant jets. If the complex components satisfying $\det M(e) = 0$ have strictly non-zero imaginary parts on the real parameter domain, (i) is unconditionally true for all real physical fields.
- **First 1-hour test**: Set up the 536-path homotopy for stage 9 in `HomotopyContinuation.jl` on a local machine for $(h_0, g_0) = (1, 6)$. Solve it, evaluate $\det M$ on the 55 real solutions, and verify that the minimum $|\det M|$ on the real non-symmetric solutions is strictly bounded away from 0.
- **Likely failure mode**: Establishing global certification across an unbounded 2-parameter space requires compactification (e.g. projective toric compactification); otherwise, real solutions could theoretically enter from infinity.
- **Deliverable**: A computer-assisted, interval-certified proof that no real solutions with $s \neq 0$ exist within any bounded domain of interest in parameter space.

---

### What NOT to Try (and Why)

1. **Do NOT run unconstrained symbolic F4/Gröbner bases on Stage 10 over $\mathbb{Q}(h_0, g_0, s_0)$ or $\mathbb{Q}(h_0, g_0)$.**
   *Why*: Section 5 shows this has definitively failed: F4 stalls at degree 21 with $1.07 \times 10^6 \times 3.66 \times 10^6$ matrices, timing out after 24 hours and blowing past 380 GB RAM. The 48-hour cluster runs currently queued will almost certainly fail for the same algebraic reason: intermediate expression swell from the 338 parasitic stage-9 components.

2. **Do NOT attempt global multivariate Chinese Remainder Theorem (CRT) reconstruction of the full Stage-10 ideal.**
   *Why*: Dossier Section 5 explicitly records: *"CRT reconstruction of multipliers did not converge"*. In 2 or 3 parameters with polynomial degrees reaching 30 and $> 23,000$ terms, the height of the rational coefficients requires tens of thousands of modular evaluations. Reconstructing the full ideal is massive overkill when only the vanishing of specific targets ($s=0$, $u_0''(0)=0$) is required.

3. **Do NOT perform blind Monte Carlo / random rational slicing over $\mathbb{Q}$ or $\mathbb{F}_p$.**
   *Why*: 150 random slices for (i) and 79 for (ii-a) have already verified generic correctness. Dossier K20 explicitly warns: *"sampling (slices, F_p statistics, Krull counts) cannot exclude extra components"*. Slicing cannot detect thin discriminant loci (such as $8h_0 + g_0 = 0$ or $16h_0 + g_0 = 0$). More random slices burn compute without advancing mathematical certainty.

4. **Do NOT execute Singular `lift` on the full 25-condition system of (ii-a).**
   *Why*: Section 5 notes that *"Exact Q lifts (Singular lift) of whole systems time out"*. Computing syzygies of 25 non-regular generators of degree $\le 30$ over a rational function field causes immediate memory exhaustion in division algorithms. Only a minimal regular sequence (Rank 2) can make ideal membership or lifting tractable.

---
Orchestrator's note (18 Nov): produced with `agy --model gemini-3.8-flash-high --mode plan --sandbox --print`, dossier
inlined and tools disallowed (headless mode cannot approve tool calls), so no fact was checked against the repository.
Two errors: in rank 1 the 338 non-symmetric points belong to (ii-a), not to the 536-point stage-9 cover of (i); in
rank 2 the symmetric jets are not the origin (a_2..a_6 are free on that component), so the linearisation must be taken
along the whole symmetric family (as in Opus's approach 5), not at a_i = 0.
