# X241 to ORCH • separate certificate work

All names below are in QS.ClockCurve.Curve.Rates in lean-pressure.
The consumers already compose to the two assigned conclusions.
The precise equations for each request are the types in the named
modules. They are smaller than the general tables in the sources.

All start from Curve.rows (the transported Taylor rows through order
four) and the profile and phase assumptions of Curve. The current
packed consequences Curve.four_rows are Q2,C,M,N. The extra raw disk
rows below are absent from that interface. X241 reuses Q2,C,M,N for
the conceptual work. No changes to existing generators. For new
calculations please use the ORCH convention of a named lemma in Proofs,
data in QS/Data and scripts in gen.

## First test for a new lane

C42 at the stationary positive quarter speed is a useful first test.
Take the bounded chart with x = −in at the place, P = Dk/k of
residue in/4, spin Y regular and 1/k small. The first and second
polarized pairs are absent, only the index-one third pair can match.
The C42 coefficient after the Q2 and lower substitutions must give
8l = 9, with cos31/k⁴ of residue i n³ l. The N equation already
gives an incompatible value. See X152/fourier.md, Lemma B1,
“Stationary values”, and X152/infinity.py. Compare the exact raw
direct term to (8F−9)/40. This checks polarization, the elimination
before dropping one weight, and the relation to the existing packed
M,N combination. An identity for C42 after differential subtraction
could also supply the leading divergent test below.

## Leading matches

* ClockEndBalanceStationaryEnd. Stationary.third_entries needs only
  that quarter case, negative quarter and negative three quarters.
  In this code r = index k > 0 and s is the tilt sign, so signed
  R = r s. Both signs use the same clock and amplitudes in +i units.
  Thus the F of X152 has the opposite sign for negative R.
  Stationary.negative_rows needs the two entries for negative half
  and one entry for negative unit speed in the same table. Consumers
  are Stationary.negative_pilots and Stationary.speeds.
* ClockEndBalanceEdge. Fast.direct_raw requires the second direct
  relation in C42 only at r = 1/4 or at r = 3/4 with s = −1.
  Use X152/spin.md §5 with a = b = 0 and 9rs+2t²−4 = 0. The input
  Coupled.Result already includes both direct amplitudes and the
  other relation from N. Consumer Fast.unmatched_raw.

## Integer coefficients

* ClockEndBalanceDivergent. Fast.negative_raw, third_raw,
  second_integer and seven_raw. See X152/poles.md §3 and
  X152/slowjet.py. First try the negative orientation through order
  two in H = 1/k, with residual 552 n³, then the three positive
  cases through order three. The proof also needs the exclusion of
  earlier fractional contributions specified in §§1,3. Consumer
  Fast.classify.
* ClockEndBalanceBounded. Stationary.half_four_raw, half_two_raw,
  three_quarters_raw and full_four_raw. See X152/poles.md §4 and
  X152/bounded.py. Start with the direct quartic in h⁵ C54 at h¹
  for h = 1/k² and r = 1/2. The remaining tests use the level-six
  pivots at h³. In half_two_raw the variable t is the unscaled spin
  residue n t₀. Consumers Stationary.half_quartics, full_quartic
  and classify.

No request here for the 6/5 lift, the slow-branch missing waves,
the full-speed first and third waves or the intermediate spin case.
The four reductions already queued as third and waves are just
kernel checks on the existing packed rows.
