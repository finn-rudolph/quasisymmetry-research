# L3: local rigidity at every symmetric seed

Lead 3 of the orchestrator's list (13 Nov); `reports/quasisymmetry.tex`, Section `sec:leads2`, item
"Local rigidity at every symmetric seed". Aim: prove. Protocol: `swarm/README.md`.

## Background
- **Theorem A** (P1, `swarm/P1/theoremA.md`, NOTES R7-R16, R25): for $C\ne0$ and the label with
  $L_{\mathbf u}\mathbf B^\flat=0$, $v=\partial_s(E,F)$ solves its own linearisation; kernel = $V(\mathbf B)$/Killing.
  Exact rank mod $p$ at jet order $N=6$ plus a symbol lemma: every quasisymmetric equilibrium that is jet-close at
  one point to one of the certified Solov'ev seeds is Killing-symmetric there ($C^9$). It holds on an explicit
  Zariski-open set, certified only at finitely many seeds. Machinery: `ricci_kk.py`, `linop_build.py`,
  `rigid_rank.py`, `kernel_proj.py`, `symbol_kernel.py`, `scan_family.py` in `swarm/P1/`.
- **Codex A09** (`git show codex:results/agent_reports/A09.tex`): for the Solov'ev family with toroidal field
  $I/R$ and toroidal mode number $\nu$, the common factor of the obstruction minors is
  $I^2(I^2-I_*^2)\,\nu^2(\nu^2+1)^2$ modulo one prime, $I_*$ the value at which $\mathbf B\cdot\nabla B=0$ at the
  base point; at $I=I_*$ the extra kernel is truncation freedom only. So the rank drops only for zero parallel
  current, for the axisymmetric and rigid-motion modes, and at turning points of $B$ along the line. A09's
  scripts are on branches `search/A09` that are NOT in this clone: reimplement with P1's machinery.

## Goal
Show that the rank condition of Theorem A holds at every point of every symmetric (axisymmetric, and then
helical) equilibrium with $C\ne0$, $\mathbf J\cdot\mathbf B\ne0$ and $\mathbf B\cdot\nabla B\ne0$, i.e. that the
factorisation is an identity in the jet of the symmetric background. Consequence to write out carefully: for a
$C^9$ quasisymmetric equilibrium with $C\ne0$, the set where it is symmetric is open and closed (away from the
exceptional set), so no gluing of a symmetric to a non-symmetric part and no branching from the symmetric
family, without analyticity. The closedness step needs care: limits of symmetric jets, agreement of the Killing
fields on different components, and what happens on the exceptional set.

## Plan
1. Reproduce A09's factor at the Solov'ev family: the two-parameter common factor at several primes and base
   points, per toroidal mode.
2. Generalise the background: general Grad-Shafranov jets ($p(\psi)$, $F(\psi)$ arbitrary) at a point, as symbolic
   or random-mod-$p$ parameters; check whether the common factor stays a product of the same exceptional factors.
3. Prove the identity: per-mode block structure, symbol or leading-term argument, or exact symbolic minors.
4. Helical seeds next (P1 did one helical seed, R16).
5. Write the open-closed argument as `swarm/L3/theorem_all_seeds.md`; post `LEMMA` only with a complete proof.

## Output
`swarm/L3/NOTES.md` with the factor tables (primes, base points, modes), proofs in `.md` files, scripts. The
zero-parallel-current case is excluded by the user's decision; do not pursue it.
