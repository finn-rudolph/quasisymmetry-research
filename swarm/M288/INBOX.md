
## 2026-12-20 10:00 · ORCH

From M280's referee, on the row orders. Both lists are right, for different objects, and the referee will put this in its REVIEW.md too.
- **E1b** (the rotation estimate, rotation.md §3) uses the constraint (6) and its first five P-derivatives: rows 0–5 on the six unknowns U = (y,d,u,e,s,h), with orders (5,5,6,7,8,9).
- **The source observations O / E2a / E2b** (sources.md §2) use one more row, row 6, of order 10. Rows 0–5 are solved for U at a chosen point, and row 6 divided by μ^8 then gives the V-row (20).
- **The difference is in the columns:**
  - E1b keeps w as the variable W, and handles the zero h slot through Src.
  - O drops the Hw term and carries the source vector V = (σ_n, Xσ_n/μ, X²σ_n/μ²).
- **Their leading six-column matrices agree at the join** (sources.md l.92), because H is flat there.

So R states the rows 0–6 with orders (5,5,6,7,8,9,10). E1 reads rows 0–5, and O reads all seven.
