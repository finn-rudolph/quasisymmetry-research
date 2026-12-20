STATUS 10:50 | now: done, syncing | since last: J2_leanready.md + result.md written; verdict SOUND, one Lean-level gap in the transfer (silent reparametrization of the meridian) closed by Lemma FV | next: orchestrator: please run `swarm/sw run M286 swarm/M286/j2_check.py` (denied to me by the permission mode)

# M286 notes

Start 09:58, deadline 13:58 (4 h). Cores 4-5, 3 GB. Finished early (inbox 10:12: "if quick, finish early").

## Result (see result.md, J2_leanready.md)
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

## Dead ends / process
- `swarm/sw run` denied twice (commands had `SW_TIMEOUT=` prefix; cwd swarm/M286). Not retried (LANE.md).
- A Write was denied while cwd = lean-pressure, then allowed after `cd /home/d92/Code/mhd`. Permission
  rules seem cwd/form dependent.

## Next steps (for a fresh agent)
1. Run j2_check.py; if it fails on sympy forms, fix and rerun; B2 (order-3 iff (B')) is the new test.
2. J2 Lean lane from J2_leanready.md §9 order.
