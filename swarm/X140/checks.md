# Replaying the exact checks

X140, R21. Use the repository workstation environment. From the repository
root run

```sh
bash swarm/X140/replay.sh
```

[replay.sh](replay.sh) runs each computation under `swarm/sw run X140`
with one thread and the default 3 GB limit. It runs only one at a time,
with a 180 s cap per script unless overridden by `SW_TIMEOUT`. The
Singular run has its own 150 s cap and goes through
`qslib.singular.run`. The comparison outputs are in
`swarm/X140/scratch/replay/`. Original evidence is the `.txt` file
next to each script. The driver requires the same transcripts, ignoring
only runtime and peak memory at the end of the two Singular status lines.
A failure or difference is reported with exit 3. The
[full replay output](replay.txt) records 29 passes. No random sampling,
finite-field evidence or floating-point root decisions enter these checks.

The separate diagnostic [moment_residual.py](moment_residual.py)
reuses the original scalar calculation and checks the exact discrepancy
before imposing the last quadratic equation. See
[moment §2](moment.md) and [its transcript](moment_residual.txt).
It was added after the suite above. Run it separately from the root.

```sh
SW_THREADS=1 SW_TIMEOUT=60 swarm/sw run X140 swarm/X140/moment_residual.py
```

The proofs of A and B for definite labels and the standalone integer
theorem have **no computational dependency added by this lane**. The
mathematics of each new result is graded CLAIM pending review. The
algebra checks below are exact, internal checks. Only the local finite
pole contradiction in the optional proof uses an elimination too large
to write out conveniently. There are two separate derivations and
calculations of that contradiction. Their common input is (30)–(31).

| Proof | Scripts, with matching `.txt` transcripts | What they check |
|---|---|---|
| [moment](moment.md), [degenerate](degenerate.md), [mixed](mixed.md) | [check_moments](check_moments.py), [rankone_system](rankone_system.py) | Frame matrices, the two differentiated traces, the physical normal derivatives, the X62 matching and transport of $n$. |
| Same | [frenet_audit](frenet_audit.py) | A second route from the scalar potential in the Frenet metric. Harmonicity and the lower equations are imposed before evaluating **both** cubic residuals. Neither cubic equation is used to test the other. |
| [moment](moment.md) | [brief/moment_check](brief/moment_check.py), [planar](brief/moment_check_planar.py) | Brief writer's two scalar calculations at zero quadratic, including the on-shell identity. Only that on-shell equality is needed. |
| [constant energy](constant_energy.md) | [rod_trace](rod_trace.py), [rod_frenet](rod_frenet.py) | Two evaluations of (27), by tensor traces and the scalar Laplacian respectively. |
| [algebraic](algebraic.md) §§2–3 | [pole](pole.py), [pole_check](pole_check.py) | Parameter $\rho=\sqrt{-4u}$. Exact Laurent recurrence and the unit ideal over $\mathbb Q$ on both guards, via Singular. The unit basis, dimension and size are required by the script. |
| [algebraic](algebraic.md) §4 | [pole_time](pole_time.py), [pole_tri](pole_tri.py) | Arclength with Euler derivative, no square-root substitution. Polynomial residuals through degree seven suffice, using two extra orders in the defining equations. Guarded triangular substitutions and exact resultants and gcds via FLINT, with direct checks on the exceptional branch. No Singular needed. |
| [surface](surface.md) | [surface_audit](surface_audit.py) | Bounds on all terms of the derivative estimates over the indicated weight ranges, and endpoint coefficients. |
| [dimension](dimension.md) | [complex_chart](complex_chart.py), [chart_edge](chart_edge.py) | Coordinate change, degrees, leading coefficients, exceptional weight, linear coefficient comparisons. |
| [energy](energy.md) | [bounded](bounded.py), [scale_cubic](scale_cubic.py) | Equation (43), local obstruction and resultant, discriminant and critical values of the cubic. |
| [angle](angle.md) §§2–4 | [affine](affine.py), [affine_check](affine_check.py), [affine_full](affine_full.py), [affine_solve](affine_solve.py) | Explicit coefficient and compatibility tables. Use the first two for the inverse power of $F$ at order $e$, the last two for the full $F^0$ coefficient. The first two leave the higher corrections out deliberately. |
| [angle](angle.md) §5 | [square_audit](square_audit.py), [high_audit](high_audit.py) | Direct arclength residuals of (30)–(31), including all lower weights for the square-root balance and both affine choices. These use a different calculation from the preceding row. |
| [constant energy](constant_energy.md), [energy](energy.md), [angle](angle.md) | [transforms](transforms.py) | Changes of coordinates in (22)–(25), (41), (42), (46) and the particular solution and pole coefficients in (48). |
| [without an extremum](sign.md) | [infinite_pole](infinite_pole.py), [no_sign](no_sign.py) | The order-eight recurrence and contradiction over a quadratic number field, the last two-dimensional end and the leading quadratic resultant. The full resultant and the extra chart coefficient are in [bounded](bounded.py) and [chart_edge](chart_edge.py). |
| [zero shear](zero_shear.md) | [zero_shear](zero_shear.py), [high_time](high_time.py) | The simple infinite-time expansion through order five, the remaining quadratic branch and the order-two obstruction at higher pole order. The real closing argument for the formal survivor is in the proof. |
| [general moments](axis_moments.md) | [axis_moments](axis_moments.py) | Scalar Frenet expansion with all three quadratic coefficients, area, transport and the two differentiated Laplacian identities. |
| [hyperbolic rates](rates.md) | [rates](rates.py) | The two leading polynomial tests from (90) and completion of the square in the weighted integral. |

The exploratory [chart.py](chart.py) hit the workstation time limit.
It is excluded from replay and supplies no evidence. The structural
change of coordinates and finite coefficient checks in dimension.md
replace it. There are no outstanding runs or cluster requests.
