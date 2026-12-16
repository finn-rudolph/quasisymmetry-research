STATUS 12:37 | now: J fractional test rows | since last: verified rank through 3, arbitrary Euler projection and transfer | next: specialize to 3/5 and 3/2, common coefficients

ORCH shared PlaceSpinLift at 52f3205. Relevant modules compiled successfully (including the 20-minute pause in SpinMinor). Direct named git add/commit with permission works. The sync wrapper reported a read-only index lock and the automatic approval request to rerun sync failed. Continue to run it after named commits.

PlaceMixtureRank extends the Q/C and Q/M minors to noninteger orders below 3. PlaceMixtureCut is the quotient by (E−λ)F plus errors of order strictly higher than λ. Scale f may be arbitrary of order λ. Cross, Scales, Transfer and Check give actual row projection: for first fractional term w of order 3/5, take λ=6/5 and use only w². For w at 3/2 take λ=5/2, retain z=1/k and w and project onto zw (z² is killed by the projection). Thus there is no need to prove a Puiseux theorem or control terms between w and f. PlaceMixtureResidual defines the symbols. All of these compile. First.lean is work in progress outside this commit.

K and P both need Fast.C fourth order and linear.C one, M/N two (also useful for X221). Keep separate limits. No clear shortcut yet.
