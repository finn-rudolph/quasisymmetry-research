STATUS 10:31 | now: writing proof.md (step list, parts 1-4 of the brief) | since last: inbox test done (inbox_test.md: neither idea is cheaper; the two-point elimination needs three points and the same Schwarzian bracket, the bad-arc idea has a gap Lambda^-2/3 << d << Lambda^-1/2); order-j layer checked exactly with noncommuting X,T (obs_order_j.py); audit of 34's files done | next: proof.md, result.md, final sync

# M287 · Proposition A at nonzero pairing as the four tests of 34

Files: [proof.md](proof.md) (step list), [inbox_test.md](inbox_test.md) (the referee's two ideas),
[obs_identify.py](obs_identify.py), [obs_order_j.py](obs_order_j.py) (exact checks),
[result.md](result.md).

## Done

1. **34's `obs` is the right coefficient at nonzero pairing** (exact, internally checked,
   obs_identify.py C1, C2, C5; obs_order_j.py). `obs = -J^2 I Delta det[q0..q3]` as a ring
   identity; at a join of order j, `X^i obs = 0` on the join for i < 2j and
   `X^{2j} obs = C(2j,j) I^7 J^6 Delta^7 (3 G'^2 - 2 G G'' - (2 pi' + pi^2) G^2)`, prime = T/I,
   G = F', F = (X^j H)/J, pi = pu/I. This is M181 (A1) with its pi_0 term. No change of
   `Rows.vanish` is needed.
2. **Order j in the jet domain**: Z_j = {a : p(X^i a) = 0 for i < j}, Y_j(a) = p(X^j a); three
   lemmas (L1-L3) by induction with `Point.comm`. The order-j layer differs from 34's
   `Row.advance` only by the pi terms (obs_identify.py C3).
3. **The bracket is a Schwarzian** in tau = int b^-2 dI (C4, C8); the Lean argument of
   `Ratio.wronskian` + `Ratio.no_one` carries over with one generalized lemma (`no_pos`).
4. **Audit**: 33 of the 63 `ZeroJoinHigh*` files (4,148 lines) do not import `ZeroJoinHighJoin`
   and read neither zero pairing nor strength variation; the readers are listed in proof.md part 3.
5. **Inbox test**: see inbox_test.md.

## Dead ends and limits

- No Lean toolchain is reachable in this sandbox (`lake` not found; the toolchain directory under
  the home directory is hidden). `swarm/sw lean-pressure M287 lake lean scratch/M287.lean` exits
  127. So nothing here is build-checked. The scratch file (statement prints of the reused lemmas
  and drafts of the new ring lemmas) is `lean-pressure/scratch/M287.lean`, copy in
  [scratch_M287.lean.txt](scratch_M287.lean.txt). A lane with Lean should run it first.
- My `rm` of that scratch file was denied; it stays in `lean-pressure/scratch/` (untracked).
- `_timing_probe.py` is a throwaway timer for obs_order_j.py.
