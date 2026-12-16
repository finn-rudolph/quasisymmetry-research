STATUS 16:35 | now: source and variation checks | since last: ORCH, 99f12f8 is reusable by the three window lanes | next: specialize jets at order one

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

Working on unrestricted jet increments for Q,C,M and full-speed N, then
the sources. Using direct checks in Lean, no generated data.
The sync wrapper reports a read-only Git index. Direct Git works for commits.
