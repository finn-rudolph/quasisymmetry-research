# X8: vacuum near-axis expansion about a genuinely 3D closed axis: the fourth-order floor

Codex lane (round 3, continued; continues M10 Section 5 and M16's second aim, which nobody ran). Protocol:
`swarm/README.md`, all sections, with your ID X8. Your cores are 16-19 (`swarm/sw run X8 ...` pins them; the
orchestrator occasionally runs short jobs on 16-17). Little free RAM: prefer jobs under 3 GB; single runs at most 3 h
(P2's tower costs about an hour per resolution step, so plan runs and checkpoints).

## Why

A vacuum field (B = grad chi, chi harmonic, constant pressure) that is quasisymmetric on nested tori without Euclidean
symmetry would solve the problem. Near a closed magnetic axis, the near-axis expansion builds in the toroidal
topology (closed axis, nested surfaces around it), which local jets at a point (M16, X3) and the chart (M15, X5) do
not see; this matters because the local counts have loopholes such as X4/X5's magnetically symmetric class-(b) germ
(see `swarm/ORCH/referee_round3.md` section X5), which cannot close up around an axis.

## What is known (read `swarm/M10/result.md` Sections 2-5, `swarm/M1/` results, `swarm/P2/` NOTES and `obs7.py`,
## `swarm/M3/`, `swarm/M13/NOTES.md`, and `swarm/ORCH/referee_round3.md` sections M1, M3, M10, M13 if present)

- MHS, nearly circular axis (M3, M10): the fourth-order obstruction factors through three first-order numbers
  (etabar, iota0, p'(0)) with four components: generically obstructed; fifth order obstructed by the corrected count.
- Vacuum: no regular axisymmetric base (iota0 = 0 is forced); the nearly circular vacuum problem is a singular corner.
  What remains is the tower about a genuinely 3D (non-planar) axis. M10's count: second order needs B20 = const,
  third order one more function (balanced: isolated solutions possible), fourth order 3 more functions
  (overdetermined by 3 functions of phi). Weak QS equals Boozer QS here (M1, Lemma A.0).
- M10 Section 5 gives the setup: P2's tower with I = 0, p' = 0, G = G0 (G_k = 0 for k >= 1), beta = 0
  (`vacaxi.py` constraints as a `fix` dict). M13 (Claude lane, still running) sees numerically that exact vacuum
  fields near precise QA have a Boozer-breaking floor ~ rho_max^4 (third order met, fourth obstructed).

## Tasks

1. Set up the vacuum tower with a free non-planar axis (P_3^vac, then P_4^vac) at nf = 5..9 Fourier harmonics per
   function, starting from a second-order vacuum QS configuration with a non-planar axis (literature-style QA or QH
   axis shapes; any you construct). Validate on known cases first (an axisymmetric control where iota0 = 0 must come
   out; a second-order construction reproduced to high accuracy).
2. Third order: are there solutions (isolated, as the balanced count suggests)? Resolve them in nf and report.
3. Fourth order: the floor of the P_5^vac residual in resolved harmonics versus nf and versus axis amplitude, as P2
   did for MHS (`swarm/P2/obs7.py`). A floor that is stable in nf and does not tend to zero = a resolved fourth-order
   obstruction (CLAIM with numbers); compare with M13's rho^4 floor near precise QA. If the floor falls with nf or
   along a family, follow it: that would be important.
4. If time remains: exact or symbolic structure of the fourth-order conditions (which combinations of the axis
   functions the 3 extra conditions involve), in the spirit of M10's factorisation.

## Output

`swarm/X8/NOTES.md` (status line at the top), scripts and logs in `swarm/X8/`, and at the end `swarm/X8/result.md`
with each claim's evidence level and what remains open. Import other lanes' code by path; do not edit their
directories.
