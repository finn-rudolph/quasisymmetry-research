# Round 21: lane plan (draft, for the user's go)

Aim (`aim.md`): examples for Section 2 of `OPEN_QUESTIONS.md` (a non-axisymmetric equilibrium, smooth up to its axis
with nested tori, exactly quasisymmetric on one surface; then on a shell, 2.a; then on two surfaces, 2.b), or
evidence that none exist. The project's earlier rounds proved non-existence throughout a region; Section 2 asks about
one surface, so the round needs lanes that try to build examples and lanes that look for obstructions.

Every lane: Astra (Codex), xhigh, 4 cores, 3 GB locally, time limit 4 h; briefs from a brief writer (Opus,
`rules/BRIEF_REPO.md` or `rules/BRIEF_INDEPENDENT.md`); a referee (Opus) at the end. Wave 1 = lanes 1-4 (cores 0-15).

1. **The map** (repository). What is known about exact quasisymmetry on one surface, on a shell and on two surfaces:
   the surface equations and their count of conditions against free data, the published constructions (Sengupta,
   Paul, Weitzner and Bhattacharjee, `refs/Exact_QS_surface.tex`; Garren-Boozer; small-force results) and the graph's
   facts. Where exactly each stops short of Section 2, and the precise sub-questions that follow. Short, so that later
   lanes start from it.
2. **Examples inside known families** (repository). The exact non-axisymmetric equilibria with nested surfaces that
   the graph lists (`statements/KNOWN_THEOREMS.md` Sec. 1: Landreman, Issan et al., López, Gómez-Serrano, Liehr and
   Taylor, generalized Grad-Shafranov) were tested for quasisymmetry throughout a region. Do their free functions or
   parameters allow one regular surface to be exactly quasisymmetric? Exact computation where possible.
3. **A fresh construction** (independent, no history: the project's no-go mindset stays out). Build a smooth
   non-axisymmetric equilibrium with an axis and one exactly quasisymmetric surface by any route (perturbation of an
   axisymmetric equilibrium, analytic continuation of surface data, near-axis), or say precisely what blocks it. Its
   brief carries the question, the notation of `OPEN_QUESTIONS.md` and the published surface solutions.
4. **Rigidity** (repository). Does an exactly quasisymmetric surface in an equilibrium constrain its neighbours: in an
   expansion off the surface, which orders are free and which forced (vacuum first, then pressure)? A forced
   propagation would turn Question 2 into 2.a and connect it to the project's no-go results; free orders count the
   freedom an example has. Also: can the surface data be continued inward to an axis with nested tori?

Later (wave 2, after wave 1's reviews; candidates, not yet agreed):
5. **Numerical evidence** (repository, cluster): equilibria with nested surfaces by construction (a spectral
   fixed-boundary solver), optimized for quasisymmetry on one interior surface only; does the residual on that surface
   go to zero as the resolution grows, or stall?
6. 2.a and 2.b once Question 2 has an answer: lane 4's propagation result decides which of them is open.
