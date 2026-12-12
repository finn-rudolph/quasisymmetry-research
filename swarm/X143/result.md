# X143 · One transverse QS pressure surface

**Main CLAIM, internally checked, awaiting review.** For the given circular axis and first transverse coefficient, prescribe arbitrary harmonic data in sectors $|k|\le4$, at every transverse degree $N\ge2$. Fix any $R,M>0$ with $\sum_N R^N\|c_N\|_1\le M$ in the column convention of [calculation.md](calculation.md). There is an $s_*(R,M)>0$ such that exact Boozer QS on **one** nested pressure leaf $p=-2s^2$, $0<s<s_*$, forces all nonzero-sector data to vanish. The field itself is then axisymmetric on the analytic branch. Both signs of the requested two frequencies and arbitrary sector-zero controls are covered, even when the data and test pressure are chosen together. The radius bound is existential.

## Evidence and reading order

| File | Level | Content |
|---|---|---|
| [calculation.md](calculation.md) | exact arithmetic, internally checked | Physical test, conventions, reproduction commands and links to all coefficient outputs. Cartesian check of $f_9=i\epsilon s^2 e^{2i\alpha}/4+O(s^3)$. |
| [germs.md](germs.md) | CLAIM | Without a sector bound, for each fixed analytic germ of the prescribed leading type with negative definite quadratic pressure, an accumulating sequence of QS leaves forces axisymmetry. This also excludes an analytic QS shell in this class. |
| [analytic.md](analytic.md) | CLAIM | Uniform convergence on bounded analytic inputs in a fixed sector band, embedding near the axis and nonlinear trace remainder (A). |
| [one_radius.md](one_radius.md) | CLAIM | Uniform obstruction at a single sufficiently small radius for any fixed finite sector band with sufficiently small analytic norm and the harmonic gauge omitted. Includes a bound on the entire linear tail. |
| [band4.md](band4.md) | CLAIM | Main theorem. Replaces smallness by boundedness in the requested band. Uses §§1–5 and the interpolation estimate of the previous file. |

The exact tests use [laurent.py](laurent.py), [trace.py](trace.py), [ninth.py](ninth.py), [corner.py](corner.py). The four pressure runs all reach strength order ten and pressure order eleven, without an angular grid. The linear, mixed nonlinear and elliptic quadratic examples give 1,960, 764 and 3,962 nonzero coefficients of the first residual respectively, while both physical tests vanish in the axisymmetric control. The two nonlinear examples reach time frequencies $\pm38$ and $\pm56$. The code also checks force, volume, contour, density, winding and both phase identities. These computations test the formulas and do not certify the analytic estimates.

## What matters structurally

* Time frequency zero can change the pressure contour one degree before the direct strength term. The positive harmonic sign at time frequency $-2$ is a hidden first-order relabeling. The other second harmonic has a physical test after enforcing both phase equations. A first-order gauge at one degree can change subsequent inputs when prolonged.
* The fixed-field argument removes gauges only to each finite order. It needs no convergence of the normalizing relabelings. A first genuinely asymmetric jet forces a nonzero trace obstruction at that order or earlier.
* For an adjustable field the interior linearized equations separate into a harmonic vector plus controlled divergence and curl corrections. The high boundary modes on either sign have leading operator sending $e_l$ to $e_l+4rl\,e_{l+1}$. The positive commutator of the shift with its adjoint gives a $\sqrt r$ lower bound which absorbs the $O(r)$ errors. Analytic interpolation is only needed on a quadratic remainder. This avoids drawing conclusions from an ill-conditioned finite section or an inferred factorial divergence.
* The ordinary leading-row argument fails at the axisymmetric coefficient $c_{2,0,-}=1/4$ in sector $-4$. After eliminating the two time-second rows the label-zero, time-$-4$ compatibility coefficient is **3** at the critical control. The same row combined with the leading equation covers all bounded controls. Quadratic products of two sector-four perturbations go to sectors zero or $\pm8$, providing the extra small factor needed in the nonlinear estimate.

## Scope and further work

No symmetry-breaking kernel survives the first test in the stated range, so I did not start a second-radius continuation. No example for Question 2 was found. The results leave open isolated radii outside the small neighborhood, data losing a common analytic bound as the test radius shrinks, large higher-band data, unbounded input sectors, changed leading jets and other equilibria. The field-symmetry conclusion is local and extends on a connected analytic continuation. It does not constrain an arbitrary smooth continuation outside the analytic branch.

There are no unfinished runs or cluster requests. I recommend an independent proof audit first (one referee, 1–2 hours, workstation). Check the derivative count in (2), the sign of (13), the pressure order in (7) and the critical control in (19)–(22). For a further lane I would test $k=-6$ at the same critical control with its degree-two relabeling removed, and track quadratic returns from the other sectors (1–2 hours, exact Laurent arithmetic, 3 GB). For unbounded sectors, controlling $D^{-1}$ between boundary orders as $|k|$ grows is a separate unresolved estimate. A search for a finite-radius exception would need estimates on the background and the complementary modes at that radius.
