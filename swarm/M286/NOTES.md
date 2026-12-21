STATUS 10:39 | now: waiting for run 2 (orchestrator) | since last: run 1 read: all 30 FAILs are script bugs (9 control mislabel, 21 16-digit sp.solve of (B)); both fixed in j2_check.py; result.md final, verdicts kept | next: orchestrator runs `SW_CORES=16-19 SW_MEM_GB=2 swarm/sw run M286 swarm/M286/j2_check.py > swarm/M286/j2_check_2.txt 2>&1`; then I read it

# M286 notes

Start 09:58, deadline 13:58 (4 h). Cores 4-5, 3 GB. Finished early (inbox 10:12: "if quick, finish early").
Resumed 10:3x for run 1 of j2_check.py (orchestrator ran it; rc 3, 55 OK, 30 FAIL lines). New deadline 12:32.

## Result (see result.md, J2_leanready.md; first version kept as result_1.md)
- M280's J2 proof: sound; no mathematical gap. Hand re-derivation of A, B, C, C', D0-D5, Lemma T, D4,
  transfer, consequences.
- Lean-level gap: transfer Step 4 identifies the Y-line advance (family parametrization) with Theta(psi)
  of Step C (X-flow parametrization) -> needs reparametrization invariance (not in Mathlib).
  Repair: Lemma FV (first variation of int omega |Gamma_theta| over closed curves on levels), J2_leanready §7.4-7.5.
- Simplifications: Lemma Cl (no one-sided calculus); L0 (HasFluxStrengthJet -> zero 2-jet, Phi_2 has a
  tau'' term); A.3/A.5 constancy via the chart; shape map by inverse function theorem with det factored;
  Lemma T in t with explicit boundary term Q_g ~ sin t (2 rho (xi-xi0)(x-a0) = kappa_eta (x-x-)(x-x+)).
- B4 route: CK only in B4.4 §1 side claim / referee's order-two new fact (off route). B4.4 uses
  6102a54e = Lean 31 MagneticTimeAnalytic, not CK. J2's consumers (S.1, S.2, E1c, O.4/E2a, E2b) use only
  the three consequences of B4.5 §2.

## Run 1 (j2_check.txt) diagnosis
- OK: Part A 25/25; B1 12/12 (GS 2-jet: F=Phi0, XF=Phi1 at 1e-39 for every a1); C direct Theta' = (C_Phi)
  12/12, rel <= 9.2e-23, general strength, no transport formula; controls a1=0 fail order 3 as they should.
- FAIL, 9 lines: [a1*+0.25] is a control but `tag.startswith('a1*')` sent it to the at-a1* tests. Its data
  (order-3 spread 1.84/0.716/26.3) are the expected control failure. Fix: explicit on_B flag.
- FAIL, 21 lines: a1*, K1, P1 from sp.solve on Floats (rational recast) -> ~16 digits. Evidence: order-3
  spread linear in a1, slope 7.36/2.87/105 from both controls; spread/slope = delta a1 = 4.7e-17/7.6e-18/1.1e-16,
  rel 5-7e-17 at all shapes; identical spreads for both (p'',a'') at same a1. D4(ii) rel 1e-16 same cause.
  Fix: linear_eq_to_matrix + mp.lu_solve at 40 digits, residual test < 1e-35, assert on free symbols.
- Fixed script parses (ast.parse). Not run by me (instruction: stop after editing).
- Expected run 2: rc 0, ALL OK, 82 OK lines.

## Dead ends / process
- `swarm/sw run` denied twice (commands had `SW_TIMEOUT=` prefix; cwd swarm/M286). Not retried (LANE.md).
- A Write was denied while cwd = lean-pressure, then allowed after `cd /home/d92/Code/mhd`. Permission
  rules seem cwd/form dependent.

## Next steps (for a fresh agent)
1. Read j2_check_2.txt. If ALL OK, add one line to result.md (B2, D4(ii) at full precision). If not, result.md
   "What a failure in run 2 would mean" says which failures would be real.
2. J2 Lean lane from J2_leanready.md §9 order.
