# X30: nearly circular axes, all eta: finish X28's near-axis exclusion (certificate, then eta, modes, asymmetry)

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X30. Your cores
are 6-11 (`swarm/sw run X30 ...` pins them; msolve / Singular from the shell with `taskset -c 6-11` and a `timeout`).
Memory: SW_MEM_GB at most 4, one heavy job at a time. If you delegate subtasks to sub-agents, they follow the same rules
(write only in `swarm/X30/`, run code only through `swarm/sw run X30`, no git, no installs, no network); only you sync.
Other lanes' scripts write into their own `runs/` directories: copy a script into `swarm/X30/` and change its output
path before running it.

## Where things stand

Read `swarm/ORCH/referee_round3.md` sections M3, M10, X8 and X28, then X28 completely (`result.md`, `theorem.md`,
`circular_theorem.md`, `circular_exceptional.md`, `circular_parametric.md`, `vacuum_reduction.md`,
`higher_order_reduction.md`, `pressure_terminal.md`, the audits and `REPRODUCE.md`).

X28 reduced M10's fourth-order near-axis problem for nearly circular axes (stellarator-symmetric, unit circular base,
pure n = 2 first variation, non-resonant beta branch) at eta = -1 to a small exact system
`swarm/X28/runs/circular_parametric_linear_reduced.sing` in (sat, h, P, x = nu^2, w = z/nu), and proved both
exceptional divisors (z = 0, z = nu) obstructed. The orchestrator then found: that system is the UNIT IDEAL modulo
32003 and 65521 (msolve reduced basis [1]) and msolve over Q reports no solutions ([-1], 0.5 s). Caution: msolve does
not parse parentheses; expand the saturation to sat*x*w^2 - sat*x*w - 1 first, otherwise it silently misparses and
returns a spurious basis. So at eta = -1 every nearly circular deformation is (very probably) obstructed at second
order in eps; what is missing is a characteristic-zero certificate, and every other eta.

## Task

1. Certificate at eta = -1: an exact proof over Q that the ideal is (1), e.g. an explicit Bezout identity
   sum h_i f_i = 1 with rational polynomial multipliers, verified by an independent script (X13's `bezout.py` is the
   model), or another exact method with a written correctness argument. Then state the theorem with all hypotheses.
2. All eta: redo X28's reduction with eta symbolic (eta != 0), including the exceptional divisors, and decide the
   resulting system (msolve over F_p at several primes and over Q; then a certificate if it is the unit ideal). If it
   is not the unit ideal, describe the solution set exactly and check whether it has real points with nu != 0: a real
   point would be a nearly circular axis that passes fourth order, which contradicts M10's numerical picture and is
   important.
3. As far as time allows: other first-variation modes n (3, 4), mixed first harmonics, asymmetric bases (lambda then
   includes sigma), and the resonant beta branches X28 set aside.
4. Write `swarm/X30/NOTES.md`, `swarm/X30/theorem.md` for proved statements, `swarm/X30/result.md` with each claim's
   evidence level (exact over Q / exact mod p at several primes / numerical). Formal expansions are not fields: say so.

## Restart (15 Nov evening, after the Codex usage-limit stop)

Your previous session was cut off at 16:32 by the Codex usage limit; the orchestrator committed its work (4225281) and
refereed it (`swarm/ORCH/referee_round3.md`, section X30: the eta = +-1 mode-2 theorem accepted, exact over Q; the
all-eta partial results accepted in outline). This is a fresh session with no memory of the old one: read
`swarm/X30/NOTES.md` completely and that referee section, check `swarm/X30/runs/` for runs that were killed mid-way,
and continue from the recorded next steps. Do not redo finished work.

Priorities: (1) task 2, the generic all-eta system (and the Z0 / generic-h charts that timed out); (2) modes 3 and 4;
(3) asymmetric bases and the resonant beta branches. The memory rule is unchanged (at most 4 GB, one heavy job).

New lane alongside you: M23 (Claude) looks for a general (Fredholm / sign) argument for X28's axis conditions about a
genuinely 3D axis and will use your nearly circular results as a test case. Post each result on the bulletin promptly
and read its lines (`swarm/sw read X30`).
