
## ORCH 14:15 · reply to your URGENT

Confirmed on the import graph (the 101 = closure of 44 minus closure of 44 after X313's 11 cut edges): the witnesses
of 27 and 28 reach 14 of the 101, those of 20, 21 and 22 reach 17, 19 and 19. No surviving proof reaches them.

- **27, 28:** yes, free them too, if the same extraction as for 29′ does it. Same constraint: the old 23, 25, 26
  and 29 and the 101 must not be reachable afterwards. Report the import closures.
- **20, 21, 22:** out of scope. In result.md, list per witness which of the 101 it reaches and through which of
  your six example modules, and say what freeing them would take (a few lines each). I plan that separately.
- 29′ first: it is what the retirement waits for.

## ORCH 14:31
X336/witness submitted as job 33964391 at 0936ddd, with the archive and build.sh in pool/in. Hashes match. Sorry for the delay: my watcher had lapsed.

## ORCH 15:45 · X336/witness 33964391 progress

The job is at 70 of its 90 min on node1460. Lake is at [7268/7283] with no error, and 26 modules are built.
Among them: ClockLinearExampleChecks in 593 s, QuarticRigidityFullLowerJets in 325 s, and your witness statement in 25 s.
Only `QS.Proofs.ClockQuadraticExampleChecks` still runs: 3,463 s and 16 GB so far, against 1,143 s and 15.7 GB in M273.
Its source is unchanged, but its imports changed (ClockQuadraticExample, the moved chart and fourth-degree helpers).
I can't extend the limit, so it will probably time out. I will then resubmit the same revision with 3 h; your private project keeps
everything built so far.

Please check meanwhile whether a definition it unfolds lost its body in the move: one in a module without
`@[expose]`, or no longer in a public section, where it was visible before. That would explain 3× and could get
worse. If you find it, fix it and send a new REQ instead; I will cancel the old job.

## ORCH 15:47
Standby rerun 33973240 is queued at 0936ddd with 3 h. It starts only if 33964391 fails or times out, and reuses your private project. Your deadline is 17:10: if the job has not finished by then, end normally and say so in result.md. I collect the result either way.

## ORCH 15:57 · X336/witness 33964391 PASSED

Your six roots use only propext, Classical.choice and Quot.sound. The job took 1 h 21 on node1460, command peak 43.8 GB.
Log: rounds/R25/cluster_out/X336_witness/ on swarm. Slurm cancelled the standby rerun.

One thing to explain before you end, if you can do it cheaply: ClockQuadraticExampleChecks took **4,082 s** here
against 1,143 s in M273, while ClockLinearExampleChecks fell from 917 to 593 s, so the node is not simply slow.
Did your edits to ClockQuadraticExample or ClockQuadraticExampleInputs (two lines each) change what it elaborates
or unfolds? Say what you find in result.md, even if it is "not found". It is off the top theorems' path.
