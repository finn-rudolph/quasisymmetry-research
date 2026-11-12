# C8 NOTES (non-analytic, glued and weak solutions)

Status (round 0, 11-12): plan fixed, first analysis done by hand, nothing verified by script yet.

## Plan

1. Junction lemma (hypotheses for P1/P2): a smooth equilibrium that is symmetric about axis A1 in one region and
   about A2 in another cannot have B != 0 in between; a field-free gap of positive width is forced. (sketch below)
2. Field-free-gap composite. Needs an axisymmetric, NON-isodynamic equilibrium whose field vanishes on a flux
   torus. Grad-Shafranov (GS): Delta* psi = -R^2 P(psi) - G(psi), P = p', G = F F'; need psi = |grad psi| = 0 and
   F = 0 on the boundary curve (free boundary / overdetermined problem).
   - 2a. search closed forms psi = w^n, w polynomial in (R^2, Z)  (script polysearch.py)
   - 2b. if none: large-aspect-ratio perturbation + numerics (dead-core profiles), regularity ladder
         L^inf (current sheet, Dominguez-Vazquez--Enciso--Peralta-Salas), C^{0,1}, C^k, C^inf.
3. Weak solutions (current sheets, stepped pressure): which of conditions 1-4 can hold.
4. Literature: Gavrilov; Constantin-La-Vicol; DEP 2021; Enciso-Fernandez-Ruiz; Bruno-Laurence; Palumbo.

## Results so far (hand derivations, to be written up / checked)

- R0.1 (heuristic, by hand) Reparametrisation freedom. If w(R,Z) satisfies BOTH Delta* w = alpha(w)+R^2 beta(w)
  and |grad w|^2 = gamma(w)+R^2 delta(w) (Palumbo geometry; then gamma' = 2 alpha in all examples), then for every
  h and constant kappa: B = h'(w) grad w x grad phi + sqrt(kappa - h'^2 gamma) grad phi is an equilibrium with
  |B|^2 = h'^2 delta(w) + kappa/R^2. kappa = 0 is the Gavrilov/CLV cutoff (isodynamic). kappa != 0 is NOT
  isodynamic but then B -> sqrt(kappa) grad phi (vacuum toroidal field) where h' -> 0, never 0.
  So in Palumbo geometry: B = 0 on the boundary  =>  isodynamic. Any other flux-surface geometry has exactly one
  relation on each leaf and h is fixed up to 2 constants: no cutoff freedom; the boundary must be found by
  solving the free-boundary problem.
- R0.2 (heuristic) Flat vanishing needs non-Lipschitz profiles: psi ~ d^k needs RHS ~ psi^{1-2/k};
  psi ~ exp(-1/d) needs RHS ~ psi log^4(1/psi) (Osgood integral converges). Exact in 1D (cylinder).
- R0.3 (sketch of junction lemma)
  (a) tangential junction: if B is xi_1-symmetric inside a flux torus S and xi_2-symmetric outside, and flux
      surfaces are determined by B (grad p != 0 or irrational surfaces), S is a limit of xi_1-invariant and of
      xi_2-invariant tori, hence invariant under two different rotation groups: impossible for a torus.
  (b) transversal junction Sigma with B != 0: jets on Sigma invariant under Lie(xi_1, xi_2) (orbits of dim >= 2);
      p and lambda = J.B/B^2 are then locally constant on the flux tube through Sigma, B is Beltrami with constant
      lambda there, hence analytic, hence invariant under both fields on the whole tube: monopole or uniform
      field, whose lines leave any bounded domain. Contradiction.
  Consequence: piecewise-symmetric smooth solutions need a gap with B = 0 on an open set.

## Dead ends

(none yet)

## Next steps

polysearch.py (2a); literature fetch; write lemma proof in LEMMA_junction.md; then numerics for 2b.
