Last updated <YYYY-MM-DD HH:MM> by <agent>

# STATUS (round <n>): what is proved, claimed, open

Terse, for agents. Carried forward from round <n-1> (its record: `rounds/R<n-1>/RESULTS.md`). Evidence words and
referee grades as in `rules/COMMON.md`; glossary: `reports/guide.tex`, App. A. "mod p" = unit ideal at 65521 and
32003/32009 unless said otherwise (name other primes where they occur). No proof here has been read by a human.

Format (`rules/ORCH.md`, "Keeping the files clean"): one `###` subsection per statement. Inside it: short bullets,
`####` subsections for the parts of a statement, or a table with short cells; lines at most about 120 characters.
Each subsection gives the grade (quoted from a named REVIEW verdict), the scope (stage, parameter range, primes,
engines) and pointers; proofs, numbers and discussion stay in the lanes' `REVIEW.md`, `theorem.md`, `result.md`. No
job IDs or running states (those live in `JOBS.md`). Budget about 15 KB. When a statement changes, rewrite its
subsection; do not append.

## Goal

`PROBLEM_STATEMENT.md`. <One line: whether a solution or a nonexistence proof is known.>

## Main implications

Proved = refereed ACCEPTED or accepted in outline.

### <Theorem name> (<setting, e.g. vacuum, stellarator-symmetric, elliptic axis>)

- Statement: <hypotheses> -> <conclusion>.
- Status: <grade of the implication>, quoted from the verdict it names (<lane> REVIEW, verdict <k>); parts in
  outline: <which>.
- Finite input: <its finite hypotheses, each with a pointer to its subsection under "Finite statements">.
- Source: <files>.

## Finite statements

### <Name, e.g. (AX)(ii-b)>

- Statement: <what is asserted; stage; parameter range>.
- Exact over Q: <scope> (<lane> <theorem>; <grade> (<lane> REVIEW, verdict <k>); <checkers>). Or: none.
- mod p / numerical: <scope> (<primes>, <engines>, <evidence level>).
- Missing: <what is open>. Requests: <request names, e.g. M52/IIA10; their state is in JOBS.md only>.
- Source: <files>.

### <Name of a statement with several parts, e.g. (AX)(ii-a)>

#### <Part, e.g. second target>

- Exact over Q: ...
- Missing: ...

#### <Part, e.g. first target>

| Piece | Evidence | Source |
|---|---|---|
| <parameter region> | <level, primes> | <file> |

## Side results

### <Name>

- Statement: ...
- Status: ...
- Source: ...

## Open questions

### Q<k>. <Title>

- <State, evidence level, pointer; one fact per bullet.>
