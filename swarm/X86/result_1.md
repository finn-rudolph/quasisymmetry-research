# X86. The intermediate affine pair at \(p=1,\ h_F\ne0\)

**Every locus in X84 review 3, questions 1 and 2, is excluded under the hypotheses written there.** This covers every equal-rate valuation and both the ordinary and singular finite-forcing charts with \(K_0=0\). Each conclusion is an internally checked **CLAIM** backed by exact arithmetic. It awaits independent review. Seventeen paired transcripts agree byte for byte. [Archive check](archive_check.txt) [Statement of the questions](../X84/REVIEW_3.md)

**Scope for (T).** X84's written argument forcing \(K_0=0\) from \(F_0\ne0\) uses the ordinary \(W_{30},W_{31}\) graph. Review 3 stipulates \(K_0=0\) throughout question 2. The implication on the singular finite-forcing charts requires separate justification before these results can close the entire coarse node without that hypothesis. The open part of the first normal factor is covered here for arbitrary \(K_0\). The first-order calculation at \(U=0\), \(h\ne0,-1\), also forces \(K_0(3h+1)=0\). [X84's original scope](../X84/intermediate.md) [General first-factor argument](finite.md) [Zero-velocity forcing test](zero_rate_first.txt)

| Locus | Result and evidence |
| --- | --- |
| 1(a). Equal rates, \(0<m<1/2\), all profiles | A uniform acceleration bound leaves only \(m=1/3,\ K_0\ne0,\ \overline{tx^3}=-1/(8K_0)\). A divided radial derivative fixes \(\overline{z^2/T}=-5/64\). After eliminating \(W_{30}\) and subtracting a multiple of \(W_{31}\), the ninth-order \(H_{41}\) coefficient is \(8Z^3(c+d)/(5cd)\), a unit. **CLAIM**, with exact matching coefficients from both raw tables. [Proof](lower.md) |
| 1(b), 1(c). Equal rates at and above \(m=1/2\) | On the static \(W_{30}\) graph \(W_{31}\) is a unit times \(z(z-kU)^2\), which also divides the regular radial row. This excludes nonzero \(K_0\) on the requested interval. An exact static differential identity removes every pure displacement from the short radial derivative. Its known term \(-64Az^2/3\) excludes the last double direction at \(K_0=0\). **CLAIM**, using X84's earlier bounded and simple-direction exclusions. [Proof and the two raw checks](equal.md) |
| 2(b), 2(c). A zero velocity or either normal factor at finite forcing | Both zero-velocity orientations fail a three-column transverse test on their degree-ten rate polynomials. On \(3hr-h-r-1=0\), the open part fails a cubic test, the intersections fail quadratic tests, and the exceptional fibre fails a transverse determinant on a degree-eight polynomial. On \(4hr+h+r=0\), two position evaluations exhaust the rational parameter curve. The origin \(r=h=0\) gives three incompatible scalar profile equations after changing both normal rows. **CLAIM**, with exact quotient, gcd and unit-ideal checks. [Proof and certificates](finite.md) |
| 2(a). Ordinary finite forcing | Transporting three position-scalar cubic equations tests the fourth order for all remaining profiles. Off the profile minor, the exact resultant bound has squarefree degree 35. Every factor fails the guarded test. On the minor itself the degree-30 rate field leaves one free profile coordinate, and the transported radial equation gives a unit gcd in that coordinate. **CLAIM**, with matching computations on both raw inputs. [Proof and certificates](ordinary.md) |

### Structure

At this evidence level, the listed frontier has no lifted descendant. The lower equal-rate tie, the repeated static root, the exceptional rates and the two finite-forcing rate curves have each been tested beyond the order that produced them. The generic-position threefold reduction, the dimension bound and the surface inputs retain their earlier grades. [Earlier input grades](../X84/REVIEW_3.md)

Two structural observations are directly checked. The static equal-rate graph retains a repeated factor along the entire exponential family. At finite forcing the highest position degree contains only the three profile combinations \(o,\eta,\chi\) in all seven equations used for the transverse tests. The accompanying **heuristic** is that looking for position-scalar combinations before taking a further derivative may simplify other generic-position calculations. [Static identity](static_moments_review.txt) [Spatial degree check](spatial_review.txt) [Scalar angular rows](ordinary_scalars_review.txt)

### Reproduction

All commands start in the repository root. Replace `review` with `lane` for the second raw input. The linked proofs give the graph variables and the source of the lower-layer identities. These commands reproduce the decisive parts using the archived exact angular bases.

| Test | Command after `swarm/sw run X86` |
| --- | --- |
| Equal-rate static division and identity | `swarm/X86/static_equal.py review` and `swarm/X86/static_moments.py review` |
| Uniform lower bound and tie | `swarm/X86/lower_bound.py review`, `swarm/X86/short_symbols.py review`, `swarm/X86/tie_next.py review 10` |
| Zero rates and second factor | `swarm/X86/level4.py review U0`, with `V0` and `second` for the other charts |
| First-factor exceptional fibre | `swarm/X86/first_exceptional.py review` and `swarm/X86/blowup4.py review first_exceptional_lex.txt` |
| Second-factor origin | `swarm/X86/origin_chart.py review` |
| Ordinary profile minor | `swarm/X86/minor_rur.py review 0` and `swarm/X86/minor_field.py review minor_rur_r.txt` |
| Ordinary complement | `swarm/X86/ordinary_reduce.py review 2 3 witness 0` |

The nonzero residue \(1248\) in the last test certifies a characteristic-zero resultant. The exact rate polynomial and the surviving monic degree-eleven polynomial define the specialization on which that determinant is evaluated. [Number-field witness](ordinary_witness.txt)

### Failed approaches and remaining work

- The original weighted expansion at \(m=1/3\) hit the 900-second limit. The completed calculation truncates each product at the required weight. The first attempt at reflecting the zero-velocity calculation reused the first orientation's profiles and failed the cubic check. Direct angular elimination in the reflected chart supplied its own profile values.
- Differentiating the raw rows alone recovered no static normal pivot at the two exceptional first-factor rates or at the second-factor origin. The divided and rescaled graphs in the proof supplied the needed pivots. The three lower rows \(H_{31},H_{32},H_{33}\) added zero ordinary cubic coefficients in these inputs. [Static pivot audit](extra_pivots_review.txt) [Lower-row calculation](extra_angular_review.txt)
- I stopped the direct rational Gröbner computation on the ordinary rate plane, the rectangular resultant-bound system, and the dense Euclidean computation in the degree-30 number field. Their transcripts are marked incomplete. The separating representation and determinant witness gave the exact tests in the proof.
- **No local run is outstanding and no cluster request is pending.** All decisive tests fit the assigned workstation lane.
- An independent referee could first rederive the ninth-order tie coefficient, the origin's three profile equations and the ordinary scalar-transport formula from the physical field. I estimate 2–4 hours and 3 GB on the workstation. To address the scope of unrestricted singular finite forcing, a separate lane could retain \(\kappa=K_0/(4-o)\) in the radial and divided radial normals, beginning with the intersection \(U=0,\ h=-1/3\) and the second normal factor. I estimate a further 2–4 hours for those charts.
