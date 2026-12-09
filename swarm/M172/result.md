# M172 result: the `pivot` gap in M152's and M155's Python checkers is closed

## Results

1. **The gap is real and the change is needed** (exact, internally checked: `pivot_control.txt`). X93's
   counterexample, written as a complete certificate (`pivot_unit_changes_pinned_hypothesis`, built from
   `swarm/M152/cert/dreg_a5f03b8f_first.json`), PASSes with both checkers of `b36e5c5`. It proves $y-1=0$ on
   $xy=1,\ x\ne0,\ y\ne0$, which is false at $(1/2,2)$. So the gap is reachable through the certificate format, not
   only through `run_steps` called by hand.
2. **The fix** (both `swarm/M152/check.py` and `swarm/M155/check.py`, the same four lines in `pivot`, after the unit
   checks): `need(m == 1 or all(h.degrees()[i] <= 0 for h, _ in nonzero.values()), ...)`. This is X93's proposed
   guard. I checked it before adopting it (argument below). It is stricter than necessary (a changed hypothesis whose
   inverse is not pinned would still be sound), but no certificate needs more: X93's scan found 6 pivots that change
   a hypothesis, all with unit 1.
3. **The control** is in `swarm/M152/controls.py` and in M155's copy `swarm/M155/controls_m152_copy.py` (that copy runs
   M152's exploits against M155's checker). It now FAILs with both checkers, at the guard:
   `[root/x!=0/ix - y=0] pivot def:x on x with unit y != 1 would change a hypothesis containing x`
   (`pivot_control.txt`). X93's own demo is rejected the same way (`pivot_demo_after.txt`).
4. **Reruns with the fixed checkers**: all transcripts were regenerated in place by `swarm/M172/run_all.sh`. Each was compared with
   its version at `b36e5c5`, ignoring timings.
   - **M152's 11 certificates** (`swarm/M152/check_all.txt`): 11 PASS. The output is identical to before up to
     timings.
   - **M155's 12 certificates** (`swarm/M155/work/check_all_m155.txt`): 12 PASS. Identical up to timings and memory.
     The largest run is `alt3_finite` (16 s, 0.89 GB).
   - **M152's controls** (`swarm/M152/controls.txt`, M152 checker): 84 of 84 ok, CONTROLS OK. These are the 83 from
     before plus the new exploit.
   - **The same controls against M155's checker** (`swarm/M155/work/controls_m152_final.txt`): 84 of 84 ok, CONTROLS OK.
     The new exploit is included here too.
   - **`controls_m155.py --certs`** (`swarm/M155/work/controls_m155_final.txt`): 67 of 67 ok, identical up to timings.

   The only other textual difference is cosmetic. The row-perturbation FAIL lines are cut at 110 characters before
   the path is shortened in the transcript, and the worktree's path is longer, so those lines end a few words earlier
   with the same error. No PASS turned into a FAIL, and no control changed its verdict.
5. **FORMAT lines**: M152 `FORMAT.md` (the `pivot` row of the step table, the control count and a bullet under
   "Negative controls"); M155 `FORMAT_M155.md` §4 (and the control count in its first paragraph).

## Why the guard is sound and enough

The invariant behind every step (FORMAT_M155 §3): at the actual point $P$ (with $i_h(P)=1/h(P)$ for every
hypothesis) every generator of the branch vanishes. The hypothesis generators are $h\,i_h-1$. A pivot uses
$f=c\,m\,x+r$, with $c\in\mathbb Q^\times$, $m$ a monomial in declared units, and $r$ free of $x$. Since $f(P)=0$ and
$m(P)\ne0$, we have $x(P)=-r(P)/(c\,m(P))$. A polynomial $h$ of degree $d$ in $x$ becomes $h'=m^dh(x=-r/(cm))$, so
$h'(P)=m(P)^d\,h(P)$.
- Equations: $h'(P)=0$ whenever $h(P)=0$, for any $m$.
- Hypotheses with $m=1$: $h'(P)=h(P)$, so $h'\,i_h-1$ still vanishes at $P$.
- Hypotheses with $m\ne1$: the guard admits the pivot only if no hypothesis contains $x$, so every hypothesis has
  $d=0$ and $h'=h$ (`transform` returns $h$ unchanged).

So the invariant holds after every admitted pivot. Without the guard, $h'(P)\,i_h(P)-1=m(P)^d-1$. Only re-choosing
$i_h$ could repair that, and an equation that contains $i_h$ forbids it (in the control, $i_x-y=0$ from a
`zero_nonzero` split).

I also checked the other steps that change a hypothesis polynomial but keep its inverse symbol:
- `normalize` and the dilation splits substitute $x=0$, which is the actual point on the branch $x=0$, or $x=1$, a
  rescaled point. For $x=1$ the rule on inverse weights already rescales $i_h$ as $1/h$.
- `nonzero_divisor` and `split` add hypotheses with fresh inverses.

So `pivot` was the only such gap.

## Structure (heuristic)

The Python checkers encode "$h\ne0$" by an inverse symbol that is a ring variable. That is sound only while every
operation keeps the point fixed or rescales $i_h$ with $h$. X93's Lean checker gives each changed hypothesis a fresh
inverse instead, which costs a name per pivot. The guard keeps the format unchanged and costs nothing on the existing
certificates.

## What failed / scope

Nothing failed. The guard rejects some sound certificates, namely those with a unit $m\ne1$ that changes a
hypothesis whose inverse is not pinned. If a future certificate needs one, give the changed hypothesis a fresh inverse
as the Lean checker does. That is a format change.

## Unfinished, pending

None.

## Files

- `swarm/M152/check.py`, `swarm/M155/check.py` (guard); `swarm/M152/controls.py`, `swarm/M155/controls_m152_copy.py`
  (control); `swarm/M152/FORMAT.md`, `swarm/M155/FORMAT_M155.md` (lines).
- Transcripts, regenerated in place: M152 `check_all.txt`, `controls.txt`; M155 `work/check_all_m155.txt`,
  `work/controls_m155_final.txt`, `work/controls_m152_final.txt`.
- `swarm/M172/run_all.sh` (the rerun commands), `pivot_control.py` -> `pivot_control.txt` (before/after),
  `pivot_demo_after.txt` (X93's demo with the fixed checkers).
