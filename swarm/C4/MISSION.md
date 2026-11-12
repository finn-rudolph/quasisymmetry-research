# C4: symmetry field first

## Why this lane

A quasisymmetric equilibrium comes with a divergence-free vector field u that commutes with B and preserves
|B| and p. All known solutions have u = k(p) ξ with ξ a Euclidean Killing field. A non-symmetric solution
needs a different u, and u obeys conditions that do not involve B. So: build u first, B second.
Burby, Kallinikos and MacKay ask exactly this ("Is every quasi-symmetry a Killing field? ... might there be
some Kovalevskaya examples?", `refs/quasisymmetry_mathematics.tex`, Perspectives, about l. 1180–1190).

## What u must satisfy

Read `refs/admissible_quasisymmetries.tex` (l. 79–200, l. 441; it uses the slightly stronger definition),
`refs/quasisymmetry_mathematics.tex` (l. 197, l. 891, l. 1180: the quasisymmetric Grad–Shafranov equation and
its extra conditions) and `refs/quasisymmetry_conditions.tex` (l. 112, l. 218).

From `swarm/README.md`, Shared facts (the starred items are unverified; check them first, they are your
foundation): with S the symmetric part of ∇u,

    ∇·u = 0,   [u, B] = 0,   B·S·B = 0,   S B = ½ (C' − D) ∇p,   u = −(J + D B).

If the u-orbits are closed and the flux label is chosen so that their period is constant, S B = 0. Then S has
eigenvalues (σ, −σ, 0) with B along the kernel, so det S = 0 = tr S, and u is Killing iff σ ≡ 0. The flow of
u is a family of volume-preserving maps Φ_s with (DΦ_sᵀ DΦ_s − 1) B = 0: a pure shear in the plane
perpendicular to B, with B carried along rigidly.

## Plan

1. Verify the starred facts on the helical solution (`src/helical.py`) and on an axisymmetric one, and settle
   the role of the factor k(p).
2. Find any non-Killing u on a toroidal shell with closed orbits, tr S = 0 and det S = 0, whose kernel
   direction field b̂ can carry a field B = λ b̂ with ∇·B = 0 and [u, B] = 0. Ideas:
   - the flow acts on each invariant torus as an intrinsic isometry of the induced metric but not as a rigid
     motion (surfaces with an intrinsic Killing field that are not surfaces of revolution: Bour's theorem,
     isometric bendings; can such tori be stacked into a volume-preserving flow?);
   - the flow is not even an intrinsic isometry of the tori (|∇ψ| varies along u);
   - a numerical search: Fourier-parametrise u on a shell and minimise tr S, det S and the Killing part.
3. For each admissible u, impose force balance through the quasisymmetric Grad–Shafranov equation and its
   extra conditions. Record which condition kills each candidate.
4. Keep a table in `NOTES.md`: candidate u, which conditions hold, where it fails.

## Related lanes

C6 works on the same structure as an abstract flat-metric problem; P1 tries to prove that σ ≡ 0. Read their
bulletin lines and post yours early: a single non-Killing u that survives step 2 is news for both.
