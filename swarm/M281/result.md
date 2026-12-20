# M281 result · Useful QS shells near axisymmetry

**Headline.** Near a tokamak there is no useful QS shell, to first order in the departure from axisymmetry. On
concrete Solov'ev shells with pressure, and on one force-free background, every first-order QA deformation that keeps
QA on a shell is a rigid motion (numerical, CLAIM). The obstruction is local, **torus by torus, at second normal order**. The reduction behind it is
exact and proved. For the brief this means a useful shell (U1)–(U3), if it exists, is far from axisymmetric. The
existence question at finite amplitude is untouched.

Full derivations: [linear.md](linear.md). Brief: (U1) QS, (U2) no Killing symmetry on the shell, (U3) $dp\ne0$.

## Results

1. **Transport principle** (proved; linear.md §1). A volume-preserving embedding $\Phi$ with
   $(\Phi^*g)(B,\cdot)=g(B,\cdot)$ maps an MHS equilibrium to an MHS equilibrium with the same Boozer data, so QS goes
   to QS. Two QS equilibria with the same data differ by such a $\Phi$. QS with given data is therefore the problem of
   *$B$-isometric, volume-preserving deformations* of Euclidean space.
2. **Linearization** (proved; linear.md §2, Proposition 2). Take a $C^1$ family of QS equilibria on a shell with
   $C^1$ periodic QS generators (automatic for $dp\ne0$ and a $C^1$ profile $C(p)$), whose $\varepsilon=0$ member is
   invariant under a Killing field $K_0$. Every nonzero $K_0$-Fourier mode $W_n$ of the generator-conjugating field
   satisfies
   $$\operatorname{div}W_n=0,\qquad \sigma(W_n)B_0=0\quad\big(\iff 2\nabla_bW_n+b\times\operatorname{curl}W_n=0\big),$$
   and $\dot B_n=[B_0,W_n]$. Conversely every solution is a first-order QS deformation. No small divisors arise and
   no Boozer coordinates of the perturbed field are used. Only the direction $b$ of $B_0$ enters; the pressure enters
   only through the background. If the linear problem is rigid for all $n\ne0$, every $C^\infty$ branch has
   axisymmetric Taylor jets after rigid motions, and an analytic branch is axisymmetric (proved in outline, as in
   C7's induction; not written in full).
3. **Sheared slab** (proved; §3). Rigid for every mode with shear. The tangential equations are algebraic with
   determinant $2k_\parallel^2$.
4. **Screw pinch** (proved by hand; 40-digit check `cylinder_check.py`; §3). Mode $(m,k)$ has a non-rigid solution
   on an interval iff $(m+\rho)^4=(m+2\rho)^2+(kr)^2$ there, with $\rho=kr\cot a=nq$. Such exceptional pitch
   profiles exist; the explicit solutions have residuals $<10^{-39}$. So the operator alone is not rigid: in the
   symmetric model the obstruction is one real number per surface per mode, and a profile can remove it. (The screw
   pinch is isodynamic, so it is a model of the operator only.)
5. **Toroidal shells, full 2D problem** (numerical, CLAIM; `linqa.py`, `linqa2.py`, `linqa3.py`; §4). On Solov'ev
   shells ($p'\ne0$, $\iota$ 0.6–1.4, with and without resonant surfaces) exactly the rigid motions appear for
   $n=0,1$, converging spectrally to 0. For $n=2,3$ the smallest values are converged at 0.06–0.13. For $n=4,7$ they
   still drift at the largest resolution, $K=M=24$ (0.065, 0.062).
6. **Per-torus criterion and the local obstruction** (criterion proved; numerics CLAIM; `jetk.py`, §5). The Taylor
   coefficients in $\psi$ of a solution at one torus lie in the kernel of the $j$-jet system $\mathcal J^j$. If
   $\mathcal J^2$ is injective on a dense set of tori, the mode is rigid.
   - The count is $3(j+1)$ unknowns against $4j+2$ equations, all functions of $\theta$. Order 0 is underdetermined
     (Plunk's single-surface problem); order 1 is square; order 2 is overdetermined.
   - Numerically $\mathcal J^2$ is injective in every case run. The smallest value is $\ge 3\cdot10^{-3}$, lowest
     near the magnetic axis, and growing with $M$ where checked. Cases:
     - three Solov'ev families, three tori each, $n=2,3,4,6$;
     - $n=10,16$;
     - a resonant torus;
     - up-down asymmetric shapes;
     - two parameter lines, $\iota$ from 3 to 0.28, with no dip;
     - a whole-shell scan in $\psi_0$ (`jet2_psi.txt`);
     - a **force-free** Bessel background, where $\mathcal J^1$ and $\mathcal J^2$ are both injective with gap 0.06
       (`jet_ff.txt`).

     The rigid motions ($n=1$) sit at $10^{-13}$–$10^{-14}$.
   - $\mathcal J^1$ is injective too, but nearly singular for small $\iota/n$: $3\cdot10^{-8}$, stable in $M$, at
     $n=2$, $\iota=0.76$. One approximate solution survives the first normal order; the second removes it with an
     $O(10^{-1})$ gap. That approximate solution is a quasi-mode localized on the **outboard** side, with poloidal
     harmonics $|m|\approx4$–$10$ (`jet1_vector.txt`).
   - The obstruction needs neither shear nor an irrational transform. It is the brief's "exact local obstruction"
     for first variations: **normal order 2** (order 1 where $\iota/n$ is large).

## What this says about the structure (graded)

- (proved) The small-amplitude problem is a clean linear overdetermined system: 4 equations, 3 unknowns, only $b$
  enters. The brief's count ("one more function of two angles per torus") is exactly its overdetermination.
- (numerical) In toroidal geometry the system is rigid already per torus, on every torus tested, without profile
  tuning and without using shear. The screw pinch shows that rigidity is not a property of the operator in general.
- (heuristic) Toroidal coupling of the poloidal harmonics turns the one-number condition per surface of the screw
  pinch into a whole function of $\theta$ at order 2. So profile tuning should not produce first-order QA
  deformations on a toroidal shell, unlike the cylinder. The parameter lines with no dip agree.
- (heuristic) A useful shell must be far from axisymmetry. On the shells tested, the defect of a first-order
  deformation in the two QS conditions ($B$-isometry and volume) is at least $c\,\varepsilon\|W_{n\ne0}\|$, with $c$
  the gap above; a weakly non-axisymmetric equilibrium therefore carries a first-order QA defect on such shells. This
  is consistent with Plunk (2020), who gets first-order QA on one surface only.
- Where a useful shell could still live:
  - at finite amplitude (nothing here applies);
  - on shells with constant rational transform, where the tangential operator degenerates on every torus. This is
    not tested here. One resonant torus of a sheared shell was tested and was rigid. For this class X314 gives
    per-torus necessary conditions (Next steps 4).
  - near non-axisymmetric QS backgrounds (none known).

## What failed, with scope

- No construction; no analytic-shell theorem (not attempted).
- The rigidity is numerical: float64, finite Fourier truncation, sampled tori and modes. Not shown: all $n$ (large $n$
  needs asymptotics), all profiles, a rigorous bound on the high-harmonic tail.
- A sympy script for the screw-pinch algebra hit the 10-minute limit and was deleted. It is replaced by the hand
  derivation (linear.md §3) and the 40-digit check.
- The near-singular $\mathcal J^1$ value was first misread as an exact kernel. Corrected: it plateaus six orders
  above the rigid-motion floor (`jet1_plateau.txt`).
- The full 2D test for $n\ge4$ is not converged at $K=M=24$; $K=28$ ran out of memory in `linqa2.py` (dense SVD).
  `linqa3.py` (chunked Gram) fits $K=M=32$ but was not run there. The jet test supersedes it.
- `scan.py` (thin-shell 2D scan along $F_0$): no dips; its values scale with the thickness, so it is uninformative;
  superseded by the jet test.
- `jet_scan.py` was stopped by the background time limit after 44 of 45 lines.

## Unfinished runs, cluster

- Nothing is running at the end. Three scans were stopped by their time caps; every printed line is a complete
  computation:
  - `jet2_psi.py`: $n=2$ complete over 31 tori; $n=3,4$ reached only $\psi_0=0.005$ ($n=3$).
  - `jet2_param.py` with $\delta=0.3$: 25 of 36 points.
  - `jet_scan.py`: 44 of 45 lines.
- The $n=16$, $M=80$ 2-jet run was killed for memory.
- No cluster requests.

## Next steps (with cost)

1. **Certificate for one torus** (1–2 days). $\mathcal J^2$ is a linear periodic ODE system in $\theta$. Reduce it to
   the extra order-2 condition evaluated on the $\mathcal J^1$ solution space, bound the high harmonics from the
   principal symbol, and certify with interval arithmetic. This would make "no first-order QA deformation of mode
   $n$ on this shell" a theorem. Sengupta et al.'s and Plunk's single-surface solutions are natural cross-checks.
2. **All $n$** (days). A WKB/ballooning analysis of $\mathcal J^1$, $\mathcal J^2$ for $n\to\infty$. The
   exponentially small $\mathcal J^1$ value suggests a localized quasi-mode; identify it.
3. **Nonlinear local rigidity near tokamaks** (weeks). The per-torus gap gives an a priori estimate. With tame
   estimates it should give: every QA equilibrium on a shell close to a tokamak shell in $C^k$ is axisymmetric.
4. **Constant rational transform bands** (hours). Rerun `jetk.py` on a background with constant rational $\iota$ (not
   Solov'ev; needs a GS solve). This is the remaining near-symmetric class. For this closed-line class at finite
   amplitude, X314's referee report recommends a per-torus test ([X314 REVIEW](../X314/REVIEW.md#bearing-on-m281-and-m289),
   l. 563–575, 611–612). On a pressure band every QS torus is transverse and satisfies the radial return formula
   $T'-\Theta p'=-2\mathcal K$, so $\mathcal K$ must be affine in $\Theta$ over the orbits. On a force-free band,
   Q's smooth flatness applies. Not implemented here (orchestrator message of 12:17, read at the end of the lane).
5. Referee checks: Lemma 1, Proposition 2 (circle-action averaging), screw-pinch condition $(\ast)$.

## Graph proposal (for the merge)

- *Transport principle and linearization about a symmetric QS shell* (proved; linear.md §§1–2): Lemma 1,
  Proposition 2, the equivalent forms of $(R_n)$.
- *Screw-pinch linear QS deformations* (proved, 40-digit check): condition $(\ast)$; exceptional profiles give
  non-rigid solutions.
- *Per-torus jet criterion* (proved) with *normal order 2 obstruction about Solov'ev and force-free tokamak tori*
  (numerical, CLAIM). Consequence: weakly non-axisymmetric useful QS shells are excluded at first order on the shells
  tested (CLAIM).
- Remark for OPEN_QUESTIONS 2.a–2.b (as in the brief notes): the known smooth QS shell is a tokamak shell. Near
  axisymmetry a non-rotational shell is excluded at first order on the shells tested (CLAIM). The open part is finite
  amplitude.
