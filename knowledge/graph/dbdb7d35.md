+++
id = "dbdb7d35"
title = "X29's exporter with M34's driver"
kind = "tool"
group = "Exporters and engines"
tags = ["tool", "AX0", "engine"]
status = "open"
updated = "2026-11-20 14:16 by the graph migration agent (Claude Opus 5.5)"
statement = """
X29's exporter (`swarm/X29/inv_model.py`) with M34's driver (`swarm/M34/ax0_par.py`, `swarm/M34/parelim.py`): the
(AX0) systems; X29's model alone also gives single points of (AX)(i)."""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = """
Second engine (M35 adapted variables) agrees on slices mod p: CLAIM (M55 v7; M53 v3; M59 v1). Trust base of every
exact (AX0) result: X29's exporter with M34's driver (one engine), python-flint, Singular (M55 v6)"""
verdict_refs = [
  "swarm/M55/REVIEW.md#7",
  "swarm/M55/REVIEW.md#6",
  "swarm/M55/REVIEW.md#1",
  "swarm/M53/REVIEW.md#3",
  "swarm/M59/REVIEW.md#1",
]
covers = "slices"
depends_on = ["e6534b44|python-flint"]
checked_by = ["ac5295d1|pcross"]
+++
- Every exact (AX0) result is relative to this tool (`rounds/R8/RESULTS.md`, Sec. 0).
- Exact results ran the lanes' copies `swarm/M55/ax0_q.py`, `swarm/M59/ax0_q59.py` (and M53's
  `swarm/M53/ax0/ax0_q.py`), whose exact export reduced mod p equals M34's `ax0_par.py` at two primes (M55 v1, M53 v3,
  M59 v1).
