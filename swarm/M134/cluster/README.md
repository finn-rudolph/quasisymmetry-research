# M134 cluster requests

## CART8: M35 Proposition 1 at level 8 as a symbolic Cartesian identity (all jets free)

Command (clean checkout of branch `swarm`, repository root; python-flint only, single-threaded):

    python3 swarm/M134/c4_cart_symbolic.py 8 > c4_L8.txt 2>&1; echo "exit $?" >> c4_L8.txt

Resources: 1 core, 120 GB, 24 h. Measured: level 6 takes 11 s and 0.62 GB peak; level 8 was killed locally above
6 GB during the symbolic engine run (verify=True). Growth is steep; 120 GB is a guess, more is fine.

Expected answer: the last line `SYMBOLIC CARTESIAN IDENTITY, LEVELS 4..8: ALL OK`, exit 0 (exit 3 = a check failed,
which would be a finding about M35's engine: post it at once).

Meaning: the engine's conditions E4, E6 and E8 (the latter used by (AX_p) at stages 9-11) equal the Taylor
components of (F u).grad F of the slaved field at a GENERAL point of the line, as identities in all jets; this
extends the level-4/6 check (`c4_L6.txt`) and the referee's sample-point check (cart8, 3 seeds). It is confirmation
only: the necessity proof (`engine_audit.md`) is level-independent and does not wait for this job. Please copy
`c4_L8.txt` back to `swarm/M134/`.
