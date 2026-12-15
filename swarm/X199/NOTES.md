STATUS 21:33 | now: checking unrestricted P4 pivots | since last: Lean proves analytic propagation, polynomial ODE analyticity, zero norm, eight-jet reduction | next: solve DQ₂,C₃₂ for third jets

X199 works on 20 in lean-pressure only. Use its TaylorField modules and
PressureRowModelVars for RatesOn and smoothness. The four-row pilot
identification restricts profile constants and cannot be assumed.
Preserve arbitrary frequency unit as in X158 A. Main mathematical cost is
the compactification in X153 P, G, S and the Fourier change in X158.

21:33. The first seven modules build, ending in ParticularAlgZero.lean.
Use QS.ParticularAlg.propagate at one point once the smooth subinterval
is known. On positive G the planned proof uses DQ₂ and the reduced C,
with rows through degree 3 recomputed at arbitrary j₂, j₄ and B₀₃.
The high jet combinations are 8(pD³p+YD³Y), 24(YD³p−pD³Y).
Inputs and dependent modules are in progress. IO slowdown at 21:29,
swap full and the Lean reader in D state, no OOM in this lane.
The sandbox mounts the worktree Git index read-only. Commit with
preapproved Git, verify clean lane, then sync with a copy of that index.
