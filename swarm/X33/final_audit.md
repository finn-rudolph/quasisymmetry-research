# X33 final logical and scope audit

Audited `theorem.md`, `second_transfer_theorem.md`,
`direct_transfer_theorem.md`, the supporting `structure.md`, and the
mission. No new Python/CAS job was run for this audit. The direct-transfer
code and theorem were authored by this audit subagent earlier in the
lane; the review here is a fresh logical check, not a claim of a separate
external referee. Existing exact artifacts were read.

## Verdict

No mathematical blocker was found in the fixed-seed rank theorem, the
pressure-tail gauges, or the complete two-branch **reduction**. There is
still no decision of either full stage-ten branch. A complete L=0
stage-ten polynomial export has now been obtained locally modulo 32003
and 32009, reduced to 23 low variables and 27 equations;
the full off-L export is still unfinished. Structural existence of a
small presentation, a completed export and a solver decision are distinct.
The exact pressure fourth-transfer result also strengthens the off-L
presentation to 24 variables and 26 equations, as audited below.

The requested wording correction has been made in `theorem.md`
Section 2: it now states “the ideal of six-by-six minors is precisely
(L)” and explains that all seven-by-seven minors vanish. The
displayed eight-by-seven matrix has rank at most six, so its literal
seven-by-seven maximal minors all vanish. The detailed theorem already
uses the correct six-column quotient and has no underlying rank error.

A second clarification is advisable: the polynomial models preserve
the extension/existence locus and reconstruct the forgotten finite-tail
coordinates. They are not asserted to be isomorphic to the full stage-ten
jet variety; 24 terminal free coordinates are omitted and the two later
pressure tails are fixed by gauge.

## Checks of the mathematical claims

1. **Rank and scalar divisor.** The direct matrices have a constant nonzero
   pressure kernel everywhere, two constant independent kernels after
   `a=4b+42`, a six-minor `c_n L` with `c_n!=0`, and a five-minor that is a
   nonzero rational constant on L=0. These prove the pointwise ranks six
   and five, including all exceptional values on L=0; no generic-rank or
   rational-pivot continuity assumption remains. The saved kernel vectors
   use coordinates 5 and 2 to certify constant independence. The
   210 exact rational affine-basis comparisons are sufficient polynomial
   identity checks because the high-order weight bound leaves coefficient
   weight at most two, and the third-jet chart is affine in its nine
   parameters. The statement is restricted to n=6,7,8.

2. **Fixed-seed scalar expression.** Rechecked directly from the displayed
   quadratic B_z and fixed B1:

   ```
   |B1|^2=18x^2+22xy-10xz+9y^2+9z^2,
   grad G0=(2a-22,8b+64,4b+32), grad P0=(2,2,1),
   B0.(grad P0 cross grad G0)=172+16b-4a,
   G0^2=4.
   ```

   Therefore `G0^2-B0.(grad P0 cross grad G0)=4(a-4b-42)=4L`.
   The coefficients depend on this particular normalized second jet.
   No universal geometric second-transfer identity is inferred.

3. **Constant-pivot lift and degree.** The first-transfer ranks
   5,6,7,8,9 leave 1,4,8,13,19 compatibility rows, totalling 45.
   Omitting J9 and K10 removes 7+17 terminal free coordinates. The
   resulting variables are 9+8+7 low coordinates and 7+7+7 higher
   junk coordinates, totalling 45. The adjusted weights 1,2,3,4,5,6
   give maximum final weight seven. In particular the last 21
   coordinates enter jointly affinely. The stated degree-seven bound
   is an upper bound, not a measured full-export degree or term count.

4. **Pressure gauges.** The n=7 and n=8 universal tails have leading
   profile changes `delta c6=14`, `delta c7=16`, with the latter leaving
   c6 unchanged. The affine high block makes these exact translations
   of nonempty stage-ten fibers over the low jet. Zeroing the two raw
   profile coefficients removes two coordinates, giving 43 variables
   and 45 equations, with 24 low and 19 higher affine coordinates.
   The gauges do not impose a condition on the low jet, W, or X24's
   low-jet minor. They are justified only through stage ten here;
   carrying them to stage eleven would require a new argument. The
   theorem files correctly state this limitation.

5. **Off-L count.** Three second-transfer blocks of rank six remove
   18 coordinates and 18 equations, using determinant denominators
   that are nonzero constants times L. This gives 25 jet parameters
   and 27 rational equations on LW!=0. The remaining parameters are
   the 24 low coordinates and one level-six pressure-tail coordinate.
   The operations are triangular by level, so solving an earlier block
   does not change the later leading junk coefficient matrix. The
   justification for removing this last coordinate came from the later
   pressure fourth-transfer calculation: see the update below.
   With separate L and W inverse variables, the polynomial presentation
   has 27 variables and 29 equations before any further simplification.

6. **L=0 count.** Adding L=0 and solving `a=4b+42` gives 42 parameters
   and 45 equations. The three rank-five blocks have constant nonzero
   minors throughout this branch, so 15 further eliminations give
   27 parameters and 30 polynomial equations. The parameters divide
   as 23 low, two level-six survivors, one level-seven survivor after
   gauge, and one level-eight survivor after gauge. Here
   `W=-16b-120`; its one inverse coordinate gives 28 variables and
   31 equations. This explains the apparent 27-versus-28 ambiguity.
   Counts remain presentation counts even if L was already implied
   by earlier equations on a component: after substitution some
   equations may be zero or redundant, but none need be discarded to
   validate the count. No independence or dimension conclusion follows.

7. **Guard completeness.** The split L=0 versus L!=0 covers every W!=0
   jet over the fixed second jet. L=0 cannot be discarded because it
   meets W!=0, and the exact rational Z7 control shows that earlier
   compatibility does not remove it. The division-free larger lift
   retains all high-matrix rank strata, so omitting X24's Delta guard
   is mathematically justified for this stronger existence problem.
   The later fourth-transfer theorem proves that every off-L point
   belongs to some finite-type minor chart; it does not establish
   nonvanishing of the particular saved Delta. On L=0 no corresponding
   finite-type conclusion has yet been proved.

## Update: exact fourth transfer and terminal fiber

The independent source/result audit is `pressure_fourth_audit.md`,
Sections 6--8. All thirteen saved numerator polynomials were checked
again by exact integer arithmetic against the claimed constant vector
times the saved determinant. The first ratio is exactly 15360. This
globally eliminates the n=6 pressure coordinate on L!=0, with no extra
guard, giving **26 rational equations in 24 effective variables**.
The remaining denominators are powers of L; W is the physical guard.
Separate L,W inverse variables give 26 variables and 28 equations.

The same exact result and the already certified n=7,8 ranks prove
rank(M)=769, rank(A_tail)=676 and zero level-six kernel projection at
every fixed-seed Z5 point with L!=0. Thus the union of full-variable-base
finite-type minor charts covers this entire slice branch. This neither
asserts existence nor permits differentiation while artificially fixing
the second jet. The number 15360 refers to the normalized q6=x6 source
and the specified quotient basis; the invariant assertion is the
nowhere-zero one-dimensional fourth-transfer map.

On L=0, the extra n=8 second-transfer kernel survives to the terminal
stage and can be forgotten after the pressure gauge. This reduces the
earlier retained presentation from 27 variables to at most 26 active
effective variables, still with 30 equations. The proof is Section 6.1
of `direct_transfer_theorem.md`; the modular completed export agrees.
Use the n=8 pressure vector normalized by q8=x8 when writing its
profile derivative as 16, since an arbitrary saved junk basis may
rescale that vector. These changes supersede the earlier counts where
explicitly indicated; no dimension or full-branch decision follows.

The separate exact L=0 computation now strengthens that branch once
more: `pressure_on_divisor_theorem.md` proves **29 polynomial equations
in 25 effective variables**, or 30 equations in 26 variables with the
W inverse. Its constant pressure coefficient is 138240/17 after the
rank-five M8 quotient. All fourteen saved numerator/minor ratios were
independently checked by exact integer multiplication. The additional
level-seven mode stays on the right-hand side, so this is a valid
affine elimination even though it gives no finite-type theorem on L=0.
The remaining coordinates are 23 low plus one extra direction each
at levels six and seven. This supersedes the preceding L=0 count.

## Final update: all higher affine variables eliminated on L=0

`extra_third_on_divisor_audit.md` records the source audit and independent
coefficient checks of the strengthened n6/n7 certificates. Six full
sparse-polynomial identities were verified again by exact integer
arithmetic, including the simultaneous pressure/extra diagonal matrix
diag(-9600,53760). The result strengthens L=0 to **27 polynomial
equations in 23 effective low variables**, with only the W guard.
The full and tail ranks are exactly 768 and 675 on this slice, the
kernel dimension is 27, and its level-six projection is zero.
No ambient finite-type assertion follows on L=0.

The final modular postprocessor is also sound: it verifies a constant
row combination with variable coefficient one, drops a row whose
combination multiplier is nonzero, and checks the solved combination
vanishes after substitution. Replacing that row is an invertible
constant row operation, so the remaining equations after substitution
preserve the original extension problem. Both full modular low cores
at 32003 and 32009 have been exported with 23 variables, 27 equations,
maximum degree 13; completed export remains distinct from a solver
decision. This supersedes the earlier intermediate L=0 sizes.

## Evidence and mission limits

The rational Z7 control on a=42,b=0 is a finite-jet existence statement,
verified by exact residual identities. It is compatible with a modular
stage-ten obstruction for the same prescribed third jet; the orders and
coefficient fields differ.

The two stage-ten third-jet slice exclusions are reported only over the
algebraic closures of the two finite fields. A unit ideal at two primes
does not prove emptiness over Q. The two failed rational lifts produce
no characteristic-zero exclusion. `slice_theorem.md` remains conditional
and must not be listed as an achieved exclusion theorem.

The central mission objective—deciding the entire fixed-second-jet
stage-ten core—remains open. The proved branch reduction, exact operator
certificates, validated restricted exports, and executable cluster
generators are concrete progress, but should not be described as solving
that objective. A bounded run ending after stage nine is a partial
artifact, even when its checked pivot ranks establish that a stage-ten
reduction exists abstractly. Any final result should distinguish:

- exact-Q structural proofs and polynomial identity checks;
- exact finite-field computations on the two specified third-jet slices;
- unsuccessful local export/solver attempts;
- cluster jobs prepared or requested, with their actual status;
- full stage-ten decisions and characteristic-zero exclusions still open.

No finite jet here establishes a formal solution, a local field, or
compact nested flux tori. No claim should extend to other second jets,
to vanishing C0 or G0, or to the resonance/zero-pressure-gradient strata.

## Terminal reconstruction release: source-level review

The proposed performance change is mathematically safe under the precise
guard `final and level==10 and skip_jet_export`, placed only after all
terminal compatibility polynomials have been added to the equation list.
At that point replacing the reconstruction array X by an empty list
avoids substitutions into data that no remaining decision step needs.

Reviewed consumers: ordinary constant elimination and polynomial row-span
reduction use the equations and merely update X as a side effect;
localized second-transfer elimination computes derivatives, determinants,
adjugates and substitutions from the equation list; W and chart_map are
retained separately; pressure gauges read X only at stages eight and
nine; and the guarded export explicitly skips reconstruction files.
Compression may drop now-unused generators, but retains every generator
in the equations, guards, and low-chart map. Hence this release changes
neither the final equations nor their zero set.

The object is thereafter terminal: it cannot be reused for residual
evaluation, complete-jet reconstruction, or a stage-eleven extension.
That is already consistent with the guarded final/export-only path.
A single small-slice before/after polynomial comparison is an appropriate
implementation check. No heavy run or such comparison was performed by
this audit subagent.
