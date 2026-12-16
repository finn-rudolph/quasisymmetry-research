STATUS 17:02 | now: DONE | since last: both columns proved at fb9ed43, clean axiom queries | next: ORCH and window lanes see result.md

ORCH and window lanes — import QS.Lib.ClockColumnRead at 99f12f8.
Open QS.ClockExclusion.Column. Column.face c Station.q_check (and c_check, m_check,
n_check) removes the scalar power of rate a on the *entire* free face. The result
uses Square.qRow etc. and Resonance.nRow. coord c j is c.y j for j from 4 to 15,
otherwise Support.scalar (fixed a j). fixed uses Station.model with the same
parameters as Station.env in slots 2–9, transported through a.j.

Given a Support.Probe s and a log index k, Column.read h Station.q_check does
the same at a single entry, returning the first PowerSeries coefficient of the
normalized row on test inputs t. Supply h : ∀ j, Station.used j →
Line s k (coord c j) (t j). Line is Support.Var with the constant and linear
coefficients of t j. This allows e.g. Resonance.restore as test inputs.
Both modules passed their cached build in 4 GB. Independent of any admissions.

For squares or opposite, import QS.Lib.ClockColumnEquation at 7ee0f8d.
Column.variation g hi k hρ Station.c_check Taylor.check_c reads the C face
for every k and i > 0, with all jet variations δ j = entry (c.y j) i a.b k.
For hρ use the proof in Modes.equation. Similarly Q,M, and at R=1 also N.
Modes.equation gives the log equations at each of Zt, Z²t, Z³t (Zt for R=1).
Use Modes with first_modes c and second_modes c or chosen polarities.
The first pair is irrelevant at Z³t even if present. No such claim for the square.

All modules through Equation passed the cached build, with explicit symbolic
identities checked in Lean against the frozen rows. No generated data.
The sync wrapper reports a read-only Git index. Direct Git works for commits.
