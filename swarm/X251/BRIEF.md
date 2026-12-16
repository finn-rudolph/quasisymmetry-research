# Lean proof lane X251 · The smaller section for three projective arguments

Read `rules/lean/PROOF_LANE.md`, the [pressure guide](../../lean-pressure/README.md)
and `lean/README.md`. Work only in lean-pressure and swarm/X251.
Follow the pressure guide's cached module checks in place of the generic
end check. Keep the vacuum project intact.

## Assignment

Implement the finite part of X250's proposed simplification for 13, 20 and
27. Read the handoff with `git show 5d77d13:swarm/X239/NOTES.md` and the
pilot and notes at 0b1aac0 in swarm/X250. X239 owns the geometric
argument and has handed you the file at e507cf0. To start from that file
in your private worktree, run

```sh
git show e507cf0:lean-pressure/QS/Lib/ShellDirectionCut.lean > lean-pressure/QS/Lib/ShellDirectionCut.lean
```

Prove `QS.IndependentClock.Shell.Direction.cut_span` there. Keep its
signature and all the definitions intact. Use the original X153 source
and X213 review to check the inputs independently. X250's proposed cut
is new. Test it and the specified remainder basis before committing to
a certificate. If a simpler exact argument works, use it and say why.
Tell ORCH and X239 promptly of any problem or improvement.

This is a dedicated certificate assignment. First do the mathematical
reduction, small tests and symbolic link to the actual inputs. Send
large tests to the cluster. With the cluster down, work on the parts
that fit naturally. Reserve bulk generation until the proposed reduction
is supported and X250's search for a simpler argument has been checked.
Use new modules prefixed ShellCut in QS/Lib or QS/Proofs and place bulky
generated content in QS/Data, with generators under gen and coordinated
register rows. Never rely on a generator or a modular equality as a proof
of a rational identity.

Run the affected cached builds and axiom checks. Report what was checked,
exactly what remains and the evidence for the first test. Commit named
files and run `swarm/sw sync X251`.

## Setup

Astra xhigh, 2-3, 5 GB, worktree `~/Code/mhd_wt/X251`. Time limit
5 hours from 2026-12-15 13:37 EST.

For a short paper and website, keep the argument easy for a fresh agent
to trace through named lemmas. Before expanding a family of cases, look
for a mathematical shortcut. For a large new certificate family outside
your assignment, derive your result from the precise named obligation
and hand off its inputs, guards, source, consumer and first test to ORCH.
Keep small checks with their argument. Any module prefix
restriction above applies to Proofs and Lib. Use lean-pressure/QS/Data/
for bulky generated material where practical, with its generator in gen/
and register rows coordinated with ORCH. Point from the mathematical
lemma to the checked identity and generator. Leave existing files in place.
Use the pressure guide's targeted end checks. No lane-wide audit or
comparator. Use cached dependencies. Work on the conceptual
proof and certificates that naturally fit. Do no memory engineering for
local limits. For larger builds preserve sources and exact commands,
commit your work, request a cluster run and return PAUSED if blocked.
The local cap is for scheduling only. A few hundred GB per job on an
academic cluster is acceptable. Alert ORCH before costly memory work.
Any extra complexity for speed needs a measured gain that justifies it.
Defer substantial optimization until the complete proof is profiled.
