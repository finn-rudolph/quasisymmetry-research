# X25 working memory

Status: active, first round. Scope: exceptional axisymmetric pressure equilibria with compact flux tori; local-to-global near-regular-symmetry corollary. Only X25 writes; no network/packages; Python only through `swarm/sw run X25`.

Read protocol, SEARCH_INSTRUCTIONS and mission in order. Read X18 theorem/result/germ proof, X20 theorem/strain lifting, X23 result/theorem/finite criterion/pressure classification, X17 spectral limits; remaining prerequisite proof/audit reads ongoing.

Prior facts: X18 rank criterion gives local Euclidean magnetic symmetry, with pressure-normalized witness requiring flux normalization. X20 identifies full infinitesimal germs modulo symmetric variations with V(B)/Killing. X23 supplies spatial propagation of one regular rank certificate, but general pressure finite type is unproved. Known axisymmetric pressure exception has hyperboloidal, noncompact surfaces.

Important scope corrections under investigation: (1) Analytic continuation alone gives global Euclidean symmetry, not rotation; rotation needs a compact regular pressure component or invariant bounded domain. (2) All finite rank criteria failing everywhere is not yet proved equivalent to an actual non-Killing analytic V(B) field. (3) Integer angular modes apply to globally single-valued modes, not arbitrary local germs.

Parallel subtasks, all writes in X25: global_corollary -> global_corollary.md; pressure_finite_type -> pressure_modes.md; toroidal_exception -> toroidal_analysis.md. Parent studies explicit toroidal GS seeds and possible rank certificates. No active computation.

Next: finish proof reads, build a concrete Solovev toroidal regular seed and exact rank certificate if practical, derive compact-topology constraints and finalize only with honest open scope.

Round 1 computation: constructed exact constant-I Solovev family psi=a(R²-R0²)²+cR²z², P'=-(8a+2c). For a,c,R0>0, 0<psi<aR0^4 bounds compact nested toroidal surfaces with regular toroidal axis. Running stage9 at a=1,c=2,I=1,R0=1,R=1,z=1/2, two primes, under wrapper; output runs/solovev_rank.txt. Script imports X18/M19 only read-only. Rank upper bound, if guards pass, is X18 theorem 673; certificate will establish lower bound.

Notable result (proved, exact Q): compact-torus Solovev seed a=1,c=2,R0=I=1 at R=1,z=1/2 has J9 rank673/nullity58, matching X18 regularity. Two nonzero 673-minors at40009/40031, residues18792/28908; G20, cross=-560e_phi. Complete topology/force balance/rank proof in solovev_theorem.md, script solovev_certificate.py and runs/solovev_rank.{json,txt}. Run completed normally in <1s. This yields a concrete toroidal seed and open dense subset of its specified parameter family, not all toroidal equilibria.

Independent verification complete: audit_solovev.py uses a copied X21 independent polynomial/dual-number assembler with different monomial/row order. All559215 entries of the cleared Jacobian agree with X18 assembly at each of40009/40031; independent ranks673 and nonzero minors stored. Symbolic full-family force balance and exact guards checked. Outputs runs/independent_solovev_audit.{json,txt}; all runs ended normally.

Global corollary draft global_corollary.md proves fixed affine symmetry throughout connected analytic domain, rotation if the perturbed domain has a compact regular pressure surface. Full-stage closeness is explicit; physical B through order L+1 suffices via reconstruction of C,D. MHS adjugate propagation extends one regular center to V=Killing everywhere on connected F,C!=0 background, including target guard zeros. Solovev seed therefore has no local analytic/formal non-Killing V anywhere R>0. Universal-rank-failure iff actual-mode claim remains unproved; do not state it as theorem.

pressure_modes.md gives complete exact angular PDE system plus Fourier completeness for GLOBAL periodic fields. It also proves invariant V modes tangent to flux are cK; therefore invariant non-Killing modes have no full periodic lift. This was independently derived by two subagents. Toroidal agent studying elliptic-axis invariant finite determination and a Solovev shear recurrence; no parent run active.

New proved axis results: pressure_modes.md Theorem4 shows every nonzero integer angular V mode at a real poloidal null (R0>0,I0!=0) is determined by its value, so complex dimension<=2; n=+/-1 exactly Killing (formal too). Independent pressure_modes_audit.md passes. toroidal_analysis.md proves invariant dimension<=3 at definite Hess psi; if psi_Rz(axis)!=0 only two axial Killings survive. Independent audit passes. Together with periodic zero-mode obstruction, full global linearized transverse modes extending to axis can only have |n|>=2. Those remain open.

Theorem index now theorem.md. General pressure finite-type / finite frequency bound not obtained. Pure-toroidal control added in pressure_modes.md (outside U, cannot be used as general exclusion).

Toroidal subagent exact recurrence: N5 gives polynomial obstruction c²(7040c³-35248c²+32229c-9472) to an invariant extra mode at the axis in a=R0=I=1 Solovev family. Old expression-nullspace N6 was voluntarily interrupted after ~3min; replacement polynomial DomainMatrix N6 completed with a verified left-null certificate, same cubic times removable factors. N7 bounded300 run now active under wrapper, output runs/invariant_axis_degree7.txt; do not finalize until it ends. No other runs active. If cubic survives, a good-prime irreducible-field full-rank certificate may settle those parameter roots.

Notable complete restricted theorem: ALL c>0 in psi=(R²−1)²+cR²z²,I=1 have only the two axial Killing invariant modes extending analytically/formally to axis. N7 polynomial left-null certificate forces32c²f(c)=0; exact remainder left-null certificate modulo cubic f has qM=0,qb=1 and excludes every residual root. Written toroidal_analysis.md Sec3, theorem.md TheoremF; scripts/certificates saved, independent sparse replay under way. Toroidal agent N7/numberfield extraction all ended; no numerical rank inference. New bounded higher-frequency Solovev symbolic attempt owned by pressure_modes agent; coordinate one heavy process at a time.
