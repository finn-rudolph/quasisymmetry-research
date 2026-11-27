Last updated 2026-11-27 15:35 by the orchestrator (Claude Opus 5.5)

# X56 (check): prior-art check and brief for R11 I112, a corner-adapted certificate for (AX0)(i)'s piece A

You are X56, the **prior-art check** for a lane on R11 I112 (`rounds/R11/IDEAS.md`). Both this check and the lane
it may lead to run on Astra (Codex, gpt-6.2-astra), effort xhigh (the user, 27 Nov).

- Rules: `rules/COMMON.md`, and `rules/REFEREE.md` section "Prior-art check and brief (before a lane is launched)".
  That section is your task description. Also read `rules/LANE.md`: the brief you write is for a lane, and
  "Cluster requests" there means structure first.
- Cores 4-7 (`swarm/.state/X56.cores`), 3 GB per process; `SW_MEM_GB` up to 6 for one run at a time when `free -g`
  allows. Run every computation through `swarm/sw run X56 ...`. At most two heavy processes at once.
- Read long files by line range, after a `grep -n` for the heading.
- Think boldly and independently. Be critical of the question itself (the user).

## The question

Theorem A0 (881d8f5d) needs (AX0)(i) at stage 10 over Q (ea4faafd). What is known:

- **Over Q:** piece A is reduced to the curve D(h, s) = 0 (6957894c, X47's Cramer circuit for the target g_1^2).
- **Shrinking D by more circuits (I106) is walled as posed** (`swarm/M108/PRIOR_ART.md`, unrefereed):
  - every g_1^2 circuit shares the curves C_V and C_13;
  - the exact det M contains them.
- **The one-prime lift at 65521 (I107) stopped** at the corner h = s = 0:
  - closed strata: d4dedf66, 0e37d935, 3618a90b;
  - open there: several unbounded raw directions, and 40 finite centres with an s-tangent (U46);
  - `ea4faafd` `missing` has the full open list.
- **Both routes stop at that corner.** Every row of M48's core (57feea1d) lies in (h, s), so core circuit
  determinants vanish there to high order. The family of raw zeros with s = 0 passes through the corner and runs to
  raw infinity along its free k_l v0 unknowns.

**I112's idea:**
- In M48's raw coordinates, after X49's level-8 quotient, the corner face is a reduced linear sheet with a unit
  Jacobian along the s = 0 family.
- So a Cramer circuit of the raw rows, for a target s^m g_1^k, might have a determinant u(h, s) with u(0, 0) != 0.
- Then no zero with s != 0 lies near the corner at any prime, and the corner closes over Q at once.

The unknown is whether the raw poles force u(0, 0) = 0, as the core's fatness forces det = 0.

**Settle:**
- Can such a certificate exist?
- What does it cost, and what is its cheapest decisive test?
- What would Theorem A0 over Q still need once the corner is closed: D(h, s) = 0 away from h = s = 0, the other guard
  corners, parameter poles, mixed infinity? Price the whole route to A0 over Q, not only the corner.
- If you see a better formulation for that corner, or for A0 over Q, say so and test it instead.

## Where to look (the search in `rules/REFEREE.md` comes first; these are starting points)

- **Facts** (`swarm/sw facts show <id>`):
  - 881d8f5d, ea4faafd, 6957894c;
  - d4dedf66, 0e37d935, 3618a90b;
  - 57feea1d, 23824c47.
- **Knowledge:** K23, K65, K67, K84 (`knowledge/INDEX.md`, then `knowledge/methods.md` by line range).
- **IDEAS:** I106, I107, I112 and U46 in `rounds/R11/IDEAS.md`.
- **Files:**
  - `swarm/X47/theorem.md` (the circuit, the point-lift support, BPLANE);
  - `swarm/M108/PRIOR_ART.md` (why core circuits are walled);
  - `swarm/X49/earlier.md` and `swarm/X49/theorem.md` (the raw projections P_L, the level-8 quotient, the corner face);
  - `swarm/X49/REVIEW_2.md`, section "Stopping, and what Theorem A0 over Q would need" (where I112 was proposed; its
    verdicts 2-5 establish the corner face's structure).
- **I112's suggested first test:**
  - X47's point-lift support (K65) on the raw rows for the target s g_1^2 at a point of h = 3;
  - then the circuit's determinant mod p on two lines through the origin, (h, s) = (lambda a, lambda b), at a few
    lambda;
  - compare its lambda-order at 0 with the order forced by s.
  - K23 warns that raw-size certificates may be large. Improve on this test if the search suggests a cheaper or more
    decisive one.

## What to write (`swarm/X56/`)

- `PRIOR_ART.md`, as `rules/REFEREE.md` says.
- The lane's brief, as **`swarm/X56/LANE_MISSION.md`**, not MISSION.md: MISSION.md is this file, which the launcher
  reads. On the user's approval the orchestrator renames it for the lane.
  - Write it for an Astra lane on cores 4-7: the question, what is known, what is wanted, what we learn if it works
    and if it fails, the kind of lane, a stop criterion, required reading.
  - Point the lane to the mathematics and the rules, not to earlier reviews as a model of what referees expect.
- `result.md` at the end (the launcher stops on it). Keep it short:
  - your recommendation (launch or not, target or exploration lane) and why;
  - what the first test measured;
  - the odds and the price;
  - the main risk;
  - what the brief changed against the question.

If the search or the test shows the question answered, walled or mis-posed, say so plainly instead of writing a
brief around it.

## Not in scope

- Launching the lane.
- Cluster jobs: specify any that are needed, with weights per `rules/CLUSTER.md` "Weights"; the orchestrator submits.
- Editing `knowledge/`, `knowledge/graph/`, `rounds/*/IDEAS.md`, `JOBS.md` or other lanes' directories.

## Running beside you

- The referees of X51 (cores 0-3), X54 (cores 12-15) and X55 (cores 8-11).
- X43 (paused).
- Do not touch their files.
