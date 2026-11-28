# Brief template: review lane

The orchestrator fills in the brackets and writes the result to `swarm/<ID>/BRIEF.md`; no brief writer is needed.

---

# Review lane <ID>: <short name of the part reviewed>

**What to review:** <facts by id, a topic tag (`swarm/sw facts render --topic <tag>`), or theorem files>.

**Look for:**
- results that are standard: replace the proof by a precise citation (Stacks Project through `swarm/sw stacks`, or a
  textbook with theorem and page);
- simpler arguments: write them out in full;
- gaps: unstated hypotheses, steps that do not follow, steps resting on a computation whose check is weak.

**Write** `swarm/<ID>/result.md` with one entry per item reviewed: sound as it stands / simpler argument (file) /
standard (citation) / gap (where, and what would close it). New proofs and their checks go into `swarm/<ID>/`.

**Setup:** model <model>, cores <a-b>, time limit <hours> from <start>, no cluster.
