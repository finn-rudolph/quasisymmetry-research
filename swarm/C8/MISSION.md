# C8: non-analytic, glued and weak solutions

## Why this lane

Every obstruction found so far is a statement about formal power series (jets at a point, expansions near an
axis) or assumes B ≠ 0. A smooth solution need not be analytic. This lane hunts for solutions that live
exactly where those arguments are silent, and reports honestly how degenerate each one is. Even a degenerate
example matters: it fixes the hypotheses that any nonexistence theorem (P1, P2) must carry.

## Starting points

1. **Field-free gap.** The racetrack argument of `reports/quasisymmetry.tex` ("at a smooth junction the jet is
   invariant under both Killing fields") allows a junction where the field is zero. Take an inner solid torus
   carrying an equilibrium that is axisymmetric about an axis A₁ and whose field vanishes, with all
   derivatives or to order k, on its boundary surface; a gap with B = 0 and constant p; and an outer toroidal
   shell that encloses the inner torus and carries an equilibrium axisymmetric about a different axis A₂,
   again vanishing at both boundaries. A smooth ψ with nested toroidal level sets interpolates across the gap.
   Each surface with B ≠ 0 is quasi-axisymmetric about its own axis, the whole has no Euclidean symmetry.
   Needed: an axisymmetric equilibrium, not isodynamic, whose field vanishes flatly on a flux surface. The
   cutoff B → f(P)B of Gavrilov and Constantin–La–Vicol needs B·∇(p + B²/2) = 0, which on irrational surfaces
   means isodynamic, so another mechanism is required: Grad–Shafranov with profile functions that are not
   Lipschitz at the boundary value (dead cores, free boundaries), giving C^k for any k, or flat profiles
   giving C^∞. Decide what is achievable and build the cleanest explicit example.
2. **Connected support.** Is there a smooth non-analytic solution with B ≠ 0 throughout, symmetric about
   different axes in different regions, joined where the symmetric equations lose unique continuation (flat
   profile functions, surfaces where ∇ψ vanishes, pressure plateaus)? Or a solution that agrees with a
   symmetric one to infinite order on a surface and leaves it beyond?
3. **Weak solutions.** Tangential discontinuities (current sheets with p + B²/2 continuous), stepped pressure,
   sharp-boundary configurations. Which of the four conditions can they meet?

## Literature to check (web)

Gavrilov, "A steady Euler flow with compact support" (2019); Constantin, La and Vicol, "Remarks on a paper by
Gavrilov" (2019); Domínguez-Vázquez, Enciso and Peralta-Salas, "Piecewise smooth stationary Euler flows with
compact support via overdetermined boundary problems" (2021); Enciso, Fernández and Ruiz, "Smooth nonradial
stationary Euler flows on the plane with compact support"; Bruno and Laurence on stepped-pressure equilibria.

## Standards

For each construction state: the regularity of B and p; where B = 0 or ∇p = 0; which of conditions 1–4 of
`SEARCH_INSTRUCTIONS.md` hold literally and which only in a degenerate sense. A composite with a field-free
gap is a legitimate finding and must be labelled as such, not presented as the solution of the problem.
Verify numerically with `qsdiag` on surfaces in each region. Post early what hypotheses P1 and P2 must add
(analyticity, B ≠ 0, ∇p ≠ 0 on a dense set, ...).
