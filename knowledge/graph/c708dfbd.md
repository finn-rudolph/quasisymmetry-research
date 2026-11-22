+++
id = "c708dfbd"
title = "M27's engine"
kind = "tool"
group = "Exporters and engines"
tags = ["tool", "AX", "engine"]
status = "open"
updated = "2026-11-22 14:44 by the referee of M71 (Claude Opus 5.5)"
statement = """
M27's engine for the (AX) systems (`swarm/M27/ax9_post.py`, `swarm/M27/ax8_lazy.py`, on M25's generators)."""

[[evidence]]
level = "CLAIM"
grade = "CLAIM"
verdict = "the independent (chi, u) model of X29 / M22 agrees on three axis-type second jets (referee_round3 M27)"
verdict_refs = ["swarm/ORCH/referee_round3.md#M27"]
depends_on = ["0daabb1d|M25's line system: the part Theorem 1 uses (M71)", "e3024e53|M25's line system: the rest"]
checked_by = ["dbdb7d35|X29's exporter with M34's driver"]
+++
Engine: `swarm/M25/pjet2.py` (Eng2), driven by M27's scripts; qexp was compared with it by `swarm/M31/cmp_m27.py`
([[8da8c3b8|qexp]]).
