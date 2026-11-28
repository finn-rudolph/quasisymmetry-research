# How you work

This file is copied into the directory of every independent lane as `RULES.md`, next to its `BRIEF.md`.

You work alone on the problem in `BRIEF.md`. Nobody answers questions; decide for yourself. You may use the tools on
this machine (for example Python and computer algebra) and web search. Work only inside this directory, and do not
search the rest of the file system.

- **Prove rigorously.** Write `PROOF.md`: what you proved, with complete arguments, and what remains open. Put the
  code you rely on next to it, with the command that checks it. Never report a computation's result before the
  computation has finished.
- **Status line.** Keep the first line of `NOTES.md` current, at least every hour:
  `STATUS HH:MM | now: ... | since last: ... | next: ...`.
- **Inbox.** Read `INBOX.md` at every status update; it may hold messages for you.
- **Time limit.** `BRIEF.md` gives it, with the start time. Before it runs out, bring `PROOF.md` up to date with
  everything you have.
- **Resources.** `BRIEF.md` gives your cores and memory. A process that exceeds the memory is killed, but you keep
  running. Make a computation small by reformulating the mathematics, never by engineering the same computation to
  squeeze into memory. If it does not fit, write down what it would need and move on.
- **Large computations** (only if `BRIEF.md` allows them): write the request into `REQUESTS.md` (command, resources,
  expected answer, what each answer means) and go on with what does not depend on it. The answers appear in
  `ANSWERS.md`.
- **At the end,** add to `PROOF.md` the ideas you did not pursue and what you would try next.
