# X155 • Rotation continues through every regular purely poloidal join

**Yes to the [brief](BRIEF.md). CLAIM, complete written proof, internally checked and awaiting independent review.** If the primitive angular generator agrees with a fixed rotation on an actual regular shell, it agrees with that same rotation throughout the regular filling. This preserves both $B$ and the given leaves. The new transition result allows arbitrary zeros of $A=B\cdot K$, including flat zeros, intervals and accumulation. It allows constant pressure locally and a transported current defect on rational plateaus.

**Consequence for Question 1, conditional on this proof.** [X154's accepted circular-axis theorem](../X154/REVIEW.md) gives an actual rotational core neighborhood in every Hessian rank whenever the magnetic axis is a Euclidean circle. Applying the preceding result to any regular shell in that neighborhood gives global rotation. Thus the remaining geometric issue for Question 1 with pressure would be to force a circular axis.

**Stronger sufficient condition, also CLAIM.** Under angular QS throughout the region it suffices that **one** regular torus and its scalar strength $|B|$ be invariant under all rotations about a fixed line. In the $A=0$ case on a torus of revolution even one point with $B\cdot R=0$ suffices. In particular this holds if the primitive $K$ circles are homologous up to sign to the rotation circles. These statements keep the surrounding QS hypothesis of Question 1.

## Proof map and evidence

| Result | Evidence and file |
|---|---|
| Flat agreement of $K-R$ along a single regular $A=0$ leaf forces actual agreement on a collar, from either side | CLAIM, [continuation.md §§1–4](continuation.md), with the next two lemmas |
| The rotational strain system with defect has a polynomial differential consequence of degree at most 21 in physical azimuthal differentiation | CLAIM, [determinant.md (12)–(21)](determinant.md) |
| The top coefficient has a nonzero finite-order derivative at every joining point. Some flux coefficient of order at most ten is nonzero on a dense open part of the joining meridian | CLAIM, [geometry.md (22)–(24)](geometry.md) |
| Global continuation on the connected regular interval | CLAIM, [continuation.md §5](continuation.md#5-consequence-for-question-1), combining the preceding result with the accepted [Q5 §5c](../../rounds/R22/strategy/REVIEW.md#L122) |
| One-leaf sufficient condition, including recovery of the angular speed and all transverse jets on a meridional torus | CLAIM, [one_leaf.md](one_leaf.md), separate from the requested open-shell proof |
| Free row identities and single-leaf coefficients | Exact internal checks, [check_rows.py](check_rows.py) / [output](check_rows.txt) and [check_leaf.py](check_leaf.py) / [output](check_leaf.txt) |
| Full polynomial from diagonal metric coordinates at six local controls | Exact internal checks, [check_det.py](check_det.py) / [output](check_det.txt). Two Taylor caps agree for every coefficient. See [checks.md](checks.md) for commands and scope |

The prior inputs are the [angular equations](../../rounds/R22/strategy/strategy.tex#L55), [magnetic-time analyticity](../../rounds/R22/strategy/strategy.tex#L622) checked in [Q5 §5d](../../rounds/R22/strategy/REVIEW.md#L129), and for the separate nonzero-pairing steps [S6's normalized estimate](../../rounds/R22/strategy/strategy.tex#L553). The $A=0$ proof uses no rank or shear hypotheses from a core analysis.

## Mechanism

Average the primitive in the physical azimuth of the proposed rotation and rebuild a rotational field from this average and the actual pairing law. The angular equations control the coefficient errors by the departure $v=K-R$ and its derivatives. Since the strain equations already act on $v$, the residuals are quadratic. Smooth interpolation keeps them smaller than the departure even after any fixed number of differentiations.

For each bounded nonzero frequency, the integral of $T(Xu)$ and a separate transport integral control the possible cancellation between the defect $h$ and $A Xu$, where $u$ is the rotation component of $v$. Periodicity of the actual action controls the zero mode. For all high frequencies together, close an eight-variable system under differentiation along the meridian and take the determinant of a constraint and its seven derivatives. The leading coefficient is a product of two four-row determinants. One uses shear and magnetic pitch, the other a periodic meromorphic curvature ratio. Force balance, inflection geometry and closure of the simple plane curve preclude infinite-order degeneration. A finite difference over a distance equal to a small power of $\sup|v|$ moves off possible zeros of the frequency polynomial. Interpolating back and summing the Fourier coefficients forces $v=0$.

**Structural reading, heuristic.** The degeneracy of a single radial equation at zero pairing appears to reflect the freedom in an angular speed and its radial derivatives. The extra equations from meridional transport, together with periodicity of both directions, remove that freedom here. The small displacement estimate may also be useful at other smooth transitions where a determinant vanishes to finite order.

## Limits, failures and next work

* The [pilot](brief/pilot.md) loses $1/|A|$ in a guarded fourth-derivative estimate. For a zero of order greater than one its Grönwall factor can exceed what smooth flatness controls. Its other estimate grows with the individual Fourier frequency on an exactly poloidal reference. Neither bound alone justifies nonlinear continuation. The present proof uses a different determinant and retains the full pairing law.
* Requiring the leading coefficient, or even the whole angular polynomial, to be nonzero on the joining leaf would be unsafe. On the shear control the degree-21 term returns at transverse order four. On the local constant-ratio control the entire polynomial vanishes at the point and the degree-21 term returns at order two. The latter is local nonperiodic strength data. These tests concern the determinant only. An early test-script assertion counted a zero monomial as a high term and was corrected before the final checks.
* No unfinished workstation runs and no cluster requests. The proof and checks have no independent referee grade yet.
* The result does not force the existence of a rotational leaf, nor show every axis is circular. A general noncircular-axis obstruction is still needed for Question 1.
* The most valuable next step is independent re-derivation, especially the choice of differentiated defect variables in (14)–(15), the degree count after (17), the curvature-ratio exception in (23)–(24), and the two low-mode integrals. Allow 2–3 hours with pencil and paper, plus one core and at most 2 GB for exact controls. For the extra single-leaf claim allow another 30–60 minutes for the order-one terms and the extension by zero.
* A direction left open is whether a surface of revolution alone suffices with a non-longitudinal $K$ and nonzero Clairaut integral. The meridian argument in [one_leaf.md §1](one_leaf.md#1-meridional-flow-at-zero-pairing) uses a zero of that integral. I would first combine the first normal strain equations with the return angle of nonmeridional geodesics and the homology of the orthogonal circles. Allow a few hours by hand with small symbolic checks.
