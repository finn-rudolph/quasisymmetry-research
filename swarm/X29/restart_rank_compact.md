# Removing the redundant rank coordinate on the a=0 parameter plane

This is a representation lemma, not a nonexistence theorem. Let K be
the exact coefficient field, and let c be nonzero in K. Suppose an
exported ideal contains

    R = W-cw,       A = W iW-1,       B = w iw-1.

The variables w,iw may occur in arbitrary other equations. Direct
polynomial expansion gives the identity

    c iW-iw = iw*A - iw*iW*R - c*iW*B.                (1)

Consequently adjoining `c iW-iw` does not alter the ideal. Both R and
this consequence have nonzero constant pivots. They can be solved as

    W=cw,       iW=iw/c.                             (2)

Substitution (2) into every original polynomial produces an ideal in
the remaining variables. The quotient rings before and after this
substitution are isomorphic: the forward map substitutes (2), while
the inverse includes the remaining variables; R and (1) show that the
compositions are identity modulo the corresponding ideals. In
particular no component is lost, no new localization is used, and all
remaining coordinate projections, including s and w, are unchanged.
The W inverse relation becomes the existing w inverse relation. QED.

For X29's full unsplit plane,

    a=0, h=2+w, k=1, r=2, t=2s-2, W=4w, s*w!=0,

take c=4. The formula remains valid over Q, F32003 and F32009. It does
not remove the h=0 fiber w=-2, and it does not reintroduce s=0 or w=0.

## Exact implementation contract

`restart_rank_compact.py` locates literal nonzero scalar multiples of
R, A and B among the source equations, records their indices and
scalars, and verifies (1) using those exact source rows. If any required
row is absent, it stops instead of assuming ideal membership. It then
substitutes only W and iW into all original equations, retaining every
nonzero pullback and recording which rows become identically zero.
No generic elimination routine is allowed to replace s or w.

The output contains the same physical map and field, the exact
reconstruction (2), transformed inverse-guard metadata, all source row
indices and the original equation-list hash. Exactly two graph
coordinates disappear from the ring; no unconstrained variables are
dropped. This preserves scheme dimension as well as emptiness.

Example commands, reserved for root's sole heavy-computation slot:

```sh
SW_TIMEOUT=20 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_rank_compact.py --self-test --tag restart_rank_compact > swarm/X29/runs/restart_rank_compact_selftest.txt 2>&1
SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/restart_rank_compact.py swarm/X29/runs/restart_a0_sw_L11.json --tag restart_a0_sw_rank_compact > swarm/X29/runs/restart_a0_sw_rank_compact.txt 2>&1
```

The artificial self-test checks differently scaled source rows over Q
and two finite fields. The implementing helper performed no runs;
success or failure must be read from root's saved test/run artifacts.
Compaction itself does not decide whether the final ideal is unit.
