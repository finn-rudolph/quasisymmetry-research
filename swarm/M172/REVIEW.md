# M172 review: the `pivot` gap in M152's and M155's Python checkers

Referee: Claude Opus 5.5, 2026-12-09, 16:52-17:24 EST (`date`). Lane head reviewed: `7bc7a6c` (branch `M172`, worktree
clean), compared with `b36e5c5`. Read: `BRIEF.md`, `result.md`, `NOTES.md`, the diff of both `check.py`, both
controls scripts, both FORMAT files, `pivot_control.py`, `run_all.sh`, X93 `REVIEW.md` (For other lanes, item 1),
`pivot_demo.py`, `pivot_scan.py/.txt`, X93's Lean `applyStep` (`lean/QS/Defs/CertBranch.lean`) and the graph facts
`eb941ee0`, `dc6ef8d6`. My files: `swarm/M172/review/` (all commands below from the worktree root, cores 0-3).

**In one paragraph.** The lane did what the brief asked, correctly and minimally: X93's counterexample is a real
exploit through the certificate format (PASS with both checkers of `b36e5c5`), the guard closes it, and the 23
certificates and all controls are unchanged. The change was necessary. But the lane's claim that `pivot` was the
only such gap is wrong. Three more wrong certificates PASS **both fixed checkers** (and the old ones): `define`
re-chooses a variable that a target or the exponent ρ still uses; `divide` trusts a hypothesis *key* after a pivot
changed its polynomial; a dilation ignores the weight of an inverse symbol that occurs only in another hypothesis.
None of the 23 stored certificates uses any of them (a candidate checker with three more small guards passes all
23 and rejects all probes), so no certificate-backed fact changes. The graph's statement "A PASS proves the
certificate's conclusion" for both checkers (`eb941ee0`, `dc6ef8d6`) is false as a general statement and needs a note.

## Verdicts

| # | Result (lane's numbering) | Grade |
|---|---|---|
| 1 | The gap is real and reachable through the certificate format; the change is needed | **ACCEPTED** |
| 2 | The guard `need(m == 1 or all(h.degrees()[i] <= 0 ...))` in `pivot` closes X93's gap, in both checkers | **ACCEPTED** |
| 3 | The control `pivot_unit_changes_pinned_hypothesis` FAILs at the guard with both fixed checkers; X93's demo too | **ACCEPTED** |
| 4 | Reruns: 11 + 12 certificates PASS, identical up to timings; controls 84/84, 84/84, 67/67 | **ACCEPTED** |
| 5 | FORMAT lines (M152 `FORMAT.md` pivot row, count, control bullet; M155 `FORMAT_M155.md` §4, count) | **ACCEPTED** |
| 6a | "Why the guard is sound": the invariant argument for `pivot` | **ACCEPTED** |
| 6b | "So `pivot` was the only such gap" (normalize and dilation fine by the inverse-weight rule) | **rejected** |

**1. The gap is real** (`b36e5c5`). Rerun `SW_CORES=0-3 SW_MEM_GB=2 swarm/sw run M172 swarm/M172/pivot_control.py`
(1.6 s): output identical to `pivot_control.txt` up to timings. The certificate's claim is false by hand: on
$xy=1,\ x,y\ne0$ it derives $y-1=0$; at $(1/2,2)$, $y-1=1$. Read the control in `controls.py`: the zero child of
`ix - y` is X93's identity $(i_x-1)-(i_x-y)=y-1$ after the pivot maps $x\ne0$ to $1\ne0$ with $i_x$ kept; the nonzero
child is an honest unit (I expanded the cofactors: the sum is 1). So the gap is reachable by a JSON certificate, not
only by calling `run_steps` by hand, and the brief's "unnecessary" escape does not apply. Necessity is about the
checker as a tool; no stored certificate needed the fix (X93's scan, and verdict 4).

**2. The guard is sound** (my derivation, independent of the lane's text). At a point $P$ of the branch every
equation vanishes and $h(P)\,i_h(P)=1$ for every hypothesis. The pivot equation is $f=c\,m\,x+r$ with $r$ free of $x$
($f$ has degree 1 in $x$, `rest = f - slope*x`) and $m$ a monic monomial in units, i.e. in variables $u$ whose
hypothesis polynomial is $u$ itself (`units()` compares polynomials), so $m(P)\ne0$ and $x(P)=-r(P)/(c\,m(P))$.
`transform(g)` $=m^dg(x\mapsto -r/(cm))$ is a polynomial with value $m(P)^dg(P)$ at $P$. Equations stay zero;
`strip_units` divides by unit monomials, nonzero at $P$. A hypothesis of degree $d>0$ gets the generator value
$m(P)^d-1$, zero for every $P$ only if $m=1$. The guard admits $m\ne1$ only when every $d=0$, and then
`transform` returns $h$ itself. In python-flint `m == 1` is a polynomial comparison (checked: `const1 == 1` True,
`y == 1` False), and `degrees()` of the zero polynomial is $-1$, which `<= 0` covers. The guard is X93's proposal,
the smallest of the two X93 offered (fresh inverses would change the format); it rejects some sound certificates
(unit $\ne1$, inverse unpinned), none of the 23 (X93's scan: 6 hypothesis-changing pivots, all with unit 1; all 23
PASS). The guard is not vacuous on real data either. The six M148 Prop. 3 certificates pivot $\rho$ with unit
$t^2cdv^2$ (side 1) or $t^2cdu^2$ (side 2) while $a,v,t,c,d$ (or $a,u,t,c,d$) are hypotheses. They pass because no
hypothesis contains $\rho$.

**3. The control.** Rerun as in 1: both fixed checkers FAIL with
`[root/x!=0/ix - y=0] pivot def:x on x with unit y != 1 would change a hypothesis containing x`. X93's own demo:
`swarm/sw run M172 swarm/X93/review/pivot_demo.py` reproduces `pivot_demo_after.txt` exactly (the lane does not
name this command; it is the only script that prints those lines).

**4. Reruns.** `swarm/M172/review/rerun.sh` is `run_all.sh` with the outputs redirected to `review/rerun/` (the
commands match M152 `NOTES.md` l. 67 and M155 `work/run_final.sh`). Times: M152 certificates 133 s, M152 controls
330 s, the same under M155's checker 336 s, M155 certificates and `controls_m155.py` 228 s (largest: `alt3_finite`,
10.9 s, 0.89 GB). Results, compared after removing timings:
- `check_all.txt`: 11 PASS, identical to the lane's and to `b36e5c5`'s.
- `check_all_m155.txt`: 12 PASS, identical to the lane's and to `b36e5c5`'s.
- `controls.txt`, `controls_m152_final.txt`: 84 `[ok]`, CONTROLS OK, identical to the lane's. Against `b36e5c5`
  the only differences are the new exploit line and the row-perturbation FAIL lines, which end a few characters
  earlier (the 110-character cut before the path is shortened, as the lane says). 36 exploit lines = 35 wrong
  certificates + 1 rule probe.
- `controls_m155_final.txt`: 67 `[ok]`, byte-identical to the lane's, which is unchanged since `b36e5c5` (the file
  prints no timings).

**5. FORMAT lines.** Correct and in the right places. M152's pivot row says what the step checks; the control count
"35 wrong certificates and one rule probe" and M155's "36 exploits" match the transcript.

**6a.** The lane's invariant argument is the one in 2. ACCEPTED.

**6b. Rejected: `pivot` was not the only such gap.** The lane checked "the other steps that change a hypothesis
polynomial but keep its inverse symbol" (`result.md` l. 53-58). Three wrong certificates PASS with both checkers of
`7bc7a6c` (and of `b36e5c5`). Each is built from a stored certificate as the lane's controls are, and each claims
something false. The witness is in the probe's docstring.

| Probe (file, run time) | What it does | False claim |
|---|---|---|
| `divide_key_probe.py` (3 s) | `pivot` on $y$ (unit 1) turns the hypothesis keyed `y` into $x$; $y$ is then fresh, `define` sets $y:=0$, and `divide` by $y$ is allowed because it checks `v in nonzero` (the key), not `units()` | $y\ne0$ is contradictory; the second case (`divide_by_key_fresh_variable`) refutes the empty system |
| `define_target_probe.py` (25 s) | `keep []` drops every equation containing $a$ (or $\rho$); `define` sets $a:=0$ ($\rho:=0$); `identity` (`exponent_identity`) then proves its target at the new point | static: $a^3(2l_{FG}+\omega_F\omega_G)=0$ from no equation; M155: "no first non-integral exponent" from no equation |
| `dilation_probe.py` (<1 s; certificate in `dilation_probe.json`) | the inverse $i_x$ occurs only in the hypothesis $i_x-y$, with declared weight 1 while $x$ has weight 0; `inverse_weights` checks only inverse symbols in equations; at $z=1$ the true rescaled point has $i_x-y=0$ | $\{z=2,\ xy=z,\ x\ne0\}$ is empty; false at $x=1,y=2,z=2$ (the script checks the witness in exact arithmetic) |

The divide and define probes each carry a control without the decisive step (`same_without_pivot`,
`*_without_define`); it FAILs, as it must. The common cause is that a name keeps a meaning that a step has made false.
- `define` treats "absent from the current branch" as "fresh". That is enough for a refutation. It is not enough
  when the statement still uses the variable: a stored target, $\rho$, the amplitudes, or a hypothesis key.
- `divide` reads the hypothesis key; every other unit test reads the polynomial (`units()`).
- The dilation's weight rule covers inverse symbols in equations only. The case the lane cites ("For $x=1$ the rule
  on inverse weights already rescales $i_h$ as $1/h$") fails when $i_h$ sits in another hypothesis.

X93's Lean checker avoids all three by construction. `define` takes the fresh index `st.arity`; `divide` divides by a
`UnitProduct` of current hypothesis polynomials; `normalize` requires `hasWeight ws (-w inv) g` for every hypothesis;
pivot gives changed hypotheses fresh inverses and transforms the target.

**Does any stored certificate use them?** No.
- `review/define_scan.py` (175 s) ran all 23 certificates with their own checkers and recorded every define, pivot,
  divide and closing. No `define` touches a root variable, a hypothesis key or a target. No target contains a
  defined variable. Defines occur only in the two curve certificates, which have no target. The scan's only flags
  are the curve certificates' divisions by `W0`, which are legitimate: `W0` is a hypothesis with polynomial `W0`
  there.
- Decisive check: `review/candidate_fix.py` writes copies of both checkers with three guards (diff in
  `review/candidate_fix.diff`). (a) `divide` asks `v in self.units(nonzero)`. (b) `define` refuses a variable of the
  root equations, the root hypotheses or any `target` of the certificate. (c) `inverse_weights` applies to inverse
  symbols in equations or hypotheses. `review/run_candidate.py` (output `review/run_candidate.txt`) runs these copies
  on the probes and the certificates. All 11 probe runs FAIL, each at its intended guard or at M172's guard. All 34
  certificate runs PASS: 11 M152 certificates under each candidate, 12 M155 certificates under M155's. The run took
  5.5 min; CANDIDATE OK.
  So none of the 23 uses a pattern that the three guards forbid. This rests on one engine, python-flint, with the
  certificates' own data, which is the setting in which the graph accepted them.

## Errors and overstatements

- `swarm/M172/result.md` l. 53-58: "So `pivot` was the only such gap" is wrong. What holds: of the steps that
  transform a hypothesis, only `pivot` kept an inverse symbol that an equation pins. But `pivot` also keeps the
  hypothesis key, which `divide` reads. The dilation and `normalize` keep the inverse symbol of a hypothesis even
  when that inverse symbol occurs, with an unchecked weight, in another hypothesis. `define` may re-choose a
  variable of the statement. Three wrong certificates PASS the fixed checkers (6b).
- `swarm/M172/result.md` l. 1 and l. 69 ("Nothing failed"): "the gap is closed" is right for X93's gap only. The
  checkers are not sound after the fix.
- `swarm/M155/FORMAT_M155.md` l. 59-62 (pre-existing, not M172's): "each equation of a branch ... vanishes at the
  actual point (leading data, $\rho$, amplitudes $a\ne0$, inverses)" omits `define`, which can move $\rho$ or an
  amplitude (probe `exponent_redefined`).
- `swarm/M152/FORMAT.md` l. 64-65 (pre-existing): the dilation's weight rule ("an inverse symbol that occurs in an
  equation") must also cover inverse symbols in hypothesis polynomials. L. 133 (`define`, "a fresh variable") is
  implemented as fresh in the current branch only.
- Graph `eb941ee0` and `dc6ef8d6` (pre-existing): "A PASS proves the certificate's conclusion at every place whose
  chart has the given form" is false for arbitrary certificates (X93's probe before M172, the three probes after).
  It holds for the 23 stored certificates (verdict 6b).

## Relation to the graph

- **`eb941ee0` (M152's checker, proved) and `dc6ef8d6` (M155's checker at commit 4534478, proved): a note, and for
  `dc6ef8d6` a new commit.** M172 changes `swarm/M155/check.py`, so the commit pointer `4534478` must move to
  M172's merge commit (the M152/1 and M155/1 formats are unchanged). Proposed note for both facts:
  > Soundness gaps found after acceptance; none is used by the stored certificates.
  > (1) `pivot` with a unit $m\ne1$ kept the inverse symbol of a changed hypothesis (X93 `REVIEW.md`, For other
  > lanes 1). Closed by M172's guard (commit 7bc7a6c; control `pivot_unit_changes_pinned_hypothesis`).
  > [exact | ACCEPTED] M172 REVIEW verdicts 1-5.
  > (2) Open. Three wrong certificates PASS after M172. `define` re-chooses a variable that a target or $\rho$
  > still uses. `divide` by a monomial reads the hypothesis key, not its polynomial. The dilation weight rule
  > ignores inverse symbols that occur only in hypotheses.
  > [exact | referee's probes, internally checked; each reruns in under 30 s] `swarm/M172/review/define_target_probe.txt`,
  > `divide_key_probe.txt`, `dilation_probe.txt`; M172 REVIEW verdict 6b.
  > All 23 certificates PASS a checker with three more guards that rejects these probes
  > (`swarm/M172/review/run_candidate.txt`). So "a PASS proves the conclusion" holds for these 23 certificates.
  > It does not hold for a new certificate until the guards are in `check.py`.
- **`c398917b`, `a5f03b8f`, `5d4db2d5`** (facts backed by these certificates): unchanged. Their certificates PASS
  the candidate checker, so they use none of the four patterns (X93's and the three above).
- **`b3997828`** (the place lemma): untouched.
- New fact: none beyond the note. The pivot fix is a property of a checker, so it goes into the checker's entry.

## Open questions

1. With the three guards added, are the two Python checkers sound? The only route that ends this is a step-by-step
   comparison with X93's Lean `applyStep` (proved sound by X94), naming for each Python step the semantic invariant
   it keeps. The remaining differences I see: `factors` and `resultant`/`gcd` (no Lean analogue in kinds 5-6),
   `laurent_normalize` of static identities, `strip_units`, M155's `minors` with lincomb-named `[rho]` rows, and
   per-leaf targets.
2. Static charts: a chart inverse pair $(t,t_i)$ that is not also a hypothesis (`nonzero`) has no inverse-weight
   rule in a dilation. Static identities use $t\,t_i=1$ through Laurent normalization. Can a mis-weighted $t_i$ then
   pass? I did not check. The six M148 Prop. 3 certificates use `normalize` (on $a$), but there every pair is also a
   hypothesis (`t: ti`, ...) of weight 0 with its symbol at weight 0. M148 Prop. 2 and M146 6.4 have pairs outside
   `nonzero` but no dilation.

## What it answers

- The brief's question is fully answered: X93's gap is closed with the smallest change, there is a regression
  control, and the reruns are recorded. The lane also says outright that the change was needed, with the reason.
- The premise was narrower than what the project needs. The graph states, for two ACCEPTED checkers, that a PASS
  proves the conclusion, and that is what certificate-backed facts rely on. `eb941ee0` records that the M152 checker
  was accepted "by behaviour only", without reading its code line by line. X93's finding was the first code-level
  look, and it shows this class of bug. A brief asking "audit every step's invariant" would have found the three
  other gaps; the lane's own argument (6a) was the right tool but was applied to one attribute (the inverse symbol)
  of one step.
- For the equilibrium problem nothing changes: all certificate-backed facts stand (verdict 6b).

## Tools and techniques

- **A stricter candidate checker as a scanner.** If every stored certificate PASSes a checker that rejects a pattern,
  no stored certificate uses the pattern. This is cheaper and more reliable than instrumenting the checker
  (`review/run_candidate.py`, 5.5 min for 34 certificate runs).
- **"Statement variables"** (root equations, root hypotheses, targets) as the set a `define` may not touch is the
  Python analogue of Lean's fresh index `st.arity`, and costs 8 lines.

## Important

- The Python checkers of M152 and M155 still accept wrong certificates after M172. Three probes PASS. One proves "no
  first non-integral exponent" in a first-exponent chart from no equation at all. No stored certificate is affected
  (candidate run), so no fact changes. The graph entries `eb941ee0` and `dc6ef8d6` need the note above. The
  dc6ef8d6 commit pointer must move when M172 merges.
- M172 itself is correct and can be merged as is. The extra guards are a separate decision.

## Next steps

- **Either** a short lane M172-a (Opus, 1 h, no brief writer): add the three guards of `review/candidate_fix.diff` to
  both checkers (about 12 lines each), add the five probe certificates as controls (`divide_by_key_after_pivot_and_redefine`,
  `divide_by_key_fresh_variable`, `static_target_redefined`, `exponent_redefined` (M155 only),
  `dilation_inverse_in_hypothesis`; `run_candidate.py` builds them), one FORMAT line per guard, and rerun as M172 did.
- **Or** stop writing new certificates for the Python checkers. Send new certificates through the Lean branch
  checker (X93/X94, proved sound), keep the 23 under the graph note, and translate them to the Lean format when a
  lane does that anyway (X93 listed the translation costs). This is the smaller change if no new Python certificate
  is planned.
- Either way, open question 1 should not be attacked by more probing. The Lean checker answers it for any
  certificate that is translated.
