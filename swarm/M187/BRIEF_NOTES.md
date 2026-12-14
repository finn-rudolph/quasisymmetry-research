# M187 brief notes

## Closest earlier work

- **X144** (`swarm/X144/`) and **X148** (`swarm/X148/`) built the four transverse single-surface examples
  [a808ac75], [987793c5], [d4dd018b].
  - **Method.** A Nash–Moser scheme on the disk × circle, then a radial Cauchy–Kovalevskaya collar.
  - **What is proved.** C^∞ in Cartesian disk labels through the core, and analytic in the angles on a strip.
  - **No analytic control in the disk.** The constants C_{j,ν} are uncontrolled in j (`X144/spin-iteration.md`
    49–53), and the solves smooth in the disk variables. X148 states "Cartesian smoothness on the closed disk"
    (`pressure.md` 13).
- **X141** gives the only analytic single-leaf example, resonant QA in vacuum with ι=0 [99f4cd15], where analyticity
  is automatic.
- **R22 strategy, "Interior analyticity in magnetic time"** [6102a54e] is the repository's one analytic-regularity
  estimate: div-curl with a 1/δ radius loss and a majorant. It is the nearest template.
- **M180** ([da88e81d], [90812a34]) gives the analytic rigidity results that make an analytic one-torus example
  worth having.

## What is new

No earlier lane asked whether a constructed field with nonconstant force-free current or with pressure is analytic in
space.

The brief adds two observations. The first is that the existing proofs already give analyticity near the QS leaf. The
second is the exact characteristic structure of the bulk equations.

Together they turn the task into interior regularity of the bulk equations in an analytic gauge. That question
involves neither the QS trace nor the helicity. One theorem could therefore cover all four constructions.

## First test

**Reading.** `X144/collar.md` §2 and `X148/pressure-collar.md` §3 build X as a convergent series in r−1 with
coefficients holomorphic on angular strips, and identify it with the disk solution on an inner collar. So B is analytic
on a two-sided physical neighbourhood of the selected torus. This is my reading only; the lane is asked to confirm it.

**Computation.** `swarm/M187/brief/symbol_check.py` uses sympy in exact arithmetic, with a generic symbolic first jet.

- **Command and run.** `SW_MEM_GB=1 swarm/sw run M187 swarm/M187/brief/symbol_check.py` took 18 s with 84 MB peak.
  The output is `brief/symbol_check.txt`, sha256 `d1adb8ff…1689`. Every check printed PASS.
- **Principal symbol.** The map X ↦ (μ,b) has principal symbol determinant exactly
  −(det(V,X₁,X₂)/h²)·n·|K|². So the only characteristic covectors are those annihilating the field direction, with
  multiplicity one. The kernel at n=0 is a tangential relabeling.
- **X144's own variables.** In the variables of `X144/transverse.md` (7) the determinant is
  −n det g(ζᵀg⁻¹ζ+κn²). With v=Tw the reduced symbol is that of −D·g⁻¹D−κT², elliptic in (y,t).
- **Gauge.** The seed mean block of the gauge (4) is algebraic, with determinant 1.

**What this shows.** A non-analytic B can only hide in non-analytic dependence on the orbit labels, the n=0 sector.
There the equations are empty and an analytic gauge fixes everything algebraically.

**What it does not show.** The test is necessary, not sufficient. It would have killed the a-posteriori route if extra
real characteristics with n≠0 had appeared.

## Likely failure point

The nonlinear interior estimate.

- **Nonlocal terms that are not lower order.** The bulk system is elliptic only after v=Tw, and it contains operators
  that are nonlocal in t (Π, Q, T⁻¹). With variable coefficients, eliminating η produces terms like
  ∂_y·T⁻¹Q[(Tg)·∂_y w]. These are second order in y and not of lower order when |ξ|≫|n|. They are small only through
  closeness to the seed (O(ν)), so they must be absorbed, not treated as lower order.
- **Estimates must be rebuilt.** X144's estimates cannot be reused for factorial bounds, because their constants have
  no control in j. A fresh estimate at one fixed order, with an explicit radius loss, is needed. The cutoffs live in y
  only; this works because Π, Q and T⁻¹ commute with them.
- **Pressure case.** For X148 the extra nonlocal coupling through ∂_yΠδF, with coefficient P=O(u), is a further
  place to check. I took it from the audit and did not re-derive it.
- **Gauge.** X144's own gauge contains a smooth cutoff, so the lane must relabel or argue intrinsically.

I see no sign that B is actually non-analytic. The risk lies in the length and rigour of the estimate within 4 h, not in
the truth of the statement.

## Recommendation

**Launch.** R24's analytic questions currently have no analytic transverse example. Without one, single-torus
statements about shear or isolation in the analytic category could be vacuous for transverse QH. The first test leaves
the plausible route open.

**Changes against the problem as given.**

1. **Scope narrowed.** Analyticity near the leaf already follows from the accepted collar arguments, by reading. So the
   problem is interior regularity, independent of QS, and plausibly one argument for all four constructions.
2. **Priority fixed.** X144 (1,2m) comes first, because its bulk equations have no pressure nonlocality. X148 QH comes
   second.
3. **"Analytic" pinned down.** The brief separates the physical field from labels, angles, ψ and parameters. Shear is
   left to X170.

**Outside this task.** If item 2 of the brief is confirmed, the existing examples are analytic on a neighbourhood of
their QS leaf. That may already be enough for X169 and X170 arguments that are local to the leaf. The graph entries
currently say only "smooth".
