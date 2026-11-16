# X36 notes

Status: active, 2026-11-16. Protocol and mission references read in requested order.

## Scope and working decisions

Only swarm/X36 is writable. Root alone syncs via swarm/sw. Python only via
swarm/sw run X36, at most 4 GB and one heavy process. No network or packages.
M24's accepted pressure propagation needs S_(u/a)=O(rho^2) and nonconstant
P=p+F/2 on the line. X32's t=0 pointwise jets all admit symmetric continuations,
so the base-case test must impose vanishing strain along the line, not at one point.
Finite jets will never be described as fields; modular calculations are CLAIMs.

## Round 1

Read referee sections X27,X29,M22,M24,X32,M19,X24 and the mission's proof/model
references. Plan: adapt a private copy of X32's exact syzygy model with line
strain conditions and quadratic normalized-witness targets; test small stages
and fixed slices before preparing parameter jobs. Subagents pressure_r and
pressure_global independently analyze the W=0 families and conditional global
pressure theorem, respectively; each writes only distinct files in X36 and
runs no heavy computation. Their findings remain unreviewed until incorporated.

Next: inspect X32 implementation; build exact line constraints and audit the
normalization against the original M19 equations; advance stage by stage.

## Round 2 (model implementation / first probe)

Private X32 copies mhs_model.py, syzygy_model.py, symbol.py now write X36.
line_model.py implements polynomial line numerator
2 C F^2 a S_v = C(F sym_2 DN - sym_2(N tensor dF))
               -F(C'-D) sym_2(N tensor dp), v=u/a.
At level L it adds both xy/xz line coefficients through x^(L-2),
retains full top coefficients, and tracks v_y,xx and v_z,xx. Constant
pivots only. Independent subagent audit confirms formulas/truncations;
full audit pending. Initial fixed slice (1,0,1,0,0,0,0), t=0, P'=2:
mod32003 saturated targets nonunit through L6; L7 first solve timeout30s.
This is not yet a characteristic-zero counterexample or a failed B_p theorem.
Run Bbasic_32003.txt is active (600s cap, 4GB); poll until ended.

Analytic findings pending full proof review: pressure G=0 cylinders allow
arbitrary radial field profiles (vacuum helicoid values cannot transfer).
Conditional global pressure result should conclude symmetry, not nonexistence.
