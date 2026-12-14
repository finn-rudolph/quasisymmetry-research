# X169 brief notes

**Closest earlier work.**
* **M183** (R23). Selection criterion for force-free one-turn products. Two-torus exclusions in the harmonic-morphism
  vacuum class (B–R ACCEPTED). The referee's infinite-spectrum extension (CLAIM). First-order rapid-spin restrictions.
  Files: `swarm/M183/result.md` §§1–5, `review/fibres.md`, `review/circles.md`.
* **X142** (R21). Analytic branches from $\nabla\phi$ with two QS tori. Simultaneous linear kernels exist for special
  curve pairs. The doubled frequency blocks one subfamily. Circles are rigid. General pairs at second order are open.
  Files: `swarm/X142/result.md`, `second.md`, `blocked.md`.
* **Single-torus examples.** X141 (analytic vacuum, resonant QA), X144 (force-free QH), X148 (pressure QA/QH). All
  isolated; all with closed lines and zero shear.
* **Context.** X167's smooth QA interval answers 2.b only when an interval counts. M180's analytic finiteness and
  shell theorems.

**What is new.** Nothing in the graph settles the pair problem for analytic fields, outside M183's class and X142's
perturbative regime. The analytic hypothesis makes isolation automatic, apart from closed-line constant-pressure
accumulation cases (90812a34, d26e56f8). So the question is simply whether two QS tori exist. The brief adds two
things: a counting heuristic, and the observation that every known mechanism gives closed lines and zero shear.

**First tests.**
1. *M183's referee extension* ([brief/fibres_check.md](brief/fibres_check.md)). I checked each step, including the
   referee's three flagged points (common period, quantifier over regular crossings, limiting vertical derivative).
   I found no gap. This is internal, so the extension stays CLAIM. Its scope is a special vacuum class.
2. *Rapid-spin two-circle disk problem* ([brief/first_test.md](brief/first_test.md),
   [script](brief/disk_two_circles.py), [transcript](brief/disk_two_circles.txt); 8 runs, under 15 min, under
   200 MB). I rewrote constant modulus on the inner circle as a well-conditioned system $E_l=0$.
   * Positive control: with fewer equations than unknowns, every start reaches a nonmonomial zero (residual
     $10^{-12}$–$10^{-15}$).
   * With twice as many equations, none of 55 starts does, over $r\in\{0.3,0.5,0.8\}$ and $w\in\{1,-1,2\}$; the
     nonmonomial residual floors are at least $4.8\cdot10^{-3}$.
   * The near-zeros at the balanced truncation have $P'(0)\approx0$ and a nonconstant inner modulus.

   This is float64 exploration, heuristic only. It supports the picture that this regime, the only one with pressure
   examples, forces the symmetric first-order field for a pair.

**Likely failure point.** The pair problem is overdetermined by about one function of two variables in every regime
examined (X142 per frequency, rapid spin beyond first order). No known mechanism supplies that function, so a
construction needs an idea that does not exist yet. A general rigidity proof needs a structural handle like M183's
straight fibres, and none is known outside special classes. The likely outcome is a class or regime theorem, or a
located obstruction. The main risk is another perturbative exclusion near one base that leaves the same exceptional
set. The brief asks for classes that contain every known mechanism instead.

**Where a counterexample could still live after success.**
* Rigidity for fields with closed lines near both tori: a counterexample would need nonclosed lines, possibly with
  shear, at one torus. No analytic single-torus example is known there either (X170's and M188's territory). That
  would still be real progress.
* A perturbative result: a counterexample can still live anywhere away from the base. That is little progress unless
  the result is complete for the base.
* A construction answers the question.

**Recommendation: launch.** Pairs are the next step between the single-torus existence results and the shell and
finiteness theorems, which is exactly the round's aim. Changes against the problem as given:
* (i) isolation is stated as automatic in the analytic class, with its exceptions, so the lane need not prove it;
* (ii) class theorems that cover the known mechanisms are preferred to further perturbative exclusions;
* (iii) the fibres extension is recorded as internally checked, still CLAIM, and is not to become the lane's main
  result;
* (iv) the rapid-spin first-order result is recorded, to steer construction attempts away from nonmonomial disk data
  unless d63ddb2c is settled first;
* (v) no route is fixed.

The overlap with M188 (single transverse vacuum torus) and X170 (shear) is excluded explicitly.

**Process notes.**
* An exploratory sweep that I ran in the background was stopped at its time limit. The saved transcript reran the
  needed cases and finished (all exit 0). The $w=0$ winding appears only in that stopped sweep, not in the evidence.
* Workstation memory was tight (about 3 GB available), so all runs used `SW_MEM_GB=1`.
* I made no commits.
