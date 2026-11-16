# X31 theorem index and scope

All results concern finite formal near-axis expansions on X28's particular
phi-independent beta branch unless explicitly labeled vacuum. They are not
convergent fields and do not solve the exact equilibrium existence problem.
Physical orders3,4,5 correspond to formal problems P4,P5,P6, respectively.

1. **Certified embedded closed axes and independent cross-check.** Three
   regular nonplanar closed axes (rho=0,1/5,2/5), with validated closing
   parameter boxes of radius1e-35 and rigorous injectivity checks.
   Proof: `closure_proof.md`; detailed cross-check/evidence: `crosscheck.md`.
   Original M23 third-order profiles pass direct E1-E5 at80-digit precision
   and fail fourth order on each certified box (`closure_checks.py`).
2. **Additional third-order MHS component.** Independent curvature frequency
   omega and transform nu give nonzero quadrupole and one explicit polynomial
   H=0. Seven branches on the certified embedded axes exist, proved using
   uniform interval signs. All seven fail fourth order. Every fourth-order
   member of this new component must have nu=2omega; the resulting three
   polynomial equations have a certified physical root, whose axis cannot
   close because its screw pitch is nonzero. Proof: `pressure_new_family.md`.
   Exact Q quotient dimension, verified univariate representation and Sturm
   signs prove that this is the only physical fourth-order point:
   `fourth_complete_theorem.md`. A rigorously nonzero fifth-order coefficient
   at that point excludes every member of the new component at fifth order.
3. **Fifth-order exclusion of the entire nonconstant M23 class.** Exact Q
   Bezout inconsistency for every A>1,real nu!=0, arbitrary I2, including
   the I2=0 boundary and all scalar coefficients. Open arcs as well as
   closed axes are excluded at fifth physical order on this beta branch.
   Proof: `fifth_theorem.md`; `fifth_certificate_check.py` independently
   rerun by parent with `EXACT_Q_BEZOUT_PASS`. Separate direct E2_6 and
   lower-order audits pass.
4. **Restricted pressure classification.** Constant P,T on a periodic axis
   gives a helix or P=T=0; allowing arbitrary determinant in sinusoidal
   kappa squared with matching transform already forces determinant1 at
   second order. Proofs: `pressure_constant_quadrupole.md`,
   `pressure_ellipse_exclusion.md`.
5. **Vacuum reductions.** Exact complementary P!=0 chart, covering all
   nonzero real quadrupoles together with M23's T!=0 chart. Exact formal
   rigidity on one normalized stellarator-symmetric zero-quadrupole slice;
   analytic germs there are helices and cannot close. Proof:
   `vacuum_theorem.md`; parent exact certificate audit passes.

The general vacuum third-order solution set on closed axes remains open.
Other MHS components, resonant homogeneous beta modes, and all-order
convergence also remain open. Claims must be read with the full hypotheses
of the linked proof files.
