The following is a preliminary file structure plus ideas for the content of rules files for Lean formalization. You are a rule writer agent that works out a good set of rules to formalize the statement (N) in Lean. You should think about a lightweight and reliable process.

rules/lean
STATEMENT_LANE.md
PROOF_LANE.md
STATEMENT_REFEREE.md
PROOF_REFEREE.md

Statement writers: typically short, translate a natural language statement to lean, ensuring that the hypothesis and conclusions are exactly the same. If the natural language statement is ambigious in any way and there are different ways to resolve the ambiguity, this must be flagged.

Statement referees: check that the natural language statement really matches the Lean one. An idea: We could also initially give it only the lean statement, then it writes a natural language statement from the lean statement, so it is unbiased. Then, when it has written the new natural language statement, it also gets the original natural language statement and compares the two. Do you think this is sensible or just unnecessary overhead?

Proof writers: cannot change the statement, only implements the proof. I'd not be too strict that it has to follow exactly the proof it was given in Human language, but leave the agent some freedom here. If we care about an intermediate step of the proof so much that we don't want it to be changed, we should let a statement writer write that statement independently. Does that make sense? This way, responsibility for statements and proofs stays separated.
Proof writers should not "shut down their brain and try to get Lean to compile". If there is a gap, they should note it and try to fix it. If they see a shorter or "better" proof, they should to go for it and note it. If they make an interesting observation or believe the hypothesis are too strong / conclusions too weak, they should note it.

Research online for tips, processes, frameworks for lean formalization. Get inspired and include useful ideas you see in your assessment. Also get up to date what AI has done in math in the last months, it is very capable.

Read rounds/R19/strategy/strategy.tex.

Assess these proposed rules. Say what is left unspecified and what will likely go wrong. Of course, we'll also have the agents read COMMON.md so "left unspecified" refers to lean-specific aspects. The user has never used lean before and might very well have misconceptions about how a Lean workflow works. Write your assessment and suggestions in rounds/R19/lean_rules/ASSESSMENT.md.

keep it short: We want to have a very solid process, but it's not like we have to formalize millions of lines. The scope is a ~100 page proof, which was produced by AI agents under a rather careful review process. We want to have a light workflow and not get buried in bureaucracy.
