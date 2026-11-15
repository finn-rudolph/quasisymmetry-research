# X25 working memory

Status: active, first round. Scope: exceptional axisymmetric pressure equilibria with compact flux tori; local-to-global near-regular-symmetry corollary. Only X25 writes; no network/packages; Python only through `swarm/sw run X25`.

Read protocol, SEARCH_INSTRUCTIONS and mission in order. Read X18 theorem/result/germ proof, X20 theorem/strain lifting, X23 result/theorem/finite criterion/pressure classification, X17 spectral limits; remaining prerequisite proof/audit reads ongoing.

Prior facts: X18 rank criterion gives local Euclidean magnetic symmetry, with pressure-normalized witness requiring flux normalization. X20 identifies full infinitesimal germs modulo symmetric variations with V(B)/Killing. X23 supplies spatial propagation of one regular rank certificate, but general pressure finite type is unproved. Known axisymmetric pressure exception has hyperboloidal, noncompact surfaces.

Important scope corrections under investigation: (1) Analytic continuation alone gives global Euclidean symmetry, not rotation; rotation needs a compact regular pressure component or invariant bounded domain. (2) All finite rank criteria failing everywhere is not yet proved equivalent to an actual non-Killing analytic V(B) field. (3) Integer angular modes apply to globally single-valued modes, not arbitrary local germs.

Parallel subtasks, all writes in X25: global_corollary -> global_corollary.md; pressure_finite_type -> pressure_modes.md; toroidal_exception -> toroidal_analysis.md. Parent studies explicit toroidal GS seeds and possible rank certificates. No active computation.

Next: finish proof reads, build a concrete Solovev toroidal regular seed and exact rank certificate if practical, derive compact-topology constraints and finalize only with honest open scope.

Round 1 computation: constructed exact constant-I Solovev family psi=a(R²-R0²)²+cR²z², P'=-(8a+2c). For a,c,R0>0, 0<psi<aR0^4 bounds compact nested toroidal surfaces with regular toroidal axis. Running stage9 at a=1,c=2,I=1,R0=1,R=1,z=1/2, two primes, under wrapper; output runs/solovev_rank.txt. Script imports X18/M19 only read-only. Rank upper bound, if guards pass, is X18 theorem 673; certificate will establish lower bound.

Notable result (proved, exact Q): compact-torus Solovev seed a=1,c=2,R0=I=1 at R=1,z=1/2 has J9 rank673/nullity58, matching X18 regularity. Two nonzero 673-minors at40009/40031, residues18792/28908; G20, cross=-560e_phi. Complete topology/force balance/rank proof in solovev_theorem.md, script solovev_certificate.py and runs/solovev_rank.{json,txt}. Run completed normally in <1s. This yields a concrete toroidal seed and open dense subset of its specified parameter family, not all toroidal equilibria.
