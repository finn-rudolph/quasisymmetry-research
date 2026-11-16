# X31 theorem index and scope

All results concern finite formal near-axis expansions on X28's particular
phi-independent beta branch unless explicitly labeled vacuum. They are not
convergent fields and do not solve the exact equilibrium existence problem.

1. **Certified closed axes.** Three explicit regular nonplanar closed axes
   (rho=0,1/5,2/5), with validated closing parameter boxes of radius1e-35.
   Proof and computation: `closure_proof.md`, `closure_arb.py`.
   The original M23 third-order profiles fail fourth order on all three,
   certified by `closure_checks.py`. Embeddedness checks in progress.
2. **Additional third-order MHS component.** Independent curvature frequency
   omega and transform nu give nonzero quadrupole and one explicit polynomial
   H=0. Seven real branches on the certified axes exist, proved using uniform
   interval signs. All seven fail fourth order; any fourth-order member of
   this new component must have nu=2omega. Proof: `pressure_new_family.md`.
3. **Fifth-order exclusion of the entire nonconstant M23 class.** Exact Q
   Bezout inconsistency, including all lower scalar coefficients and the
   I2=0 boundary. Proof: `fifth_theorem.md`; compact certificate checker
   `fifth_certificate_check.py`. Parent independent rerun pending.
4. **Restricted pressure classification.** Constant P,T on a periodic axis
   gives a helix or P=T=0; allowing an arbitrary determinant in sinusoidal
   kappa squared with matching transform already forces determinant1 at
   second order. Proofs: `pressure_constant_quadrupole.md`,
   `pressure_ellipse_exclusion.md`.
5. **Vacuum reductions.** Exact complementary P!=0 chart, covering all
   nonzero real quadrupoles together with M23's T!=0 chart. Exact rigidity
   on one normalized stellarator-symmetric zero-quadrupole slice; analytic
   germs there are helices and cannot close. Proof: `vacuum_theorem.md`.

The general vacuum third-order solution set on closed axes remains open.
Other MHS components, resonant homogeneous beta modes, and all-order
convergence also remain open.
