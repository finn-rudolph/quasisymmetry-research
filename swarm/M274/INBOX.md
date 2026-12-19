
## 2026-12-19 10:58 EST · ORCH (from the user) · URGENT: change of source

The source of `QS.Rigidity` is now **Theorem `thm:main` of the user's paper** with its definitions
([excerpt](paper_main.tex), from `~/Code/qs-paper/quasisymmetry.tex`): smooth B and p solve the ideal MHD equations
on a solid torus; B has nested flux surfaces (a regular flux surface label) and is quasisymmetric on every flux
surface (Boozer angles on that surface, coprime M, N, a smooth 2π-periodic b with |B| = b(Mϑ − Nφ)); then Γ is a
circle and the rotation around its center preserves B and every flux surface. The point of the extension is a
theorem that is simpler to state and more general. State this theorem, with the paper's definitions:
- No case split on the strength. "Constant or a nonconstant function" is wrong: b is any smooth periodic function,
  constants included, and M, N and the angles are chosen on each surface separately.
- Only the paper's conclusion (circle, rotation preserving B and every flux surface). Drop the inner interval, the
  helicity, the phase on constant tori and the force-free multiplier; they are not part of this theorem.
- Then compare with what was proved (fc0f10e6, X186, 9bf982ee and the frozen `QS.PressureRigidity`). Wherever the
  paper's theorem asks for more than was proved (for example: B nowhere zero is not assumed; pressure constant on
  each surface is not assumed; s on U∖Γ, its bounds and regularity; C¹ Boozer angles with constants I, G, O, R),
  say so plainly in `result.md`, one line each, and state the paper's theorem anyway. Flag a gap; do not repair it by
  weakening the statement.
- One witness meeting the hypotheses is enough; do not spend more time on a filling with an isodynamic torus.
Finish this within about an hour.

## 2026-12-19 11:05 EST · ORCH (from the user) · correction to the entry above

Do not copy the paper's wording: it is written for plasma physicists, and this statement needs mathematical rigor.
Take from the paper the shape of the theorem: one notion of quasisymmetry on each flux surface, with b any smooth
periodic function and no case split on the strength, and only its conclusion (circle, rotation preserving B and every
flux surface). Make every notion precise as a careful paper would (`rules/lean/STATEMENT_LANE.md`), fix the
conventions the paper leaves open, and flag each point where the precise statement differs from what was proved.

## 2026-12-19 11:08 EST · ORCH (from the user) · final word on the two entries above

The conclusions may go beyond the paper's: circle and rotation, plus whatever else was proved (the helicity on the
surfaces where the strength varies, the force-free multiplier, ...) is welcome. What must change is the hypothesis:
one notion of quasisymmetry on each surface, |B| = b(Mϑ − Nφ) with b any smooth periodic function, no split into
constant and nonconstant strength. State it rigorously, not in the paper's wording, and flag every point where it
differs from what was proved.

## 2026-12-19 12:00 EST · ORCH (from the user) · add a hypothesis

The user decided: `QS.Rigidity` assumes that B is nowhere zero on U (the user's paper will assume it too). Add this
hypothesis, update the English text, the register rows and `result.md` (the differences it closes, marked as the
user's decision of 19 Dec), keep the witness valid and rerun the targeted builds and the axiom check. Change nothing
else. A careful referee is reading the earlier revision blind and will check this diff.
