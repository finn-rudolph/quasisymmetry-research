Last updated 2026-11-27 12:36 by X48

# X48 cluster requests

## Z2LINE

Priority 1 for deciding the next I105 calculation. Run the same generic line in two weights. The selected normal minor is $\Delta$, with its parameter factors and the true rank divisor inverted. This line measures the projection of the second-order zero locus on that open. The graph and its first-order deformation are exact over $\mathbb Z_{(65521)}$ on the open. $Z_2$ is empty on the entire fibre at $(h,s)=(3,7)$. The local full plane run and all three local line controls were unfinished. The adapted chart covers the open without the auxiliary minor factors and uses three more unknowns for normal corrections. The three-column Cramer elimination gives seven explicit coefficients in just three jet variables. This probe comes before a plane request.

| variant | local wall seconds | largest matrix | disposition |
|---|---:|---:|---|
| (x^2), guard (1) | 52.3 | 2,620,481 x 2,789,557 | signal 11 at measured 1.54 GB |
| (x^2), guard (4) | 75.7 | 554,874 x 665,101 | signal 11 at measured 2.11 GB |
| (x^2), guard (16) | 85.0 | 47,860 x 56,204 | timeout at measured 1.74 GB |

The two symbolic parameters are (ph,ps) in the plane source and both have weight 1. Restrict to
$(h,s)=(62912,57139)+(1281,12968)t$ in characteristic 65521. The retained parameter $t$ has weight 1, the three jet weights are 2, and the five guard weights are all 4 or all 16. Request 16 cores, 80 GB, 2 hours for weight 4 and 16 cores, 64 GB, 2 hours for weight 16. Prefer the latter first. Calibration in `../i105_z2_calibration.txt`.

Use project Python from the repository root. The setup may reuse the matching X45 rational-row cache. Run it once for the pair. The first-order and normalized second-order generators need one core and well under 8 GB, with about five minutes of local wall time. The target hashes are in `z2line_hashes.txt`.

```bash
set -eu
mkdir -p swarm/X45/scratch swarm/X48/scratch ../out/X48/Z2LINE
test -s swarm/X45/scratch/rowsQ.pkl || python swarm/X45/rows_q.py
python swarm/X48/prior/i105_first_order.py --orders -2
python swarm/X48/i105_exact.py
python swarm/X48/i105_order2.py --normalized --order2
python swarm/X48/i105_geometry.py order2 --generate --weight 2 --guard-weight 4
python swarm/X48/cluster/z2line.py swarm/X48/scratch/i105_order2_locus_plane_x2_g4.ms ../out/X48/Z2LINE
```

Run the two variants as separate jobs, with the weight corresponding to the allocation.

```bash
gw=16 # Set to 4 for the other job.
qslib/cluster/gen_solve.sh -j 16 -t 6900 -G g1 -l 44 -m 300 -- "../out/X48/Z2LINE/Z2LINE_g${gw}.ms"
```

Return input hash, build and peak memory, answer, F4 tail and time. A unit excludes the entire selected-minor open on this line at 65521, suggesting that any remaining principal-open obstruction projects into a proper exceptional subset missed by this line. It does not exclude other parameter values or the loci where the chosen determinant vanishes. If the probabilistic run finishes with a non-unit, confirm it in an exact run, preferably on weight 16 using the same memory. A genuine non-unit gives a fibre to study. Report its dimension and, if feasible, eliminate to the line parameter before choosing a third-order chart. An unfinished run leaves the line unanswered. Generic (F), (R) and the vertical sheets are recorded in theorem.md and strata.md.

## Z2PLANE

Priority 1 for the principal I105 open. This is the seven projected quadratic coefficients on the entire unit-hs plane, with the selected minor Delta inverted. The exact first-order vector and finite determinant projection eliminate all 26 normal coordinates. The remaining polynomial variables are three graph coordinates and the two parameters. The principal open uses five guard inverses of low degree. The alternative full-rank presentation removes the selected-minor restriction at the cost of three extra linear variables. The fixed fibre at (3,7) and the generic line tested in Z2LINE are unit. Job 30708312 finished the line in 65 s and 1.8 GB, with a 75,943 by 87,785 largest matrix, using g16 and pair cap 300. This makes the selected-minor plane practical to try. A single line can miss exceptional parameters. The line answers only that restriction.

Use one 16-core, 128 GiB, 6-hour allocation at g16. This is a provisional price since the growth in matrix size between line and plane is unmeasured. The plane parameters h,s have weight 1, all three graph coordinates have weight 2, and all five guard inverses have weight 16. The calibration table for weights 1/4/16 is above under Z2LINE. The cluster g16 decision provides a successful control at the actual mode and pair cap. The g4 plane is held because it already ran to the local wall and the g4 line twin was cancelled at higher memory. No second full plane before the first answer.

From the repository root, reuse the matching X48 setup cache from Z2LINE when available. Otherwise run that setup through the command ending in i105_geometry.py before the following. The input SHA-256 is 3375bbcf81a2bfd1f53fe90fac6d8a8e3427e5b1e274b83620940afa1c9d8f91.

~~~bash
set -eu
mkdir -p ../out/X48/Z2PLANE
python -m qslib.msolve reweight swarm/X48/scratch/i105_order2_locus_plane_x2_g4.ms ../out/X48/Z2PLANE/Z2PLANE_g16.ms --guards 16
(cd ../out/X48/Z2PLANE && printf '%s  %s\n' 3375bbcf81a2bfd1f53fe90fac6d8a8e3427e5b1e274b83620940afa1c9d8f91 Z2PLANE_g16.ms | sha256sum -c -)
qslib/cluster/gen_solve.sh -j 16 -t 20500 -G g1 -l 44 -m 300 -- ../out/X48/Z2PLANE/Z2PLANE_g16.ms
~~~

A unit excludes every F residue in the selected-minor open by the exact order-one identity and the order-two valuation argument. It leaves the auxiliary pivot walls and the actual rank divisor. A probabilistic non-unit needs exact confirmation. Then measure its projection to h,s before raising the order. Timeout, RSS stop and solver crashes leave the plane unanswered. Return build, input hash, elapsed and CPU times, peak memory and final F4 matrix statistics.

## Z2A1

Priority 2, independent of Z2PLANE. Test the whole $A_1=0$ wall under the $hsR$ guard. These points are outside Z2PLANE's selected minor open. The unit coefficient $-3h$ solves for $e_{3,1}$ in $A_1$, leaving only $e_{5,1},e_{6,4},h,s$. Augmented minors eliminate the three second-order linear corrections. The two-triple system had 36 geometric points on the generic line. A verified finite-algebra check found rank 3 for the normal columns and rank 4 after adding the quadratic coefficient at every one of the five orbits. The extra minor of reduced row indices (0,1,5,6) is nonzero on all five. Add this necessary minor on the plane. The test retains every true compatibility point and removes the measured projection artefacts. The unreduced lifted line and the previous local plane attempts were unfinished. See i105_A1_line_exact.txt and i105_A1_finite.txt.

Calibration of the augmented input on $(h,s)=(62912,57139)+(1281,12968)t$, with pair cap 300, carries the following table. All variables have weight 1 except the inverse variables in the calibration.

| guard weight | result | wall seconds | peak GB | largest matrix |
|---:|---|---:|---:|---|
| 1 | unit | 0.4 | 0.04 | 25,721 by 30,460 |
| 4 | unit | 1.2 | 0.10 | 75,800 by 75,850 |
| 16 | unit | 2.0 | 0.16 | 37,770 by 37,820 |

Use one 16-core, 64 GiB, 3-hour allocation at guard weight 1. Both parameter weights, both remaining jet weights and both guard weights are 1. Line evidence favors the unweighted chart. The plane memory is unmeasured on the augmented input. A separate twin is held pending the first run. Return input hash, answer, timing, memory and terminal F4 data.

Use the X48 Z2LINE setup, through generation of i105_order2_wide.pkl (normalized order2), before the following commands from the repository root. The target SHA-256 is 09347276543adb38119d4c29675934d14f4b5bd01479e22caa5d700c2e448141.

~~~bash
set -eu
mkdir -p ../out/X48/Z2A1
python swarm/X48/i105_walls.py A1 --project 2 --rows 0 1 5 6 --guard-weight 4 --generate
python -m qslib.msolve reweight swarm/X48/scratch/i105_wall_A1_p2_m0156_g4.ms ../out/X48/Z2A1/Z2A1_g1.ms --guards 1
(cd ../out/X48/Z2A1 && printf '%s  %s\n' 09347276543adb38119d4c29675934d14f4b5bd01479e22caa5d700c2e448141 Z2A1_g1.ms | sha256sum -c -)
qslib/cluster/gen_solve.sh -j 16 -t 10200 -G g1 -l 44 -m 300 -- ../out/X48/Z2A1/Z2A1_g1.ms
~~~

A unit excludes the entire $A_1=0,\ R\ne0$ wall by the adapted order-two argument. A non-unit requires exact confirmation and may still come from omitted augmented rows. Use the same algebraic check or a projected basis before claiming a real compatibility point. An out-of-resource run leaves the wall unanswered.

Job 30711214 exceeded 64 GB after 276 seconds, at F4 degree 59 and a matrix of size 12,627,416 by 14,760,504. The wall has a smaller presentation below.

## Z2A1SQ

Priority 2. Test the same $A_1=0$, $hsR\ne0$ wall as Z2A1. In every one of the 14 projected equations and in the R guard, all monomials have the same parity of total degree in $(h,s,e_{5,1},e_{6,4})$. Substitute $s=hS$, $e_{5,1}=hB$, $e_{6,4}=hC$ and discard each common power of h. All remaining h exponents are even, so use $u=h^2$. The initial hs guard becomes the $uS$ guard. Every point on the quotient torus lifts over the residue closure by choosing a square root of u. The new polynomial degrees are 36–47, down from 53–64. The generator checks parity and that distinct monomials stay distinct. See i105_A1_structure.txt and i105_A1_square_gen.txt.

Use one 16-core, 96 GiB job for 3 h 15 at guard weight 16. The parameter weights for $u,S$ and the jet weights for $B,C$ are all 1. The line time favors g1, while g16 has about 45 times fewer matrix entries than g4 and almost 300 times fewer than g1. The old plane was memory-bound. The following generic line is in the quotient parameters, $(u,S)=(62912,57139)+(1281,12968)t$. See i105_A1_square_cal.txt for the command and build settings.

| guard weight | result | wall seconds | peak GB | largest matrix |
|---:|---|---:|---:|---|
| 1 | unit | 0.2 | 0.05 | 89,603 by 89,629 |
| 4 | unit | 0.3 | 0.04 | 35,277 by 35,306 |
| 16 | unit | 0.5 | 0.06 | 4,245 by 6,508 |

Reuse the Z2LINE setup through generation of i105_order2_wide.pkl (normalized order2). From the repository root, run the following.

~~~bash
set -eu
mkdir -p ../out/X48/Z2A1SQ
python swarm/X48/i105_walls.py A1 --project 2 --rows 0 1 5 6 --guard-weight 4 --generate --a1-square
python -m qslib.msolve reweight swarm/X48/scratch/i105_wall_A1_p2_m0156_square_g4.ms ../out/X48/Z2A1SQ/Z2A1SQ_g16.ms --guards 16
(cd ../out/X48/Z2A1SQ && printf '%s  %s\n' 70928b8ea14be13d9e8df0281395e42d8a94f9dd8098d9dc1dcdc35448e6465c Z2A1SQ_g16.ms | sha256sum -c -)
qslib/cluster/gen_solve.sh -j 16 -t 10200 -G g1 -l 44 -m 300 -- ../out/X48/Z2A1SQ/Z2A1SQ_g16.ms
~~~

A unit excludes every residue on the original wall. A non-unit needs exact confirmation. Lift any candidate from $u=h^2$ and check the full augmented matrix before drawing a compatibility conclusion. An unfinished run leaves the wall unanswered. Return the input hash, solver answer, memory, times and terminal F4 data.

## Z2A1ALG

Priority 2. Obtain the coefficients of the exact reduced basis of Z2A1SQ for a finite-algebra compatibility test. Job 30713663 confirmed the 148-element leading ideal at 65521 in 186 seconds and 10.2 GB. Its leading-monomial file is identical to the provisional file. The confirmed weighted length is 81,152 and the unweighted length is 317. The leading ideal gives the length, while the reduced coefficients are needed for normal forms of the omitted minors. See a1.md for the compatibility test, including the two pivots covering $L=0$.

Use the same g16 input, SHA-256 70928b8ea14be13d9e8df0281395e42d8a94f9dd8098d9dc1dcdc35448e6465c. Other variable weights are 1 as in Z2A1SQ, with the 1/4/16 line table there. Request 16 cores, 96 GiB and 50 minutes. The reduced-basis and output cost above the 186-second leading-ideal calculation is unmeasured. Preserve the output in scratch on the workstation after copying it and report the output SHA-256, basis size, timing, memory and F4 tail.

From the repository root reuse the exact input, or regenerate it as under Z2A1SQ. Use a distinct output filename so the previous g1 result remains available.

~~~bash
set -eu
mkdir -p ../out/X48/Z2A1ALG
cp ../out/X48/Z2A1SQ/Z2A1SQ_g16.ms ../out/X48/Z2A1ALG/Z2A1ALG_g16.ms
(cd ../out/X48/Z2A1ALG && printf '%s  %s\n' 70928b8ea14be13d9e8df0281395e42d8a94f9dd8098d9dc1dcdc35448e6465c Z2A1ALG_g16.ms | sha256sum -c -)
qslib/cluster/gen_solve.sh -j 16 -t 2700 -G g2 -l 2 -m 300 -- ../out/X48/Z2A1ALG/Z2A1ALG_g16.ms
~~~

On an exact reduced non-unit, contract the guard exponents by 16 and compare the leading ideal with 30713663. Reduce the alternate augmented minors in the resulting 317-dimensional algebra. An exact unit would conflict with the leading-ideal result and require an input and solver audit. An unfinished reduced-basis run leaves the support classification open. The smaller independent compatibility test on the curve $L=0$ would then be a candidate.

## K0QF

Priority 1. Test the last I105 locus, the off-$D=0$ rank-25 chart of $K_0$, in the finite projective direction of its binary quadratic pencil. The two affine substitutions solve for $e_{6,4}$ and $e_{5,1}$. Base derivatives of the exact normalized tangent give the two kernel entries, and differentiating the cached quadratic column twice gives the three binary coefficients with a common scale. Project modulo the two relative columns and the exact common linear row. Divide the omitted relative tangent entry from the projected minors, and descend the common sign. See rank.md for the proof and i105_k0_derivatives.py for the checked divisions. The infinity direction is already a unit, and the chosen generic line in the finite direction is unit at all three tested weights.

Use one 16-core, 96 GiB job, 3 h 15, with all four base and direction variables of weight 1 and the single guard of weight 16. The parameters are $u=h^2$ and $S=s/h$ (ph and ps), and the unknowns are $A=e_{3,1}/h$ and the direction ratio $t$ (e3_1 and e5_1). The original non-squarefree guarded plane ended with SIGSEGV at 2.02 GB after 42.3 s. The squarefree guard retains only the factors $u$, $S$ and the descended $D/h$. On the revised input, guard weight 16 gives the smallest line matrix at a comparable CPU time to 4. Use the memory advantage for the plane request.

The generic line is $(u,S)=(62912,57139)+(1281,12968)v$. Calibration settings and full log are in i105_K0Q_finite_finalcal.txt.

| Guard weight | Result | Wall seconds | CPU seconds | Largest matrix |
|---:|---|---:|---:|---|
| 1 | UNIT | 0.4 | 0.9 | 8,442 by 11,836 |
| 4 | UNIT | 0.2 | 0.5 | 5,206 by 5,260 |
| 16 | UNIT | 0.2 | 0.6 | 3,696 by 5,238 |

Reuse the X48 Z2LINE setup through generation of i105_order2_wide.pkl (normalized order2). From the repository root:

~~~bash
set -eu
mkdir -p ../out/X48/K0QF
python swarm/X48/i105_k0_derivatives.py offD --incidence finite --minors 3 --generate
python -m qslib.msolve reweight swarm/X48/scratch/i105_K0Q_offD_None_m3_g1_finite.ms ../out/X48/K0QF/K0QF_g16.ms --guards 16
(cd ../out/X48/K0QF && printf '%s  %s\n' 7998e3947a9da0a5005f1dc412240bf3bad197f1025e15617f18ae7a04a51e5c K0QF_g16.ms | sha256sum -c -)
qslib/cluster/gen_solve.sh -j 16 -t 10200 -G g1 -l 44 -m 300 -- ../out/X48/K0QF/K0QF_g16.ms
~~~

A unit excludes every finite projective pencil direction at 65521 on this chart. A probabilistic non-unit needs exact confirmation. A confirmed non-unit may still come from the selected projection, so return its leading ideal for dimension and the full basis if requested. An unfinished run leaves the finite direction unresolved. Return input hash, memory, times and terminal F4 data.
