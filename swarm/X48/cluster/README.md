Last updated 2026-11-27 09:44 by X48

# X48 cluster requests

## Z2LINE

Priority 1 for deciding the next I105 calculation. Run the same generic line in two weights. The selected normal minor is (Delta), with its parameter factors and the true rank divisor inverted. This line measures the projection of the second-order zero locus on that open. The graph and its first-order deformation are exact over (mathbb Z_{(65521)}) on the open. (Z_2) is empty on the entire fibre at ((h,s)=(3,7)); one fixed fibre does not decide the projection. The full plane run locally was unfinished and all three generic-line controls were unfinished. The open can be described without the auxiliary minor factors by an adapted chart, but that version adds three normal-correction unknowns. Here the three-column Cramer elimination gives seven explicit coefficients in only three jet variables. This probe comes before a plane request.

| variant | local wall seconds | largest matrix | disposition |
|---|---:|---:|---|
| (x^2), guard (1) | 52.3 | 2,620,481 x 2,789,557 | signal 11 at measured 1.54 GB |
| (x^2), guard (4) | 75.7 | 554,874 x 665,101 | signal 11 at measured 2.11 GB |
| (x^2), guard (16) | 85.0 | 47,860 x 56,204 | timeout at measured 1.74 GB |

The two symbolic parameters are (ph,ps) in the plane source and both have weight 1. Restrict to
((h,s)=(62912,57139)+(1281,12968)t) in characteristic 65521. The retained parameter (t) has weight 1, the three jet weights are 2, and the five guard weights are all 4 or all 16. Request 16 cores, 80 GB, 2 hours for weight 4 and 16 cores, 64 GB, 2 hours for weight 16. Prefer the latter first. Calibration in `../i105_z2_calibration.txt`. The smaller matrix for weight 16 does not rank completion times.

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
