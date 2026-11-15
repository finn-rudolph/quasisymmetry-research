# X2 result: general Theorem C completed locally

STATUS: lane complete. D3 and the general-form local theorem are proved below/by the linked write-up; independent swarm referee review is pending. All X2 runs have exited.

## Established

1. **LEMMA — D3.** At actual flat solution jets near Solov'ev seeds A,C,D, the top-three kernel of the general-form M9 has dimension at least **36**. Consequently at least six degree-7 leading parts extend through degrees 8 and 9. The mission's prose value 37 is the top-four kernel, not the top-three kernel.

   Proof: `theorem.md`, Sections 2-6. Restrict the leading pure-gauge displacement to a0.zeta0=0, where a0=(B.grad)B at the point. The pair space has dimension at least 10+16=26. The forced high Raychaudhuri terms satisfy R4=0 and R3=-5 partial_x G, G=[z^3]div zeta2=0. Only a seven-dimensional quadratic-in-t residual remains, while the final symbol contributes at least 17 dimensions: 26-7+17=36. The curvature-lift lemma and the symbolic cancellation are written out completely.

2. **LEMMA — Theorem C, general form.** A class-(c) equilibrium with grad p!=0, positive Euclidean pullback metric, C^12 adapted normal-form coefficients and an adapted **11-jet** sufficiently close to A,C,D is locally Euclidean-symmetric: k(psi)u is Killing and C,D are flux functions. C may initially vary from line to line. Nonzero longitudinal acceleration and curvature, and frozen Raychaudhuri surjectivity at degrees 8 and 9, are explicit open hypotheses verified at these seeds.

   Proof: `theorem.md`, Sections 7-8. Includes the full over-Q rank argument, not merely rank_Q>=rank_p, and a sufficient Zariski-open set of symmetric seeds. The general theorem uses N=9; the earlier Boozer theorem's N=7 gives its different 9-jet/C^10 hypothesis.

3. **LEMMA — analytic continuation.** If the fields are analytic on a connected Euclidean domain, the same affine Killing field obtained locally preserves them everywhere. Invariance of an independently chosen domain under the entire flow needs the associated domain/boundary condition. Proof: `theorem.md`, Section 9.

4. **Exact finite-field checks, not existence claims.** At p=33554393 and p=67108859, each of A,C,D and a nonsymmetric truncated solution jet gives top nullities 17,30,36; the strong leading subspace has dimension 10 and exactly six survivors, equal to the full depth-three leading space. The potential annihilators are printed explicitly and include the relabelling potential psi^8. Full ranks are 507/550 at the seeds, 512/550 at the truncated nonsymmetric jets. Such finite jets do not prove nonsymmetric solutions exist.

## Proof and reproducibility files

- `theorem.md`: complete argument and exact hypotheses; referee focus should be Sections 3 and 5-6.
- `symbolic_high.py`, `runs/symbolic_high.txt`: universal rational symbolic identities, including arbitrary lower integration terms, the compact G expression, R4=0 and R3=-5G_x.
- `operator_identity.py`, `runs/operator_identity.txt`: independent exact derivation of the Cartesian first-order Raychaudhuri formula for arbitrary B and symmetric h.
- `obstruction.py`: independent matrix elimination, frozen-metric homotopy, a0.zeta0 constraint, equality of leading spaces, potential annihilators, background-order audit.
- `certify.py`, `runs/certify_p33554393.txt`, `runs/certify_p67108859.txt`: full two-prime certificates, both ending ALL CHECKS PASSED.
- `runs/ob_sol5_p33554393.txt`, `runs/ob_sol5_p67108859.txt`: final cached-background replays also explicitly recheck Ricci through degree 2 and Raychaudhuri through degree 3. Top-three matrices use background coefficients only through degree 3.
- `NOTES.md`: reasoning history, failed/revised approaches, protocol record.
- `cartesian_probe.py`: supplementary finite-field check of the corresponding pure-gauge projection for an arbitrary divergence-free Cartesian B jet; not needed for the theorem.

Commands are listed in `theorem.md` Section 10; all Python must run through `swarm/sw run X2` with M12_PRIME=P1_PRIME. Imported M12/P1 sources are unchanged.

## Remaining open

Independent referee review of this proof; general-form solution jets outside the stated seed neighborhood/open set; excluded acceleration degeneracies and lower regularity. This lane supplies local rigidity, not a general nonexistence theorem or a toroidal nonsymmetric construction.

No further X2 work is running or queued.
