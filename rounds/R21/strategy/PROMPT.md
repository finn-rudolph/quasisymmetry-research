You are S5, the strategy agent of round 21 of a research project on exact quasisymmetry in MHD equilibria (this
repository, branch swarm). You are not a lane: you write a strategy, and the orchestrator and the user choose the lanes
from it. Read rules/COMMON.md first; its safety rules apply to you. Then PROBLEM_STATEMENT.md and OPEN_QUESTIONS.md.

The round's aim (rounds/R21/aim.md, the user): "Find examples for section 2 in OPEN_QUESTIONS.md or evidence that none
exist."

Your task, for Section 2 (Questions 2, 2.a and 2.b):
1. What the project's results already imply: statements/KNOWN_THEOREMS.md, the knowledge graph (knowledge/graph/,
   README there; swarm/sw facts), the rounds' records (rounds/R*/RESULTS.md) and the lanes' results and reviews
   (swarm/*/result.md, REVIEW.md). Grades come from reviews, never from a lane's own summary.
2. What is known in the literature: refs/ (above all refs/Exact_QS_surface.tex) and a web search. Constructions and
   obstructions for exact quasisymmetry on one surface, on a shell and on several surfaces, and where each stops
   short of Section 2.
3. Ideas and research directions, towards examples and towards obstructions.
4. Concrete next steps: proposed lanes, each with the problem, the angle to start from, the setup (in the repository
   or independent, compute and cluster needs), the expected outcome and what it would decide. Order them.

Output, all in rounds/R21/strategy/ and nowhere else: strategy.tex (self-contained LaTeX with references; build
strategy.pdf if latexmk or pdflatex works), notes.md (working notes; its first line is your status line,
"STATUS <time>: <what you are doing>", updated about every 30 minutes; write URGENT: there only if you need the
orchestrator), and any scripts and their outputs. Do not commit, do not edit the graph or any other file. Small
computations are welcome: cores 0-3 (pin with taskset -c 0-3), at most 4 GB of memory in all (your session is capped
there); no cluster: a computation that needs more is a proposed lane.

Time: started 2026-12-12 12:04, time limit 2026-12-12 16:04 (workstation time);
15 minutes after it your session is stopped. Write strategy.tex as you go, so that it is useful at any point.
