# X16 working memory

Status: active, first round. No candidate and no claimed obstruction yet.

## Scope and protocol

Read in order README, SEARCH_INSTRUCTIONS, MISSION, shared vacuum_U_background;
then X4/X7 results and relevant round-3 referee/report sections. The lane is the
local real analytic vacuum system E: Lap chi=0, div u=0, [u,grad chi]=0,
u.grad chi=1, on U={G!=0, dF wedge dG!=0}. F=|grad chi|^2, G=grad chi.grad F.
The accepted rank-two symmetry diagnostic distinguishes non-Killing u from
magnetic non-symmetry. Local success is not a toroidal equilibrium.

Only X16 files may be written directly. All git/bulletin operations use sw;
Python only via sw run X16; no network or installs. Parent alone syncs.
One heavy run at a time, <=4 GB; no heavy run started.

## Parallel work

- Subagent translation: chi=exp(a z)f(x,y); files translation*.
- Subagent rotation: rotation/screw plus chi scaling; files rotation*.
- Subagent homogeneous: homogeneous and rotation+homothety ODE; files homogeneous*.
- Parent: symmetry algebra, general reduction, proof checking and consolidation.

## Decisions and open work

Use exact reductions first, not another large generic 3D elimination. The
stage-10 count is not an obstruction. Read background claims against referee;
the chi-only equivalence still needs a self-contained verification before use.
Next: derive universal relative-similarity reduction, verify Lie actions and
look for obstructions that apply to several proposed ansatz families.

Evidence so far: source review only. No runs pending.
