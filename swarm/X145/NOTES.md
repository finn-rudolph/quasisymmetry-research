STATUS 16:55 | now: complete (CLAIM) | since last: full annular one-torus exclusion and signed top modes, expanded exact checks PASS | next: independent review

Read the brief, lane/common rules, statement, R21 aim, Question 2, S5 proposals, X72 formulas and pressure definitions. No inbox at initial check. X145 deadline 20:44 workstation time. Only analytic work so far, no runs.

- For the Issan arbitrary-period ansatz the sign in s only changes a real constant in C2. The positive monomials in S5's rational identity really are positive also in families 2 and 3. The stretched fourth harmonic has the stated normalization.
- For the annular extension, translated profiles force the same mean of reciprocal strength. This is a quadratic in the second line label after centering, so a compact label circle has exactly two lines at each interior radius, coalescing at both ends. If the relative phase is constant their profiles coincide. A varying phase faces the uniform root bound of BRIEF_NOTES. With finite support, a nonzero coefficient at twice the largest index must be identical on the two lines, giving a discrete relative phase. Check opposite modes by a Laurent expansion at zero.
- For shear, test both the constant coframe condition in S5 and the stronger necessary condition dF wedged with d(BF) = 0. Avoid branch detours by clearing metric denominators and taking even and odd parts in cos(2 zeta).

## Pressure and single-leaf tests

[surface.md](surface.md) shows pressure resonance is isodynamic on one torus, and gives a profile translation lemma directly from the scalar rank condition for flows with analytic common time. [pressure.md](pressure.md) excludes all displayed pressure families at all regular radii (CLAIM). Beyond S5, one continued section suffices for shear. Formula (5) tends to -2k^2/lambda^2 while F_zeta is nonzero and F_chi vanishes. Clearing D and reducing by w^2=epsilon^2-v^2 with both real signs removes the metric branch issue. Checked the proposed two-section signs as well.

Ran SW_MEM_GB=2 swarm/sw run X145 swarm/X145/check.py > swarm/X145/check.txt 2>&1 from root. Finished PASS, exact symbolic identities only. Includes both shear signs and Laurent opposite-mode checks with an optional winding m. No pending runs or requests. Inbox absent at update.

## Completion

[vacuum.md](vacuum.md) proves the annular classification (CLAIM). After removing translations, opposite Laurent modes above the fundamental cannot cancel the highest doubled harmonic identically. It suffices that this harmonic agree between the two lines, since their continuous relative phase lifts from zero. The quadratic mean at a radial extremum forces beta = 0 by differentiation along the embedded label circle. This closes the constant-shift issue. For unbounded support, use the five-root bound from BRIEF_NOTES in the difference of the two profiles. The extension to N(z^d) also works and a full physical circle contradicts a single global root when d > 1.

Expanded check.py for the confocal geometry, field derivatives and vacuum frame. Reran the command above and read check.txt after completion, PASS. No live runs or cluster requests. The final scope, evidence, exceptions and review recommendations are in [result.md](result.md). No inbox at final update.

At startup I ran a read-only git status in the same shell call as the initial rule read, before seeing the lane restriction. Subsequently used swarm/sw for repository status and sync. All work files are in X145.
