# C1: zero-field axis, closed poloidal field lines

## Why this lane

Every known obstruction (Garren–Boozer at third order, "B is constant on the axis", the isodynamic argument)
uses a regular axis with B ≠ 0. Gómez-Serrano, Liehr and Taylor prove that smooth non-symmetric toroidal
equilibria exist with B = 0 on the axis and closed poloidal field lines
(`refs/grad_conjecture_counterexamples.tex`: main result l. 528–676, strategy l. 677–880, coordinates and
equations l. 946–1190, solutions at zero curvature l. 1191–1305). Quasisymmetry was tested only for their
straight seeds, the Salat–Kaiser ellipses, which are quasisymmetric only if helical
(`src/salat_kaiser_check.py`).

## Question

Is any member of this class, or of a nearby class with B = 0 on the axis, quasisymmetric without a
Euclidean symmetry?

## What quasisymmetry means when the lines are closed poloidal loops

- (a) Non-resonant, for instance B = B(ψ, θ_B): the two-term and current forms hold with finite C, D. Every
  loop on a flux surface then carries the same profile of B (its maximum and minimum along a loop are flux
  functions), and C(p_axis) = 0 because J·B → 0 on the axis.
- (b) Resonant: B is constant along each loop and differs from loop to loop, B·∇B = 0. This overlaps lane C3;
  you take the case of poloidal loops around a zero-field axis.
- (c) J·B ≡ 0. That is lane C2; exchange findings with it.

## Plan

1. Read the pointed parts of the paper (check first whether it already discusses quasisymmetry or
   omnigenity). Write its first-order system in field-line coordinates into `NOTES.md` and identify the free
   data of its solutions: which functions can be prescribed.
2. Add the quasisymmetry condition in the same coordinates. Count equations against free functions order by
   order in two expansions: in the distance from the zero-field axis, and in the axis curvature around the
   helical Salat–Kaiser seed (s' = 0, α' = const, the only quasisymmetric straight seed). Find the order at
   which the system becomes overdetermined, or show that it does not.
3. If the count allows it, compute solutions on an axis that is not a circle, or on a circular axis with
   cross-sections that break axisymmetry: a series to high order with exact rational coefficients, or a
   numerical solve to round-off followed by a search for the closed form.
4. Verify with `qsdiag` on several surfaces, also close to the axis, and with the Killing defect.

## If the class dies

Write the argument down with its hypotheses: "a zero-field axis with closed poloidal lines cannot be
quasisymmetric unless symmetric" is a statement P2 needs. Then pivot inside the lane: open poloidal-type
lines with B = 0 on the axis, a zero-field axis with non-zero rotational transform away from it, or an
axis on which B vanishes only at isolated points.
