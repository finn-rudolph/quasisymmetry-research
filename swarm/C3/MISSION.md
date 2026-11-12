# C3: |B| constant along closed field lines (Schief / Gavrilov class)

## Why this lane

If every field line closes and B is constant along each line, then B = B(ψ, Mϑ_B − Nφ_B) with ι = N/M: the
Boozer definition of quasisymmetry holds, in its resonant form, where the symmetry direction is along B. The
field can still vary from line to line on a surface, so it is not isodynamic. Schief (J. Plasma Phys. 69,
465 (2003); not in `refs/`) reduced equilibria with B·∇B = 0 to an integrable system (a constrained potential
Heisenberg spin equation, related to the Da Rios / vortex-filament equations) and recovered Palumbo's
isodynamic torus; non-symmetric toroidal members were not exhibited. `SEARCH_INSTRUCTIONS.md` lists this as
direction 5, not pursued. The earlier report notes that this class "confines nothing"; say so in any claim,
but it does meet the stated definition.

## Equations (re-derive before use)

Write B = b t with t the unit tangent. Then

    t·∇b = 0,   ∇·t = 0,   b² κ n = ∇P,   P = p + b²/2,

where κ, n are the curvature and principal normal of the field lines. So field lines are geodesics of the
surfaces P = const, and b, P, p are all constant along lines. Where p and P are independent the lines are the
intersections of p-surfaces and P-surfaces (hence closed if these are tori and ribbons); where b = b(P) the
field is isodynamic (excluded on a torus with a regular axis; Palumbo and Bernardin et al. say isodynamic
tori are axisymmetric). In steady-Euler language (velocity B, Euler pressure −P) this is the class
u·∇p_Euler = 0 of Gavrilov and of Constantin–La–Vicol, which has a large freedom: B → f(P) B is again a
solution, with the new pressure p̃ = ∫f² dP − f² b²/2. The line geometry (t, P, b) is kept and the pressure
surfaces change, so f can be used to shape them into nested tori.

Near a regular axis nothing obvious fails: ∇P = b²κn ≠ 0 on the axis, so the P-surfaces are ribbons through
the axis and the lines on a small torus are closed with ι equal to an integer (the self-linking of the
axis). Check this.

## Plan

1. Find and reconstruct Schief's reduction (web search; also Schief, Phys. Plasmas 10, 2677 (2003), on the
   Pohlmeyer–Lund–Regge model, and the Gavrilov and Constantin–La–Vicol papers of 2019). Put the reduced
   system and the Jacobian constraint in `NOTES.md`.
2. Recover the known symmetric members (Palumbo; helical) as checks.
3. Look for non-symmetric toroidal members: soliton and breather solutions of the spin / NLS system, Hasimoto
   surfaces, Bäcklund transforms of the symmetric members, closed geodesic congruences with ∇·t = 0. The
   target is a divergence-free unit field t whose lines are closed geodesics of a foliation, with a second
   invariant b, on a solid torus or shell, without Euclidean symmetry.
4. Use the freedom f(P) to make the pressure surfaces nested tori. Verify: force balance, ∇·B = 0, B·∇|B| = 0,
   closed lines of one helicity, |B| varying on a pressure surface, Killing defect.

## If it dies

Post the precise statement (for example "B·∇B = 0 on a torus with nested pressure surfaces implies isodynamic
or symmetric"). Pivot: B constant along lines on a shell; closed lines with B·∇B ≠ 0 and rational ι
everywhere (the non-resonant closed-line case), where the test is that all lines on a surface carry the
same profile of B.
