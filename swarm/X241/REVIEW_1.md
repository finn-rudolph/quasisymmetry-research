# X241 proof review · Statement 25

Reviewed `525ff90b7ba4c7865f3af3d81312b9d7cc945c00` against the [report](result.md), [handoff](certificates.md) and cluster records. Names below are relative to `QS.ClockCurve.Curve`.

**Accept as partial progress.** `EndPlace.three_fifths` is proved. The other two assigned proofs use nine new whole-body admissions. Each isolates a specific coefficient at specified speeds, has callers supplying its hypotheses and is smaller than the classification it serves. I found no mathematical GAP requiring a stronger hypothesis or a frozen change. **Statement 25 remains open.** The handoff supplies sufficient mathematical inputs, with one qualification about A below. The missing Taylor identifications, order bounds and polynomial certificates are substantial work.

## Evidence and dependencies

* Relative to `f0713c7` the pressure diff adds 138 `ClockEndBalance*` modules and changes [Local](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean#L67) only in imports, three proof bodies and commentary. The target signatures, callers, other local proofs, frozen files, witnesses and generators are unchanged. No new axiom declaration, unsafe proof or native decision procedure found. `git diff --check` passed on the pressure changes.
* `bff4d6b` and the reviewed revision have identical `lean-pressure` trees (`6bb505db4e071c3767f7eaf68c45bdb9038c9938`). I read the combined build log and `64e2e17:rounds/R24/cluster_out/X241_local/axioms_33272051.txt`. Job 33272051 built `QS.Proofs.ClockCurveExclusionLocal` successfully, 7849 jobs. All eight lines match [verification.txt](verification.txt). `EndPlace.three_fifths`, `EndPlace.Y_over_k`, `Rates.Coupled.Data.opposite`, `Rates.Band.leadingN` and `IntegerJet.Ready.riccati` have only `propext`, `Classical.choice` and `Quot.sound`. `EndPlace.bounded_parameters`, `EndPlace.divergent_rates` and `EndPlace.local_type` also have `sorryAx`.
* I checked the earlier cluster records for the six kernel reductions of existing N data. Jobs 33142566 (stationary growth and leading), 33138839 (full and coupled), 33141842 (reverse) and 33144357 (inner) passed with permitted axioms. The failed stationary attempt 33138838 was resolved by reducing \(i^2\) on both sides of the packed comparison in `dd89b11`. The quota stop 33139890 supplied no evidence. I used the successful records for all large tests.
* My cached `swarm/sw lean-pressure X241 lake build QS.Lib.ClockEndBalanceFifth QS.Lib.ClockEndBalanceBounded QS.Lib.ClockEndBalanceDivergent` passed, 7717 jobs, nine admission warnings. I checked axioms through `lake env lean --stdin` for `Fraction.fifth`, the projection, growth, sign and mode estimates, coupled result and opposite case, slow finish, leading profile, stationary second and reverse equations, all three precision proofs, and the integer product, derivative and Riccati rules. All were clean. Where these lemmas take Boolean tests, Local supplies the checked proofs.
* I traced constants carrying `sorryAx` through the two smaller roots to the direct users. `EndPlace.stationary_parameters` reaches **A, B, C1–C4**. `EndPlace.divergent_table` reaches **A, D1–D3**. In particular `Rates.Stationary.speeds` uses A and B, and `Rates.Fast.direct_raw` uses A alone. The six other open ordinary-place lemmas starting at `finite_zero` are separate. ORCH retains the combined pre-merge check. I ran no package audit or comparator.

Targeted graph evidence from job 33272051

`Lean: QS.ClockCurve.Curve.EndPlace.three_fifths, commit bff4d6b41b6e7dd86fd264829b4c44f36c1b7e03, check passed`

## Proof and certificate methods

[Projection](../../lean-pressure/QS/Lib/ClockEndBalanceProjection.lean) separates a nonzero scale from higher errors plus the image of \(D-\lambda\) on the curve field. By `log_near` an unequal rate preserves the input order, while an equal rate raises it. Neither gives the chosen leading term. The linear extension to ambient series uses the derivative identity only on the curve field. At \(e^2\), the cross term is the product of the two first residues after division by \(e\). This requires no multiplicative projection on arbitrary series. The \(1/k\) rate differs from \(-6in/5\) and its speed correction has order at least \(1+3/5\). Intermediate orders therefore need no separate exclusion.

I checked the tilt and phase inputs, the scaled monomial guards and the [packed tests](../../lean-pressure/QS/Lib/ClockEndBalanceFifthCode.lean) against [their application](../../lean-pressure/QS/Lib/ClockEndBalanceFifthRows.lean). They retain the oscillator slots, use `four_rows` and discharge the comparisons by `decide +kernel`. With \(A=b/(5t)\ne0\), Q and C give \(2U-5V=375A^2,\ 4U=-705A^2\). The M bracket after Q vanishes is \(923000A^2-4284U+11610V=-11200A^2\), hence the stated \(-12\cdot224n^2A^2\) after scaling. Using \(e_k=e-6Ae^2\) adds \(30A^2,36A^2\) to \(U,V\), recovering 255 and −585 in [X151](../X151/spin.md). The unused profile hypothesis `hc` is harmless.

The pole bounds give both tilt choices independently of `hs`. I checked the use of the growing clock on both signs, residue-to-support conversion, the coupled \(N-12insM\) cancellation including the negative unit case, the intermediate-speed exclusions and the separation of the slow \(r=2/3,\ t^2=-1\) case from D2. The large reductions supply leading equations only.

[IntegerJet](../../lean-pressure/QS/Lib/ClockEndBalanceInteger.lean) uses \(L(Pxk^{mj})/P_0\) with \(P=Dk/k,\ P_0=inr\). Killing derivatives at scale one gives the exact \(-mj\) rule for \(D/P\). Two errors strictly above half the requested order multiply out of range. `Ready` supplies axial jets and the saturation power \(4/m\). For bounded spin \(h=k^{-2}\), \(T=Y-nh\), the rules stop at **two**. To reach three, prove the free-jet constant cancellation and extract a common \(h\) as in [bounded.py](../X152/bounded.py) `precision`. For divergent spin \(H=k^{-1}\), \(HT=Y/k-nH^3\), the rules go through three. The two oscillator drafts outside Lean are unnecessary for the checked roots. `IntegerWaves` has no completed check.

## Nine open lemmas

I reviewed all nine signatures and uses. I also ran exact rational polynomial checks via `swarm/sw run X241` using the X152 recurrences and the R22 Cartesian disk calculation. The formulas below are **certificate targets**. Lean still needs the actual row identifications and reductions. Write \(r=\operatorname{ord}k/\operatorname{ord}z>0\), \(s=\pm1\), signed speed \(sr\). The growing sine is \(-i\) times the cosine on both signs.

### A and B · [StationaryEnd](../../lean-pressure/QS/Lib/ClockEndBalanceStationaryEnd.lean#L55)

**A, `Rates.third_projection_raw`.** At signed speeds \(1/4,-1/4,-3/4\) the needed equation is \((1-3s)l+9(s-1)m=0\). `Stationary.third_entries` and `Fast.direct_raw` supply the two alternatives, absence of the second pair and the normalized cosine limits.

**Qualification for bounded −3/4.** A zero first residue permits a present first pair. Its cosine divided by \(k^2\) can have order \(H^{2/3}\). Setting that pair to zero in an order-\(H\) calculation would lose control of the remainder. Keep it through the bounded subtractions, then use its zero residue. This works without changing A.

I rebuilt degree four with [Disk](../../rounds/R22/strategy/review/rows.py), [free jets](../X152/check.py) and [differential_subtraction](../X152/powers.py). With the second pair absent, weights \(1,-1,2,4\) on \(k,k^{-1}\), first and cubic pairs bound adjusted \(Q_3,C_{32},C_{42},C_{43}\) by \(2,2,4,4\). Bars below mean their top residues. Set
\[
 U=(\bar Q_3+6n\bar C_{32})/(12n^2),\qquad V=(\bar Q_3-2n\bar C_{32})/(4n^2).
\]
After the \(Q_2\) substitution \(b_{20}=b_{02}+sr-1/2+is b_{11}+(r-s-1)a/3\), I obtained for both signs with \(a=0\), and at negative half with arbitrary \(a\),
\[
 (\bar C_{42}-3is\bar C_{43})/n^3
 =((1-3s)l+9(s-1)m)/5+2(1-4r^2)V/5-3a .
\]
At positive quarter speed \(m=0\). I get \(\bar C_{42}/n^3=(8l-9)/40-9U/20-7V/20\), confirming the handoff's first test when the lower rows vanish.

For divergent A both lower pairs are absent. In [edge.py](../X152/edge.py) I checked `e.setup(free=True)`, `G,(a,b)=e.frozen()` and zero remainder of `e.red(a-3*e.J*b)` modulo `G`. This leaves precisely the cubic increments. The spin divisions are polynomial identities before evaluation.

**B, `Rates.Stationary.negative_half_raw`.** At \(s=-1,r=1/2\) I also get
\(\bar C_{42}/n^3=(7a-36)/10+(l-9m)/5-2V-18U/5\).
Growth excludes the second pair and gives \(l=m=0\). Thus \(7a=36\) without dividing by \(a\). `negative_pilots` combines it with \(37a=36\) from `reverse_eq`. No negative stationary \(Q_4\) calculation is needed.

### C1–C4 · [Bounded](../../lean-pressure/QS/Lib/ClockEndBalanceBounded.lean#L68)

These are under `Rates.Stationary`. The included `f`, signatures and `Calm` estimates reach `classify`, `half_quartics` and `full_quartic`. Scale degree \(m\) by \(h^m\) and denote the resulting coefficient of order \(j\) by \([j]\). Put
\[
 A=[3]C_{52},\quad Z=[3]C_{54},\quad X=n[3]Q_4,\quad
 Y_*=n^2[3]C_{42},\quad W=in^2[3]C_{43}.
\]

**Shorter shared calculation.** I verified the writer's \(Q_5\) pivots and \(2C_{52}-3iC_{53}\) value. All four conclusions can instead use just **\(C_{52},C_{54}\) at degree five**. The following identities need only the \([2]C_{32}\) solve for \(b_{02}\) after the given signatures and Riccati recursion. They avoid the other sequential lower pivots.

* **C1, `half_four_raw`.** At half speed `NoEarly` still permits \((3,1)\). Keeping its arbitrary amplitude, the order-one contribution with \((4,4)\) removed is zero. The increment \((-b_{42}+2b_{44})/3\) contributes \(-2iv/3\) for \(v=\lim\cos_{44}/k^8\). This excludes \((4,4)\).
* **C2, `half_two_raw`.** With that pair absent, \(\cos_{42}/k^4\to in^3v\), \(d=12tn+8nI_2+1\), I get
  \[
  A+(X+Y_*)/6+W/4=n^3d/12,\qquad
  A+6Z-(X+Y_*)/6+W/2=n^3(1/6-2v).
  \]
  Thus \(d=0\) and \(v=1/12=d/15+1/12\), exactly the two requested conclusions.
* **C3, `three_quarters_raw`.** With no first or second pair and \(m=1/72\) for the third cosine, I get
  \[
  A+6Z-17X/48+9Y_*/16-5W/16=5n^3/96.
  \]
  Combine **before** projecting. The quartic increment of \(C_{52}+6C_{54}\) is exactly \(-2b_{42}\), so even an arbitrary \((4,4)\) drops out and \(h^5b_{42}\) has order at least \(11/3\). This justifies the omitted quartic inputs in this calculation.
* **C4, `full_four_raw`.** At unit speed \(t=0\), first and \((3,3)\) absent, keep the second pair with the supplied `J.Good`. Then \(A-3Z=-6n^3v\) for \(\cos_{44}/k^4\to in^3v\). This test needs no degree-four pivot.

To reproduce, use `r = bounded.Case(R)` in [X152](../X152/bounded.py) at rational \(R=1/2,3/4,1\). Before `r.run()` set `c30 = c12 + R² − 4R/3 + 1/2` and `c21 = 0` in `r.p`. Extract with `r.coeff(row,H=j)`. Substitute respectively
\(b_{02}=nI_2-pp/2+1/2,\ -n^2t_0-nI_2-pp/2+1/4,\ F-pp/2\)
from \([2]C_{32}\). Reduce the displayed differences with `r.red`, including \(i^2=-1\). Here \(t=nt_0\), `U` is \(v\), and `F` is free in the half and unit computations. The resonant tilt coefficients \(s_2\) at half and \(s_1\) at unit remain free. For the Lean transfer, check the \(h^2\) factors for normalized second and cubic inputs. At three quarters and unit the unmatched \(h^2\cos_{31}\) starts at orders \(4/3,3/2\), respectively, too late after this factor.

### D1–D3 · [Divergent](../../lean-pressure/QS/Lib/ClockEndBalanceDivergent.lean#L30)

The included `Rates.Fast` data give \(t\ne0\) and leading equations. `Fast.classify` supplies the positive sign, absent lower modes and `Indicial` precision specified in each lemma. Now \([j]\) uses \(H^{2m-2}\) on degree \(m\). I obtained the following values using [shifted disk variables](../X152/review/disk.py) and [Slow](../X152/slowjet.py).

| Lemma under `Rates.Fast` | \(r,t^2\) | \(\Delta,C_0\) | Matching cosine | \([3]C_{42}/(tn^2)\) |
|---|---|---|---|---|
| D1 `third_raw` | \(3/4,-11/8\) | \(5/2,277/32\) | \(\cos_{33}/k^4\to 5in^3/96\) | \(93/320\) |
| D2 `second_integer` | \(2/3,-1/6\) | \(1/9,83/648\) | \(\cos_{22}/k^3\to 5in^2t/18\) | \(31/162\) |
| D3 `seven_raw` | \(7/16,1/32\) | \(5/128,1849/16384\) | none | \(10395/16384\) |

* Use `leading_profile` and reality for \(\Delta,B\). D1's \(m=5/96\) follows from `Coupled.Data.result` with `Coupled.verified`, `positive_waves` and \(-45/4+216m=0\). Import the verification below Local to avoid a cycle. D2 has \(3b=t(t^2+1)\) and explicit second-mode precision. For \(r<3/4\), `Coupled.Result.three` and `forbidden` exclude \((3,3)\). In all three raw calculations \((3,1)\) enters only by the cubic increment, at order at least \(6-1/r\ge26/7>3\). Its separate integer recursion can be skipped.
* For a matched growing component \(y\propto z^j/k^l\), \(lr=j\) gives \(Dy=-l(P-P_0)y\). Use `log_near` on the residue error and again after subtracting the linear term using `Ready.speed`. This supplies the remaining matched precision, especially D1. Returning terms are higher. This argument and its use on the actual inputs still need Lean proofs.
* I generated \(Q_2,C_{32},Q_3,C_{42},C_{43}\) with free shifted jets, then used `Slow.pull` with \(x=-n\sigma,\ p=P+x,\ HY=HT+nH^3\). Advance the scaled Y derivatives by \(D+P\). Leaving \(c_{30},c_{21}\) free, the [lower pivots](../X152/slowjet.txt) give \([2]Q_3=12n^2(C_0-iC_{21}-q)\) with \(q\) the listed \(C_0\). Thus the profiles follow before setting \(C_{21}=0\). I reproduced the final column, including D3's first pivots \(-123n^2/64,-5n^2/192\).
* **Common shorter test.** I separately checked that the same final column results on replacing \([3]C_{42}\) by
  \[
  [3]\big(C_{42}-3iC_{43}\big)
  -\frac{1-r^2}{10}n\big([3]Q_3-2n[3]C_{32}\big).
  \]
  Solve \([1]Q_2\) for \(p_1\), \([2]C_{32}\) for \(t_1\), and in D2 also \([2]Q_2\) for \(p_2\), then use the cubic profile above. D2 needs the resonant third Riccati constraint to solve \(t_2\) (pivot \(1/2\)), leaving \(s_3\) free. No third-order disk pivot is needed in this combination. The scaling belongs to **each row separately**.

## Shared work still to certify

Start with **one raw \(C_{42}\) identification** for A, B, D1–D3 and the C2/C3 route above. [Curve.rows](../../lean-pressure/QS/Lib/ClockCurveExclusionCurve.lean#L28) gives all ten Taylor equations at the same center. Existing identifications cover \(3Q_2,24C_{32},12Q_3,360C_{43}\). Use the active pilot zeros, and transfer [cubic and quartic increments](../../lean-pressure/QS/Defs/PressureRows.lean#L48) from `QS.PressureRows.proof.2 u.d u.J u.hr` by neighborhood congruence. With `column_trial` and `cf_column`, \(5C_{42}=2[u^2v^2]P_v-3[uv^3]P_u\) before the final free solve. \(Q_4\) keeps that solve. Follow `Curve.fourth_input` for corrected torsion. A Taylor Riccati identity alone gives no interval identity.

Share \(Q_4,C_{52},C_{54}\) where needed and the order guards for both charts. [vars4](../../lean-pressure/QS/Lib/PressureQuarticVars.lean) adds slots 39–43 beyond the pilot, including cubic sines and seventh jets. Check indices, exponent carries and any further differentiated slots. Degree five needs cubic mode rates if differentiated. None of these new certificates is supplied by the six large checks.

Two links to other lanes are worth preserving.

* X220's `spin_fine` concerns the [particular calculation](../X151/spin.md#local-restrictions) at the opposite speed convention. At \(r_{\rm X151}=-7/16\), changing from \(H\) to \(z=tH/n\) and scaling the fourth row by \(z^6\) multiplies the third coefficient by \((t/n)^3\). D3 then gives \(10395/(16777216n)\), exactly the X151 obstruction. This checks the normalization. Transferring a proof still requires accounting for the profiles and modes in each setting.
* X242's [ordinary mixed calculations](../X152/mixed.md#1-the-ordinary-pole-tests) also use the \(C_{42},Q_4\) inputs and their differential subtractions. Share the raw identities before specializing. The ordinary scales and phase bounds differ.
