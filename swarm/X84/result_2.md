# X84 continuation at the generic position prime

**The affine alternative on the forced tie is excluded for all \(p>1\). The stationary-affine conic splits into at least two configurations at its second normal layer, at one fixed profile with \(h_F=-1\).** This meets the continuation's per-node stop rule. **(T) remains open.**

## Results and evidence

1. **Forced tie.** At \(m=p-\tfrac12,\ \omega_F\ne4\), the two-affine family can only balance at \(p=3/2\). At that value two third-order rows impose \(U/c=B/d\) and \(U/c=-B/d\) on the two nonzero rates. The contradiction is uniform in all profiles. I also recomputed the preceding balance condition with the referee's raw engine. Its reduced \(H_{30}\) coefficient is \(-1400UVX^2/27\), and the first-order cancellation holds identically in the speed parameter \(L\). The stationary-quadratic alternative remains. **Exact algebra in two raw engines; local exclusion CLAIM pending referee review.** [Proof and reproduction](balanced_affine.md), [uniform determinants](affine_uniform_review.txt), [balanced coefficients](tie_balance_review.txt).

2. **Stationary conic.** Fix \(p=2,\ m=7/5,\ t=q^5\), with the same stationary position \(c\), leading centre and moving-position rate in both cases. After the unit \(W_{31}\) solve, the divided \(H_{30}\) has quadratic normal form proportional to \(P(4P+qX^2/V)\), where \(P=q^{10}Dc,\ X=q^7x,\ V=q^{10}Dd\). Both roots are simple. They give \(Dc\) pole orders **\(7/5\) and \(9/5\)**. For each root I constructed rational jets over \(\mathbb Q(c,d)\), where \(c,d\) are independent and the residue derivation is \(\partial_d\). All thirteen complete normalized rows and the scaled slope vanish modulo \(q^6\). Both examples have \(h_F=-1\), the other profile coefficients zero and the same nonzero \(\beta\). The direct finite-jet check also permits real \(w_0=1\). **Exact finite-order certificates in both raw engines; interpretation of the frontier internally checked.** [Divided equation, proof and pole orders](stationary_split.md), [explicit jets and all-row check](conic_witness_lane.txt), [referee-engine check](conic_witness_review.txt).

3. **A nearby cone closes at this fixed profile.** For \(p=2,\ m=4/3,\ t=q^3,\ \beta=1\), the two normal roots recur. Recomputing the field on each gives a nonzero order-four coefficient in \(C_3\), namely \(-112cdX^2\) or \(700cdX^2/9\), with \(X=q^4x\). This excludes the stationary-\(c\) orientation at those orders. **Exact calculation in both engines; local deduction CLAIM.** [Proof](stationary_split.md), [lane trace](conic_near_lane.txt), [referee-engine trace](conic_near_review.txt).

## Scope of the stop

The reviewed starting frontier on \(h_F\ne0\) had three coarse nodes. The forced tie loses its affine alternative. Within the unforced node, one stationary orientation has at least two descendants at the tested layer, even with the profile, \(p,m,\bar X,\bar V\) and the independent position residues held fixed. This local increase is the specified stopping condition. The coarse addresses still consist of the unforced conic, the intermediate affine pair and the forced stationary-quadratic case. The calculation gives a lower bound on the number of conic descendants. A common obstruction at a higher order remains possible. [Counting and stopping convention](REVIEW.md).

The accepted surface argument at \(h_F\ne0\) uses polar-divisor invariance, X83's regular-prime exclusion, the complex one-slope result and the constant-curvature theorem. The global reduction to the threefold frontier still uses X75's CLAIM dimension bound and X78's threefold reductions. No graph grade was changed. [Reviewed dependencies](REVIEW.md).

## Limits and disposition

- The two conic certificates check finite jets. At \(m=7/5\) a trial evaluation at degree six used \(P\) determined only through degree five. Its displayed residual depends on the next displacement and gives no exclusion at that order. At \(m=4/3\) the order-four contradiction is within the determined precision. [Trial trace](conic_split_5.txt), [precision argument](stationary_split.md).
- A preliminary weighted elimination at \(p=2,m=1,\omega_F=4\) left a degree-17 eliminant for three low compatibility equations. The calculation omitted further tangency constraints and supplies no count of full configurations. [Exploratory calculation](conic_balanced_test.txt).
- All workstation runs finished. No cluster request was submitted or remains pending. The lane stopped on the conic split, before steps 3 and 4 of the continuation.

## Ideas left at the stop

- At \(p=2,m=7/5\), taking \(H_{30}\) through degree eight would determine \(P\) through degree six. Testing tangency on both roots would decide whether the first centre-square correction already excludes them. Estimated 15–45 minutes on one core within 3 GB for this fixed ray. A uniform argument across pole orders would require a separate valuation calculation.
- For the intermediate affine pair, retain the exact critical speed in the two normal rows and examine their rank drops on \(16UV=U+V-F\), including the stationary rate at \(m=1/2\). Estimated 2–4 workstation hours within 3 GB.
- For the stationary-quadratic forced tie, use its quadratic first integral to reduce the second normal equations to polynomial identities in the moving residue. Estimated 2–4 workstation hours within 3 GB. Both suggestions follow the continuation order beyond the stop.
