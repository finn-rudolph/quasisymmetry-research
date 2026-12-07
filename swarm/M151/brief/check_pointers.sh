#!/usr/bin/env bash
# Check that every path, graph id and line range named in swarm/M151/BRIEF.md exists.
# Usage (from the repository root): swarm/M151/brief/check_pointers.sh
set -uo pipefail
fail=0
for f in rules/LANE.md rules/COMMON.md PROBLEM_STATEMENT.md \
  statements/N_proof_nodes.md statements/N_proof_nodes.dictionary.md statements/invariant_curves_surfaces.md \
  rounds/R17/N_proof_map/proof_map.tex rounds/R17/N_proof_map/FOLLOWUPS.md \
  swarm/M146/attach/rows/README.md swarm/M146/attach/rows/field.txt swarm/M146/attach/rows/rows_chart.txt \
  swarm/M146/attach/rows/rows_jet.txt swarm/M150/attach/source_rows/README.md swarm/M150/attach/source_rows/C3.txt \
  swarm/M147/composition.tex swarm/M145/hierarchy.md swarm/X89/result.md swarm/X89/proof.md \
  swarm/M126/REVIEW.md swarm/X28/theorem.md swarm/M23/theorem.md swarm/M150/BRIEF.md swarm/M150/BRIEF_NOTES.md \
  refs/garren-boozer.pdf refs/near_axis_quasisymmetry.tex refs/quasisymmetry_mathematics.tex \
  swarm/X73/curvature_ends.md swarm/X75/arclength.md swarm/X75/alt1.md swarm/X75/alt2.md swarm/X75/orbit_closure.md \
  swarm/X84/slope_projection.md swarm/X84/algebraic_centre.md swarm/X83/wall.md swarm/X84/maximal.md \
  swarm/X78/bounded_speed_divisor.md swarm/X78/logarithmic_unbounded.md swarm/X78/stationary_wall.md \
  swarm/X78/wall_exceptional.md swarm/X78/regular_center.md swarm/X78/critical_axis_first.md swarm/X88/proof.md \
  swarm/.state/M151.cores; do
  [ -e "$f" ] && echo "ok    $f" || { echo "MISS  $f"; fail=1; }
done
for id in 2f15dd88 5d4db2d5 c398917b 58f63063 0e11e0c0 1acb4528 0d12eb98 a5f03b8f b400eeac 30ee138c; do
  [ -e "knowledge/graph/$id.md" ] && echo "ok    [$id]" || { echo "MISS  [$id]"; fail=1; }
done
[ -d swarm/M150/lane ] && echo "ok    swarm/M150/lane/" || echo "note  swarm/M150/lane/ not yet collected (M150's final turn)"
echo "cores: $(cat swarm/.state/M151.cores)"
show() { echo "--- $1 l. $2-$3: $(sed -n "$2p" "$1" | cut -c1-100)"; }
show rounds/R17/N_proof_map/proof_map.tex 235 235
show rounds/R17/N_proof_map/proof_map.tex 355 355
show rounds/R17/N_proof_map/proof_map.tex 429 429
show swarm/M126/REVIEW.md 311 311
show swarm/M126/REVIEW.md 399 399
show swarm/X75/orbit_closure.md 191 191
grep -n "References in" PROBLEM_STATEMENT.md | head -1
grep -n "First test" swarm/M150/BRIEF_NOTES.md | head -1
grep -n "section{2\|section{5\|section\*{2\|section\*{5\|subsection\|section" swarm/M147/composition.tex | head -12
exit $fail
