# X79 review (referee, 3 Dec 2026)

Lane: the exceptional tokamaks (Q6 [f67de93b], X26's open item), Astra at maximum effort. Report: `result_1.md`
(18:16) with the closing `result.md` (18:22); cluster rows X79_* of `rounds/R15/JOBS.md`.

**In one paragraph.** The primary question (does the class T contain an exceptional analytic tokamak?) stays open, as
the lane says. What the lane did prove changes how the question is posed. (i) X18's stage-L criterion is
exactly a statement about strain jets: nullity J_L = 4L − 1 + dim V_(L−1)(B). (ii) V(B) is of finite type at
"ordinary" centres (field-line curvature, transverse magnetic shear and one more scalar Γ nonzero), and such centres
are open and dense next to every axis in T. (iii) Together with X25 Theorem P this gives E_all = E_15 and the
converse of Theorem P inside T: a member of T is exceptional exactly when it carries an actual analytic non-Killing
V(B) germ. (iv) The brief's premise that the stage-9 axis rank drops only on the round stratum is false: explicit
off-round members have axis rank 672 (and are regular). (v) Every positive Solov'ev tokamak ψ = a(R²−R0²)² + cR²z²
is regular (exact, all a, c, R0 > 0, I ≠ 0). I re-derived or cross-checked these with my own engine, independent of
X18's and of the lane's assemblies. Grades are below. The angular-mode, inverse-design and sector results are graded
from two check agents' reports and my reading (sections 8-15).

## Verdicts

My scripts and logs are in `review/core/` (`vjet.py` is an independent Cartesian engine for V_n(B): rows div v and
(Dv + Dv^T)B through degree n − 1, columns the degree-n jet of v, built from scratch). All runs are on core 0, 1 GB,
seconds each unless stated.

### 1. Strain-jet reduction (`axis/reduction.md`, formula (1))

*Statement.* At a symmetric analytic or formal background with F(0)C(0) ≠ 0 and nonvanishing Killing generator K,
for X18's full stage L ≥ 3 with both free profiles, dim ker J_L = 4L − 1 + dim V_(L−1)(B). No pressure-gradient
guard; valid at the magnetic axis.

*Grade: accepted in outline.* The proof is a sketch built on X20's lifting (`X20/strain_reduction.md`); I read it
and it is consistent, but it is not written line by line (orders of truncation are asserted, not tracked
equation by equation). Independent numerical evidence is strong: my engine (`review/core/t2_formula1.py`) against X18's `linearize.jacobian` at 9 centres (Solov'ev c = 2 and
c = 4 on the axis, off the axis, at midplane G = 0 points; a generic and a round general-data axis), L = 7, 9, 10, 11
at 40009 and L = 7, 10, 11 at 40031 (`t2_formula1_*.txt`): 63 of 63 agree, including the non-regular ones (round axis
nullity 60, 65, 70; all centres at L = 7). Missing for ACCEPTED: a line-by-line written proof of the order bookkeeping
(or a symbolic identity at general stage).

### 2. Finite type of V(B) (`type/two_step.md`)

*Statement.* For any nonvanishing analytic B at a centre with curvature k ≠ 0, nonzero trace-free transverse shear
σ = M11 − M22 + i(M12 + M21) ≠ 0 and Γ = e2·(2c + (M + M^T)k) ≠ 0: the degree-m strain symbol has dimension m + 4
(m ≥ 2), its once-prolongable part dimension 5, and no degree-m initial term with m ≥ 4 extends two degrees. Hence
dim V_n = n + 9 + dim W_n (W_n = image in 3-jets, n ≥ 6), formal germs converge, and at a guarded symmetric centre
dim ker J_L = 5L + 13 + (d − 6) for large L (d = dimension of the germ space).

*Grade: ACCEPTED* (proof read; the second-prolongation coefficient formulas (7), (10) checked through exact ranks,
not re-derived symbolically). I re-derived the symbol and the first prolongation by hand. With my own engine
(`t5_prolong.txt`), random fields and the non-round Solov'ev axis give symbol dimension m + 4, one-step dimension 5,
and two-step dimensions 4, 2, 0, 0, 0, 0 for m = 2..7; on special sparse fields satisfying the hypotheses (T = N = 0, c = 0; pure symmetric or
skew-plus-shear M; `t8_twostep_special.txt`) the two-step space is 0 for m = 4, 5, 6, and the controls behave as the
proof predicts: σ = 0 leaves 2, Γ = 0 leaves 1. Formula (2) holds on random fields for n = 5..14 and at Solov'ev
c = 2, (1, 1/2) for n = 12..14 (`t1_random.txt`, `t1_random_high.txt`: V_n − W_n = n + 9), which covers every degree
item 4 uses (n ≤ 14). The convergence paragraph is the standard linear-connection argument.

### 3. Transverse shear does not vanish to order four at the axis (`round/shear_free.md`)

*Statement.* At a critical point of ψ with ψ_zz ≠ 0 (R0 > 0, I(0) ≠ 0), the trace-free transverse strain of B has a
nonzero Taylor coefficient of degree ≤ 4; its nonzero set is open dense near the axis.

*Grade: ACCEPTED.* Independent re-derivation (`review/core/t6_shear.py`, `t6_shear.txt`, 57 s): own cylindrical
strain, own perpendicular frame, elimination degree by degree in the Taylor coefficients of W = ∫dψ/I. Degree 0 forces
the round Hessian; vanishing through degree 3 forces W_zz² = 1/8 (as the lane says); degree 4 forces W_zz² = 3/28.
So no solution with W_zz ≠ 0 even over C (the lane's statement, for real data, is weaker than what holds).

### 4. E_all = E_15, and exceptional ⟺ actual non-Killing V(B) germ (`type/bound.md`)

*Statement.* For every member of T: there is an X18-regular centre at some stage iff there is a stage-15 regular
centre; then such centres are open dense in every small axis neighbourhood. A member is exceptional iff it carries an
actual analytic non-Killing V(B) germ at an ordinary centre (then at every ordinary centre).

*Grade: accepted in outline* — only because it rests on items 1 (in outline) and X25 Theorem P (accepted in outline,
`swarm/ORCH/referee_round3.md`, spatial propagation lemma). The argument itself I read line by line and find
complete: the bound dim W_6 ≤ 3 + 5 + 4 + 2 = 14 (each term confirmed sharp at generic points, `t5_prolong.txt`;
dim W_6 = 13 there), the plateau lemma (invariance of W under ∂ − A from row annihilators, flatness from n ≥ 7, parallel
sections are holonomic 3-jets of actual solutions), and the count of eight strict steps from 14 to 6. Ordinary
centres exist next to every axis in T by items 2 and 3 and continuity of k, Γ. Missing for ACCEPTED: item 1 and
Theorem P at full grade. Note for users of the lemma: the constant-rank hypothesis is essential. At the axis of the
design member of item 5 (a non-round axis, where item 2's hypotheses hold), my engine gives dim W_8 = W_9 = 7 and
W_10 = 6 (`t3_design.txt`): a pointwise plateau at n = 9 that is not the germ space. The lemma is stated for open
sets of constant rank and is not contradicted; a pointwise plateau proves nothing (as `axis/strain_test.md` says).

### 5. Off-round stage-9 axis drops (`axis/design.md`)

*Statement.* For every a, d > 0 there is an analytic member of T with axis Hessian diag(a, d) and stage-9 axis rank
≤ 672 (a truncated invariant shear through degree 8). The explicit (a, d) = (1, 2) member has J nullities 59, 64, 68 at
L = 9, 10, 11 (regular at stage 11).

*Grade: ACCEPTED (exact) for the (1, 2) member; accepted in outline for all (a, d).* Evidence: the lane's X18 ranks at
two primes and its exact meridional rank over Q (reran `rational_rank.py`, 0.7 s); independently, my engine built
the field only from the normalized flux W (own Cauchy-Kowalevski solver for design.md (1), own conversion to
Cartesian; `t3_design.txt`): dim V_8, V_9, V_10 = 24, 25, 25 at 40009 and 40031, i.e. nullities 59, 64, 68 by item 1.
Rank over Q ≥ 672 from the primes and ≤ 672 from the exact jet (design.py) and the Q rank. The general construction
(two 2×2 determinants −168d², −672ad²) I read; X18 ranks at (a, d) = (3, 1) and (2, 5) are also 672 at both primes
(`rerun_design_other_ad.txt`). **This refutes the brief's working hypothesis** (BRIEF.md part 1, BRIEF_NOTES "drop set
is the round stratum"): axis rank 673 is not necessary for regularity, and the axis drop locus is not the round
stratum. The brief writer's random-line scans could not see it: the construction fixes data of degrees 5-8.

### 6. Excess nullity at every round axis (`type/round_ray.md` last section, `round/two_step.md`)

*Statement.* At the magnetic axis of every round member of T (a = d, b = 0) and every L ≥ 7, dim ker J_L ≥ 5L + 15;
at L = 9 the axis rank is ≤ 671 on the whole round locus.

*Grade: accepted in outline.* The argument (two harmonic streams survive two prolongations when σ = 0, plus 5 + (n+4)
higher directions and 6 Killing fields) follows from item 2's calculation; round/two_step.md's L = 9 certificate
(determinants c_n d D², exact) reran. My engine on Solov'ev c = 4 and a random round member (`t4_round_40009.txt`,
`t4_round_40031.txt`): V_n − W_n = n + 11 and dim V_n ≥ n + 17 for n = 6..12, equality from n = 8. Missing:
the round second-obstruction statement written for all m with the same care as item 2 (it is a short corollary).

### 7. Elementary divisors 2j, 2j along rays (`type/round_ray.md`, main part)

*Grade: CLAIM.* Not checked beyond consistency with the brief's measured order 2 on rays where the shear is first
order. The lane itself says it does not classify E_all.

### 8. Two-row axis test (`axis/strain_test.md`)

*Statement.* Append the two rows A_x, A_y + Z_x (the meridional strain at the axis point) to the meridional matrix
M_n; δ_n = rank increase. A member of T is regular iff δ_n = 0 for some n. On a round axis nullity 5L + 15 at one
L ≥ 7 already implies regularity; a round exception has stage-9 rank ≤ 670.

*Grade: non-round axis: accepted in outline. Round axis: accepted in outline, except on the subfamily whose
normalized flux s is divisible by (R − ρ)² + z² (both complex separatrices of the axis straight isotropic lines),
where it is CLAIM.* The pieces: the inverse-limit step (nested nonempty affine spaces give one formal germ with the
given axis strain) is sound; the step "a non-Killing axis germ gives one with nonzero strain at the axis point"
(eigenvector of ∂φ modulo Killing, `inverse/axis.md` lines 37-48) was re-derived by the check agent and is ACCEPTED;
the equivalence with E_all uses item 4 (non-round, where the axis itself satisfies item 2's hypotheses) or, on a round
axis, the continuation of item 10. The rank-only corollary on round axes (nullity 5L + 15 at one L ≥ 7 implies
regular; a round exception has stage-9 rank ≤ 670) follows from item 6 and the test, same grade. Reproduced:
`strain_test.py` (0.6 s, PASS) and `query.py --stages 7 8 9` (0.2 s); independently my engine gives δ = 2, 1, 0 at
L = 7, 8, 9 for Solov'ev c = 4 and nullities 55, 57, 60 (`t4_round_*.txt`), as the lane states.

### 9. Positive Solov'ev tokamaks are regular (`round/solovev.md`, `solovev/proof.md`)

*Statement.* For all a, c, R0 > 0 and real I ≠ 0, ψ = a(R² − R0²)² + cR²z², I constant, P' = −(8a + 2c) has a
stage-9 X18-regular centre arbitrarily close to its axis. Off c = 4a the axis itself has rank 673; on c = 4a a moving
midplane centre has rank 673, transported to guarded centres by analytic continuation of a nonzero minor.

*Grade: ACCEPTED (exact).* I read the certificate code (`round/solovev_plane.py`, `solovev_blocks.py`,
`solovev_resultant.py`, `solovev/reduce.py`, `round/solovev_moving.py`): pivots and row divisions only by units on
ac(c − 4a) ≠ 0 (resp. recorded irreducible factors, each re-ranked exactly over its residue field); all minors of the
two residual blocks; resultants in k = a² and fibre gcds over Q[x]/(h) for each factor h of the resultant gcd. The
logic is sound. Reran both: PASS (14 s and 23 s; `review/core/rerun_solovev_*.txt`). Cross-check of the lane's
pencil with two independent engines (my vjet.py and X18's Jacobian) at 12 sample points, two primes
(`t7_solovev.txt`): 8 random (a, c) axes (nullity 58), round axis c = 4a (60), and round moving centres
ρ = 2, 3/2, 5/4 (58). The characteristic-zero elimination runs on the lane's pencil only; its equations agree with
both independent engines at all 24 evaluations.

### 10. Axis germs: finite angular spectrum and continuation across a round axis (`modes/axis_spectrum.md`, `modes/continuation.md`, `round/continuation_audit.md`)

*Statements.* (a) At the axis of any member of T the strain germ space is finite-dimensional, annihilated by some
p(L_K) of degree ≤ 165, and a germ is fixed by its meridional one-jet along the axis arc. (b) Every exceptional member
has an analytic non-Killing strain germ at its magnetic axis, round axes included; formal axis germs converge.

*Grades.* (a) accepted in outline: the injectivity in Section 4 and the mode equations were checked by hand; an
independent angular pencil (`review/modes/pencil_check.py`, `pencil_special.py`) confirms ker M(t) ⊂ ker P for
n = 5..9 on generic, round and four special fluxes, and t = 0, ±i give exactly the Killing modes. Missing: an
independent derivation of the curvature identities (3), (4) (`check_curvature.py` uses the lane's own formulas).
(b) Section 1 of continuation.md accepted in outline for every member whose normalized flux is not divisible by
(R − ρ)² + z²: symbol (B × n)(n·X)^j, non-characteristic crossing det = 2(B·ξ)³, characteristic divisors through the
axis are components of s = 0, n·n ≡ 0 on a branch only for a straight isotropic line, Hartogs on the punctured bidisk.
Sections 2-4 (both separatrices straight isotropic: the irregular-factor exclusion by pressure and the passage from
regular singular to analytic at the crossing) are CLAIM: the closed-form pieces were checked (Δ*s = 4f' − f/R,
f = C0√R − αR − βR³/5), but equations (2)-(3), the balance (4) and Section 4 were not re-derived. Section 5
(convergence of formal axis germs) inherits these grades. Non-round axes do not need continuation (item 2 applies on
the axis).

### 11. Inverse design at the axis (`inverse/axis.md`, `inverse/one_coefficient.md`, `inverse/finite_test.md`)

*Statements.* (a) The Cauchy and profile data of a member with a non-Killing axis germ are fixed above flux degree 7
by finitely many scalars (rational recursion charts). (b) With profiles and all other coefficients fixed, on every
nonzero real Cauchy line at a degree m ≥ 10 at most 330 settings can be exceptional (≤ 165 circles in the harmonic
plane); off round at most 8 from m ≥ 7. Hence E_all has unbounded codimension and no uniform stopping order exists for
the two-row test if E_all ∩ T ≠ ∅. (c) A finite semialgebraic test of unknown order decides the joint formal problem.

*Grades.* (a) accepted in outline: structure and the h-coefficient checked; the closure formulas (3), (4) not
re-derived. (b) accepted in outline (degree-9 pencil constant along the line for m ≥ 10, so deg p ≤ 165; dim U ≤ 2;
harmonic versus non-harmonic coefficient; q × q minor of degree q in c); for round axes conditional on item 10(b).
These are bounds on *candidates*; no exceptional member is produced. (c) CLAIM (read, plausible, standard real
algebra; the converse of the equivalence not checked).

### 12. A family that defeats any finite sampling (`inverse/sampled_centres.md`)

*Statement.* R0 = 2, I ≡ 1, P(ψ) = 3/2 − 3/[2(1 − 2ψ)²]; Cauchy data on R = 2 interpolating a guarded hyperboloidal
exception to any prescribed order at finitely many points. The rational example (axis Hessian 12 Id, round) has
nullities 59, 74, 89 at L = 9, 12, 15 at both z = 7/240 and z = 9/380, while every member is stage-9 regular at
z = 1/200 (G = 23/4, dF∧dG(∂R, ∂z) = 414, nullity 58).

*Grade: ACCEPTED (exact) for the rational example; construction accepted in outline.* Lane rerun PASS (1.7 s).
Independent: the check agent rebuilt the fields from the closed-form hyperboloid T = √(4Z² − 2R²) and its own
Cauchy-Kowalevski solver and ranked them with my engine (`review/modes/sampled_check.py`, `sampled_check.txt`): 59,
74, 89 at both sample points and 58 at the witness, two primes; G and dF∧dG exact in sympy. Class T verified (a = d
= 12, b = 0, I0 = 1, P1 = −6). Every member is regular at the witness because the perturbation carries (z − z*)^15.
Scope: sample points on the Cauchy line R = R0; no lower bound on the nested-torus tube, so the samples need not lie
inside it.

### 13. Round λ = ±i generalized eigenspaces are Killing (`modes/nonzero_modes.md`)

*Grade: CLAIM.* Two reproductions rerun and match (`nonzero_jordan.py aligned --n 6 --std`, 1.2 s;
`mixed_skew_fibres.py`, 1.0 s). The chart split was read, not re-derived; discarding a degree-32 factor and a quadratic
mod 40009 is valid only if reduction mod p commutes with the resultants (leading coefficients nonzero mod p), which
was not verified. Missing: an independent engine for the λ = i Jordan system and a check that the case split is
exhaustive.

### 14. Angular sectors (`axis/inverse.md`, `axis/generic.md`, `axis/projective.md`, `modes/tilted_shear.md`, `round/tilted_jordan.md`, `inverse/rotation_round.md`, `round/real_round.md`)

These are necessary-condition (candidate) results in the decomposition of a possible non-Killing axis germ by angular
exponent λ (item 10(a)). Independent check of the first-order reductions (`review/sectors/check_reduced.py`, sympy,
own cylindrical strain formulas): the centred mode v = e^{λφ}(A, R d e, Z) and the Jordan mode v = (A, R d e, Z + βφ)
reduce from div v = 0, (sym Dv)u = 0 exactly to the lane's equations (with β = 0 also design.md (2)). The higher-degree
recursions (slot bookkeeping) were not re-derived; the lane's own rational residual checks at witnesses pass on rerun.

| Result | Scope | Grade |
|---|---|---|
| Round rotational Jordan (λ = 0, source α∂φ + β∂z, α ≠ 0), h = 0 excluded (`inverse/rotation_round.md`) | round axis, all g > 0 (real), all profiles and mode data | ACCEPTED (exact, computer-assisted; single implementation of the recursion): guarded Q basis [1] for j = 0 (0.1 s), Macaulay minors and t-resultant gcd 1 for j ≠ 0; reruns of `rotation_zero.py`, `rotation_zero_elim.py --count 6`, `rotation_verify.py` reproduce |
| Same, pressure relation at degree 4 and proper (h, g)-only obstruction for h ≠ 0 | | accepted in outline; h ≠ 0 chart: two-prime CLAIM (ROR1/2) |
| Tilted translational Jordan, generic Hessian excluded (`round/tilted_jordan.md`) | all higher data free | ACCEPTED (exact, computer-assisted; `jordan_generic.py` PASS, 6 s) |
| Same, line (ℓ, t) = (3, 1) for all g ≠ 0; candidate Hessians of dimension ≤ 1 in (ℓ, t, g) | | accepted in outline (`line_pencil.py ... --expect-gcd-power 49` PASS, 10 s; symbolic-tail and endpoint-grid certificates not rerun); rest two-prime CLAIM (JTR1/2) |
| Centred tilted λ ≠ 0 with zero axis value: slice (ℓ, β, g) = (3, 1, 4) excluded; generic Hessian excluded (`modes/tilted_shear.md`) | | ACCEPTED (exact; `tilted_slice.py` basis 1, 0.4 s; `jordan_generic.py --sector centered` PASS); λ = −2b and the six-scalar reduction accepted in outline; full sector two-prime CLAIM (TSC1/2) |
| Invariant shear (λ = 0): nine necessary equations in eight numbers (`axis/inverse.md`) | | accepted in outline |
| Invariant shear: finitely many candidates over (f3, V0, S2) at every admissible Hessian (`axis/projective.md`) | candidates (necessary equations) | ACCEPTED (exact, computer-assisted; `boundary_slice.py --verify-three` PASS) |
| Invariant shear: candidate fibre dimension ≤ 1 at generic Hessian and at (1, 2); `axis/generic.md` resultants | | accepted in outline |
| Invariant shear at (a, d) = (1, 2), six inputs free: unit ideal at 40009 and 40031 | | two-prime CLAIM (rerun `cluster_shear.py fixed`, UNIT, 3.6 s, same hashes) |
| Real λ ≠ 0, pure meridional shear, round axis (`round/real_round.md`) | sub-chart A_x(0) = 0 | generic (λ², d²) excluded: ACCEPTED (exact, computer-assisted; `real_fibre.py` PASS); slice (2, 4) accepted in outline; "at most three λ² at d² = 4": CLAIM |
| Universal invariant shear (eight parameters) | | no answer (SHU1/2) |

### 15. Cluster results (rounds/R15 JOBS rows X79_*)

All eight inputs regenerated from the pinned commits (git archive; seconds each, SHU about 7 min, < 0.5 GB) reproduce
bit for bit (`review/sectors/regen_hashes.txt`): TSC1/2 aa3ff4b3../c6dba934.. (2fa435e), JTR1/2 7e4ed6fc../48140cf0..
(89a1863), ROR1/2 e216cde8../bdef5bd5.. (39e89e4), SHU1/2 fdd134a0../0ce9f8ff.. (2450448). Each slurm log's checkout
line matches its pin. Answers: TSC1/2, JTR1/2, ROR1/2 "UNIT" from msolve -g 1 -l 44 at 40009 and 40031, guards as
Rabinowitsch inverses written by `qslib.msolve.write_input` (TSC, JTR: ℓ V0 t g (ℓ − t), weight 16; ROR: μ a b(1 − b)
(−a − 2μ(1 − a)²), weight 4); read correctly (two-prime CLAIM each, as the lane says). SHU1/2: killed at the 348 GB
cap after 3009 s and 2811 s, exit 3: no answer, reported as no answer. Logs contain only home-relative paths and node
names; no user names or e-mail addresses.

## Errors and overstatements

- `BRIEF.md` (What is wanted, part 1) and `BRIEF_NOTES.md` ("The only axis drop measured is the round-Hessian
  stratum"; "the measurements say the drop set is the round stratum"): the working hypothesis is false (item 5). Not
  the lane's error; the lane refuted it. Random-line scans cannot see a drop family fixed by data of degrees 5-8.
- `result_1.md` line 10 (results table, second row: "Every exceptional member has an analytic non-Killing strain germ at its
  magnetic axis, also for a round axis"), and `result.md` line 3 ("For a round axis, rank 671 at stage nine already
  guarantees such a centre"): correct statement: proved in outline except for members whose normalized flux is
  divisible by (R − ρ)² + z² (both axis separatrices straight isotropic), CLAIM there. The same caveat applies to the
  round cases of `axis/strain_test.md` and `inverse/one_coefficient.md`.
- `result_1.md` line 30 ("For every round tokamak the generalized angular eigenspaces at λ=±i consist exactly of
  Killing fields"): CLAIM (internally checked exact certificates, not refereed), not a proved statement.
- `axis/reduction.md` line 3 calls (1) a "written proof"; it is a proof sketch on top of X20's lifting (grade in outline).
- `axis/design.md` line 3 ("complete written proof") for all a, d > 0: accepted in outline; the (1, 2) instance is exact.
- `round/shear_free.md` line 50 ("cannot vanish for real data"): understated; vanishing through degree 4 is
  impossible for W_zz ≠ 0 also over C (degree 3 forces W_zz² = 1/8, degree 4 forces W_zz² = 3/28).
- `modes/axis_spectrum.md`: `check_curvature.py` is presented as a check of the curvature identities but builds its
  matrices from the lane's own formulas (self-consistency only).
- `round/tilted_jordan.md` first paragraph: "codimension at least two" means in the three-dimensional (ℓ, t, g) space
  with g ≠ 0 (say so).
- No overstatement found in the reading of the cluster answers (`result.md`, `result_1.md`, `JOBS.md`).

## Relation to the graph

No accepted fact is contradicted. Proposed new facts (for the graph merge; statements with scope):

- **X18's criterion in strain form (X79, `axis/reduction.md`)** — new. At a symmetric analytic or formal background
  with F(0)C(0) ≠ 0 and K ≠ 0 (no guard on dp, G, dF∧dG; valid at the magnetic axis), for stage L ≥ 3 with free
  profiles: dim ker J_L = 4L − 1 + dim V_(L−1)(B), V_n = degree-n jets with div v = 0 and (Dv + Dv^T)B = 0 through
  degree n − 1. The regular nullity 5L + 13 is dim V_(L−1) = L + 14. V(B) depends only on the direction of B.
  Grade: accepted in outline; 63/63 agreements with X18's Jacobian at 9 centres, L = 7-11, two primes, independent
  engine (X79 REVIEW item 1). Related: [d3ebfed3] (stage-L conditions linear in the strain, X24).
- **Finite type of V(B) at ordinary centres (X79, `type/two_step.md`)** — new. For any nonvanishing analytic B at a
  centre with field-line curvature k ≠ 0, transverse shear σ ≠ 0 and Γ = e2·(2c + (M + M^T)k) ≠ 0 (definitions in
  `type/two_step.md`): no degree-m strain initial term with m ≥ 4 extends two degrees; dim V_n = n + 9 + dim W_n
  (n ≥ 6, W_n = 3-jet image); formal germs converge; the germ space has dimension ≤ 14 and is determined by 3-jets.
  Grade: ACCEPTED (REVIEW item 2). The linear analogue of [b3921fdc] (M21, nonlinear vacuum on U).
- **Transverse shear at an elliptic axis (X79, `round/shear_free.md`)** — new, incidental. For ψ with a critical point,
  ψ_zz ≠ 0, I(0) ≠ 0: the trace-free transverse strain of B has a nonzero Taylor coefficient of degree ≤ 4 (also over
  C). Grade: ACCEPTED (independent elimination, REVIEW item 3).
- **Exceptional tokamaks: E_all = E_15 and the converse of Theorem P (X79, `type/bound.md`)** — new, under Q6
  [f67de93b] and next to [2abeef12], [26a5016c]. For every member of T: an X18-regular centre exists at some stage
  iff a stage-15 regular centre exists, and then on an open dense set of every small axis neighbourhood. A member of
  T is exceptional iff it carries an actual analytic non-Killing V(B) germ at an ordinary centre (then at every
  ordinary centre). Grade: accepted in outline (uses the strain-form fact, in outline, and X25 Theorem P, accepted in
  outline in referee_round3; the argument itself read in full, REVIEW item 4).
- **Off-round axis rank drops (X79, `axis/design.md`)** — new. For every a, d > 0 there is an analytic member of T
  with axis Hessian diag(a, d) and stage-9 axis rank ≤ 672; axis rank 673 is not necessary for regularity. The
  explicit (a, d) = (1, 2) member has axis J nullities 59, 64, 68 at L = 9, 10, 11 (regular at stage 11). Grade:
  ACCEPTED (exact) for (1, 2); accepted in outline for all (a, d) (REVIEW item 5).
- **Round axes: excess nullity at every stage (X79, `type/round_ray.md`, `round/two_step.md`)** — new. At the axis
  of every round member of T (a = d, b = 0), dim ker J_L ≥ 5L + 15 for all L ≥ 7; stage-9 axis rank ≤ 671. Grade:
  accepted in outline (REVIEW item 6).
- **Two-row axis test (X79, `axis/strain_test.md`)** — new. δ_n = rank([M_n; E]) − rank(M_n), E the two meridional
  axis-strain rows: a member of T is regular iff δ_n = 0 for some n. Round corollary: axis nullity 5L + 15 at one
  L ≥ 7 implies regular; a round exception has stage-9 axis rank ≤ 670. Grade: accepted in outline off round;
  on round axes accepted in outline except for the subfamily with normalized flux divisible by (R − ρ)² + z², CLAIM
  there (REVIEW items 8, 10). Exact tool: `axis/query.py` (rational data, seconds).
- **All positive Solov'ev tokamaks are regular (X79, `round/solovev.md`)** — new; extends [bc834f11] (c = 2) to
  ψ = a(R² − R0²)² + cR²z², I ≠ 0 constant, P' = −(8a + 2c), all a, c, R0 > 0: a stage-9 regular centre exists
  arbitrarily close to the axis (the axis itself if c ≠ 4a). Hence X25 Theorem A / X26 Theorem C apply to the whole
  family. Grade: ACCEPTED (exact) (REVIEW item 9). **Update [fc7022a9]**: its sentence "No finite-jet neighbourhood
  theorem for every c" is out of date.
- **Finite sampling cannot certify exceptionality (X79, `inverse/sampled_centres.md`)** — new, a caution. An explicit
  round member of T (R0 = 2, I ≡ 1, P = 3/2 − 3/[2(1 − 2ψ)²]) has excess nullity through L = 15 at two guarded points
  and is regular at a third. Grade: ACCEPTED (exact) for the rational example (REVIEW item 12).
- **Axis germs (X79, `modes/axis_spectrum.md`, `modes/continuation.md`)** — new. Axis strain germs form a finite
  angular spectrum (exponential-polynomial in φ, fixed by the meridional one-jet on the axis arc): accepted in
  outline. Every exceptional member has a non-Killing analytic germ at its axis: accepted in outline, except the
  straight-isotropic subfamily (CLAIM) (REVIEW item 10).
- **Data of exceptional members (X79, `inverse/axis.md`, `inverse/one_coefficient.md`)** — new. Above flux degree 7
  the Cauchy and profile data of a member with a non-Killing axis germ are fixed by finitely many scalars; along any
  real Cauchy line at degree m ≥ 10 at most 330 settings are exceptional (8 off round from m ≥ 7). Grade: accepted in
  outline, round axes conditional on the continuation (REVIEW item 11). Candidates only; no exceptional member found.
- Round λ = ±i modes Killing (`modes/nonzero_modes.md`): CLAIM (REVIEW item 13).
- **Angular sectors (X79, REVIEW item 14)** — new, as necessary conditions on a possible non-Killing axis germ:
  round rotational Jordan with h = 0 excluded (ACCEPTED, exact); tilted translational Jordan and centred tilted λ ≠ 0
  excluded at generic Hessian (ACCEPTED, exact); invariant shear: finitely many candidates over (f3, V0, S2) at every
  Hessian (ACCEPTED, exact); real λ ≠ 0 pure shear at a round axis excluded on a Zariski-open set (ACCEPTED, exact).
  Full sectors TSC, JTR, ROR: two-prime CLAIM (unit at 40009 and 40031). These are best recorded as one fact with
  sub-items under the new "exceptional tokamaks" fact, not as separate facts.

## Open questions

1. (Q6, tokamak item, now sharp.) Does any member of T carry an actual analytic non-Killing V(B) germ at an ordinary
   centre? By REVIEW item 4 this is equivalent to E_all ∩ T ≠ ∅. Since V(B) depends only on the direction field, this
   is a question about the normalized flux W and the two normalized profiles U = I', V = P'/I only.
2. The straight-isotropic subfamily: are there members of T whose normalized flux is divisible by (R − ρ)² + z²
   near the axis? If none (or all regular, e.g. by the two-row test), continuation.md Sections 2-4 are not needed.
3. Is there a uniform order n0 such that δ_(n0) = 0 for every regular member of T? (X79 shows: no, if E_all ∩ T ≠ ∅;
   the moving-centre stage 15 is uniform.)
4. The invariant-shear sector (λ = 0, strict): the universal eight-parameter system is undecided (SHU1/2 ran out of
   memory at 348 GB); is it empty over Q?
5. Characteristic-zero certificates for the three two-prime units (TSC, JTR, ROR): lift a sparse Nullstellensatz
   identity or use exact low-dimensional minors, as the lane proposes.

## What it answers

- **The primary question** (E_all ∩ T empty?) is not answered. The lane proved the exact reformulation (REVIEW
  item 4): exceptional ⟺ an actual non-Killing V(B) germ, and the stage needed is uniform (15). This is the converse
  of X25 Theorem P inside T, which the brief listed as unknown.
- **Part 1 of the brief** (axis rank 673 off the round stratum) is false, not unproved: off-round members with axis
  rank 672 exist and are regular. The lane replaced the axis rank by the right invariant, the axis strain (two-row
  test), and showed that the round-axis rank drop of two is a pair of spurious high tails present at every stage.
- **Part 2** (round stratum): answered in the sense needed — the two extra directions are high tails that never carry
  axis strain; only δ_n matters, and rank 671 (nullity 5L + 15) already gives regularity.
- **Part 3** (what survives): the angular sectors were cut down (sectors below), but no exceptional member was found
  and none was excluded in general.
- **Premise check.** The brief asked the right question (Q6's tokamak item), but its suggested route rested on a
  hypothesis drawn from random-line scans ("the drop set is the round stratum"). A drop locus fixed by data of degrees
  5-8 has high codimension and is invisible to such scans. The lane spent little time on the false route and found
  the correct invariant; the brief cost nothing serious, but future briefs should state scan-based hypotheses as
  hypotheses and ask for a construction attempt against them.
- **For the equilibrium problem.** Every positive Solov'ev tokamak now has X25/X26's finite-jet axisymmetry
  neighbourhood (ACCEPTED exact): analytic QS equilibria with a compact regular pressure surface whose jet near any
  such tokamak is close enough are axisymmetric. For general members of T, rigidity holds unless the member carries a
  non-Killing strain germ. Remaining cases unchanged in kind: finite distance from tokamaks (neighbourhoods not
  quantified), smooth non-analytic configurations, equilibria outside T (I0 = 0, P'(0) = 0, degenerate or hyperbolic
  axes), and any exceptional member of T if one exists.

## Tools and techniques

- **Strain-jet engine (formula (1)).** X18's criterion needs only V_(L−1)(B), a matrix of 4·C(L+1,3) rows and
  3·C(L+2,3) columns (480 × 495 at L = 9, vs 673 × 731 for J_9), or the meridional 120 × 135 matrix of
  `axis/reduction.md` (4). My `review/core/vjet.py` (independent, ~150 lines) ranks L = 13 in 2 s and L = 15 in 5 s
  (one core). Any symmetric seed (Q6's open seeds: X20's hyperboloidal pressure seed at higher contact, isodynamic seeds)
  can be screened this way; the criterion depends on the field direction only.
- **Finite type plus flat-connection plateau (type/two_step.md, type/bound.md).** Counting the first two
  prolongations gives a uniform stage bound and identifies the first plateau with the actual germ space. The same
  argument could give uniform stage bounds for the nonlinear finite-type results ([b3921fdc], [08c1c707]) and for
  other symmetry classes (helical, screw).
- **Two-row axis test** (`axis/query.py`): exact over Q in seconds for rational data; a positive certificate of
  regularity at the axis that does not need guarded centres.
- **Inverse design against criteria** (`axis/design.md`, `inverse/sampled_centres.md`): constructing members that
  match an exceptional model to prescribed order at chosen points is a cheap way to test any proposed finite
  criterion. Worth using before a brief adopts one.

## Important

- **No accepted fact is shown wrong.** One accepted fact is out of date: [fc7022a9] says "No finite-jet neighbourhood
  theorem for every c"; every positive Solov'ev tokamak (all a, c, R0 > 0, I ≠ 0) now has one (ACCEPTED, exact).
- **The brief's working hypothesis is false**: stage-9 axis rank 673 is not necessary for regularity and the axis
  drop locus is not the round stratum (explicit regular off-round members with rank 672). Nothing in the graph states
  the hypothesis, but later briefs on Q6 must not assume it.
- **The tokamak item of Q6 is now an exact question** (REVIEW item 4, accepted in outline): E_all ∩ T ≠ ∅ iff some
  member of T has a non-Killing analytic V(B) germ; stage 15 suffices. The graph merge should record it under Q6.
- The round-axis statements that use continuation carry a CLAIM-level exception (normalized flux divisible by
  (R − ρ)² + z²); graph text must keep it.

## Next steps

1. **(Lane, recommended) The exceptional-direction-field system.** By items 2 and 4, exceptionality at an ordinary
   centre is the existence of a parallel subbundle of rank > 6 for an explicit connection on the ≤ 14-dimensional
   bundle W_6 (curvature and invariance conditions are analytic in the jets of the field direction). Write these
   conditions for the direction field (W_y, 1, −W_x) of T, i.e. as PDE in the normalized flux W and the profiles
   U, V, and decide whether the coupled system (with normalized GS) has a solution with an elliptic critical point.
   This is a finite overdetermined system, so finite-type/Cartan-Kähler methods apply; the lane's angular sectors and
   the axis two-row test give the low-order data. Exact over Q where possible.
2. **(Small) Close the straight-isotropic subfamily.** Decide whether members of T with normalized flux divisible by
   (R − ρ)² + z² exist; if they form a small family, run the two-row test on it in exact arithmetic. This removes the
   only CLAIM-level exception in the round-axis results.
3. **(Small) Screen Q6's other open seeds with the strain-jet engine** (X20's hyperboloidal pressure seed at higher
   contact, isodynamic seeds, X26's polynomial families with parameters, as round/solovev.md did for Solov'ev): the
   V(B) matrix is several times smaller than X18's J_L and stage 15 costs seconds.
4. **(Optional) A line-by-line written proof of formula (1)** with explicit truncation orders (or a symbolic identity
   at general L); it would raise items 1 and 4 to ACCEPTED (with Theorem P at full grade).
5. Invariant-shear sector: only with a reformulation that changes the size (the lane's ℓ = 1, S2 = g c proposal);
   another 380 GB run of the same system is not worth it.
