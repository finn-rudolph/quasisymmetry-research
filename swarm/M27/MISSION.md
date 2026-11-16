# M27: the finite statements of the stellarator-symmetric vacuum case, by structure

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M27. Your cores are 4-11
(`swarm/sw run M27 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 4-11` and a `timeout`).
Memory: SW_MEM_GB at most 3 (other lanes share the machine). **Large computations go to the MIT cluster**: a standalone
job in `swarm/M27/cluster/` (inputs or generator commands that run from a clean checkout of branch swarm with
python-flint / sympy / numpy / Singular / msolve and print `EXPORTED <file>`), a README (commands, expected answers, what
each outcome means) and an ASK line on the bulletin. The orchestrator submits them (up to 96 cores and 380 GB on
non-preemptable nodes, more on preemptable ones; hours) and posts results. Note: the cluster has maintenance on 17 Nov
00:00-21:00 (local time there); jobs that cannot finish before it start after it.

## Where things stand

Read `swarm/ORCH/HANDOFF.md` (section 5, direction 1), `swarm/ORCH/referee_round3.md` sections M22, M24, M25, X29 (both),
X34 and the cluster addenda; then `swarm/M25/theorem.md` and `result.md` in full, `swarm/M24/theorem.md`, M22's
`theorem.md`, `swarm/M25/cluster/README.md`, `swarm/ORCH/cluster/JOBS.md`.

M24 and M25 proved: an analytic stellarator-symmetric vacuum QS field with nested flux tori about a closed axis does not
exist, provided four finite statements hold (M25's Theorem L and M24's Theorems 1/2):
- (P_G) no real invariant jet of nominal stage 11 at a point with s a h g k != 0 (four second-jet parameters);
- (U) no real solution of the line system with h = 0 identically and s g a k != 0 at a point;
- (S) on a line with s = 0 identically and g != 0: U = 0 identically (M24's (B) on W != 0);
- (R*) k != 0, s != 0, W = 0 along the line (x-order <= 5) at stage 9 => the helicoid values of chi_xxz, chi_xxy.
All are verified on samples (some exactly over Q). Mod-p evidence on whole sets: complex-only exceptional loci
(4h^2 + k^2 = 0) on planes; X29's umbilic slice excluded for all W at two primes (16 Nov); X34's exact certificate for
B(9) at the slice (1,1,1,1,-1) away from the roots of one polynomial of degree 1342 in k3v0. Pending on the cluster:
M25's U3 (umbilic line, all parameters), Z1 / Z3 (zero strain), AX, G1 / G2 (generic branch on lines and planes),
M24's A1-A3 (R*), M22's parametric B. Brute force on (P_G) with all four parameters looks out of reach (Groebner bases
of the parametric B jobs already exceed 360 GB at F4 degree 15-16).

## Task

**Prove the finite statements by structure, not by sweeping parameters.** M25 turned the pointwise problem into an
overdetermined polynomial ODE system on the symmetry line, with a 12-dimensional phase space on the generic branch and
explicit low-level structure (the principal ODE, Proposition 4; level 3, Proposition 5). Use it:
1. **(S) and (U) first** (they are line statements with few functions). Look for structure that decides them for all
   parameters at once: weights and homogeneity (the dilation normalisation k = 1, the scaling of each level), a
   triangular form after the right change of variables, first integrals, the factorisation at zero strain
   (S1|_(s=0) = 2k^2 (8kh+g) U_im - 4k^2 (5k^2+4h^2+ga-4k') U_re), the complex-only exceptional loci (why 4h^2+k^2 = 0?
   is there a sum-of-squares or positivity reason that would explain realness obstructions in general?).
2. **(R*)**: M24's Lemma S and Propositions R1/R2 already reduce W = 0 to one stage-9 statement; find the structural
   reason (a normal form for W = 0 along the line, Lemma Phi).
3. **(P_G)**: the generic branch. Differential elimination on the 12-dimensional phase space (Rosenfeld-Groebner,
   Thomas decomposition, characteristic sets), the next hidden conditions in closed form, an integrability argument; or a
   proof that the conditions at the next levels are independent (a rank statement with an explicit non-vanishing minor
   that can be proved for all parameters, e.g. by a leading-term / weight argument).
4. If a statement is FALSE: a real exceptional solution (of the line system, or a real jet passing the stage) is itself
   a finding of the first order: verify it exactly, post it as FOUND, and push it to higher stages.

Whatever is decided only mod p is a CLAIM; a Q certificate (Bezout identity verified by exact multiplication) or a
hand proof is needed for LEMMA. Evidence standards as in the README. Final: `swarm/M27/result.md` (each claim with its
evidence level), `swarm/M27/theorem.md` (statements and proofs), `swarm/M27/NOTES.md` (status line at top). Finite jets
and formal solutions are not fields: say so. A parallel lane (M26) is writing the whole chain up; post anything that
changes the chain on the bulletin at once.
