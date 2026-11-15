# X6 result

Lane finished, 14 November 2026. No toroidal construction and no unconditional Theorem B. All runs have ended. The main result is a proof of the limit-image step and an exact counterexample to the proposed universal transversality step.

## Established

1. **LEMMA, symbolic proof in all 18 direction-field 2-jet coefficients:** the N=6 top block has an analytic saturated image of constant rank wherever curvature and transverse shear do not BOTH vanish. In the reduced 26 x 21 matrix its rank is 16; in M8's Cartesian top block it is 310. At curvature zero use a graph whose only denominator is the shear norm squared. At shear zero use a polynomial four-row annihilator with rank-four minors a^2/4 and b^2/4. This proves that every curve-limit Schur image lies in one fixed space E, including tangent curves and curves in the accident locus. Generic-rank curves give equality. See `theorem.md`, X6.1–3.

2. **LEMMA, proof plus exact modular certificates with structural upper bounds:** generic local regularity holds on nonempty relatively Zariski-open parts of the axisymmetric GS curvature-zero and shear-zero strata. The augmented matrix [A8,E] has rank472 at two exact samples per stratum, one at each large prime. The resulting neighborhoods exclude P-failure among ALL direction-field jets. This proves the desired conclusion generically; it is not a universal identity. See `theorem.md`, X6.4 and Section 4.

3. **LEMMA / counterexample, exact rational arithmetic:** universal critical transversality is FALSE, even with a nondegenerate critical orbit, C!=0, grad p!=0 and R1. The explicit symmetric GS jet in Proposition X6.6 has

       f2=1/20, g1=1/10, f3=0, g2=6,
       f4=41281519/5854950, g3=18,
       p'(Phi)=1+Phi, FF'(Phi)=1+2Phi, F(0)=2, R0=1.

   Its total-pressure transverse Hessian is [[361/5,96],[96,-323/5]], determinant -347003/25. A rational 30 x 9 obstruction pencil loses one rank at the displayed f4. Its explicit degree-5 witness has zero saturated obstruction and NONZERO original-Q obstruction, proving dim(E cap im O)=1 over R. Full-jet checks at both large primes confirm rank A8=466, rank Q=304, R1, and augmented rank471. The seed is not locally isodynamic. This refutes the proposed sufficient criterion at that point; it does NOT refute Theorem B or prove symmetry breaking nearby.

4. **LEMMA, elementary proof:** B=(0,1+x,1), p=-((1+x)^2+1)/2 is a symmetric isodynamic critical seed with C=-1, D=0, shear nonzero and an exact non-Killing V(B) witness. It excludes unconditional regularity of all degenerate critical jets, but its critical set is degenerate and it does not challenge B2' with nondegenerate critical orbits. See X6.5.

## Evidence and negative routes

- **CLAIM, exact finite-field evidence:** a 361-point F19 scan of low GS data found 347 generic points, 12 accidents, one curvature-zero point, one shear-zero point, and no deep event outside those strata. This is NOT a codimension proof of weak G1.
- **CLAIM, exact finite-field evidence:** the critical-stratum scan found 17 nontransverse points with nondegenerate total-pressure Hessian, plus one deeper critical point. One is promoted to the rational counterexample above.
- **CLAIM, exact finite-field evidence:** the shear-stratum scan found 359 transverse points and two nontransverse points. The first has E entirely in im O and persists with all higher Cauchy data zero. No real lift is claimed. An independent normalized source construction agrees with the curve calculation.
- The hypothesis that vanishing directional derivative of shear explains the shear exception was tested by an exact affine solve and fails in this family. Details and rational data are in `theorem.md`, Section 7, and `shear_derivative.py`.

## Files

- `theorem.md`: complete proofs, exact hypotheses, counterexample, limits, reproduction.
- `reduced_top.py`, `saturate_top.py`, `shear_saturation.py`: symbolic certificates; `graph_top.py aligned` supplies an independent symbolic matrix inverse.
- `critical_rank.py`, `shear_rank.py`: structural rank bounds needed for characteristic-zero transfer.
- `certify_limits.py`, `check_fast_limits.py`, `fast_limits.py`: generic-stratum exact certificates; `check_reduced.py` compares the reduced and original matrices at 15 jets per large prime.
- `rational_pencil.py`: exact rational counterexample and witness; `rational_counter_mod.py`: full-jet checks at both large primes.
- `normalized_saturation.py`: explicit saturated source columns in the original Cartesian equations.
- `runs/rational_counterexample.json`: compact exact parameters and kernel witness.
- `runs/rational_pencil.txt`, `runs/rational_counter_p1.txt`, `runs/rational_counter_p2.txt`: completed proof/check outputs.
- `runs/cert_*`, `runs/check_reduced_*`, `runs/*scan_p19.txt` and corresponding JSON: exact certificates and finite-field scans.
- `NOTES.md`: chronological reasoning, failed routes, current status.

## Open

- Local regularity at the rational critical counterexample. P holds at the jet, but the proposed universal E cap im O hypothesis is false. A larger block, higher prolongation or different induction is needed.
- Universal shear-zero transversality or a precise description of its exceptional set; simultaneous curvature and shear zero.
- Weak G1: codimension >=2 of deep events on Sym away from the known top-block degeneracies.
- Consequently, unconditional Theorem B and B2'(b) at every nondegenerate critical orbit remain open.

The small symbolic normal form does not control the low-degree deep events, and no valid general codimension argument was found. The universal critical-transversality route is now conclusively excluded as stated. These are the limits of this lane, not inferred nonexistence or rigidity results.
