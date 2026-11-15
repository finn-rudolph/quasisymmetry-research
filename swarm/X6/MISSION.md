# X6: Theorem B: close the remaining gaps (grad P = 0, sigma = 0, deep events of G1)

Codex lane (round 3, continued; continues M6, M11). Protocol: `swarm/README.md`, all sections, with your ID X6. Your
cores are 16-19 (`swarm/sw run X6 ...` pins them; the orchestrator occasionally runs short jobs on 16-17). The
machine has little free RAM: prefer jobs under 3 GB; single runs at most 3 h.

## Where things stand (read `swarm/M11/theorem.md` completely, `swarm/M6/theorem.md` Section 0 and the statements of
## Theorem B', B1', B2', `swarm/M8/result.md` Section 1, and `swarm/ORCH/referee_round3.md` sections M6, M8, M11)

Theorem B (M6, completed by M11; refereed) is the rigidity statement at symmetric seeds: P1's rank criterion P holds,
hence a QS equilibrium with C != 0 cannot be symmetric on one side of a hypersurface and non-symmetric on the other,
except on an exceptional set B_rest = {grad P = 0} u {sigma = 0} u (A \ A*) u G of symmetric jets. M11 proved (A3)
(closed form of the accident scalar Theta = |B|^8 kappa^2 (tau + <N, grad_b n>)), that A \ A* has codimension >= 2, and
Lemma LR (local regularity from limits of the top block's Schur complement along curves). Three gaps remain:

1. **grad P = 0 (kappa = 0).** At exact Grad-Shafranov jets with a critical point of P, the per-curve limit image of the
   Schur complement is one fixed 6-dim space E with E cap im O = 0, on every tested curve (lines, quadratic curves,
   curves tangent to the critical locus, random curves in the full 2-jet space; exact, two primes; `zgp0.py`,
   `gp0.py`, `gp0b.py`, logs `zgp0_*.txt`). Needed: a PROOF that the limit image is curve-independent (M11: an
   explicit affine matrix family in the 2-jet of B, about 30 variables), and that E cap im O = 0 holds identically
   along the critical locus. Then P holds on a neighbourhood of such direction-field jets (outside the closure of M8's
   Z_2), the jets are locally regular, and hypothesis (b) of Corollary B2' follows.
2. **sigma = 0 (transverse shear zero).** Same structure: two extra top-block vectors, lifted at order 2 along every
   tested curve, one fixed 2-dim limit image meeting im O in 0 (`zgp0.py` with MODE=sigma, seed 23). Same gap.
3. **Weak G1 (Proposition 5).** On Sym with kappa, sigma, Theta != 0, a rank drop of M_6 needs a "deep" kernel vector
   starting at h-degree <= 2 that survives at least four further levels. Needed: the codimension of such deep events in
   Sym (>= 2 would suffice for the theorem's use), by proof, or an exact description of where they occur.

Suggested approach: the frozen-symbol and Cartesian techniques that worked in M11 (Lemma 1, Prop. 3) and in M12/X2
(curvature-lift lemma, `swarm/X2/theorem.md` Section 3; symbolic identities in sympy with all background coefficients
symbolic, `swarm/X2/symbolic_high.py`). For 1-2, a determinantal / Smith-form argument on the explicit matrix family
may show the limit image depends only on the leading non-vanishing order along the curve and that this leading part
is curve-independent. Calibrate every symbolic claim against M11's exact data (two primes).

## Output

`swarm/X6/NOTES.md` (status line at the top), `swarm/X6/theorem.md` for proofs (exact hypotheses; what is symbolic,
what is exact mod p), scripts and outputs in `swarm/X6/`, and at the end `swarm/X6/result.md` with each item's status.
Import M11's, M8's and M6's code by path (`sys.path.insert`); do not edit their directories.
