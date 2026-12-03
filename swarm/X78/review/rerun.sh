#!/usr/bin/env bash
# Referee rerun of X78's reproduction commands. Output: review/rerun/<tag>.out, timing in review/rerun/TIMES.txt
cd /home/d92/Code/mhd
OUT=swarm/X78/review/rerun
run() { # tag transcript script args...
  local tag=$1 ref=$2; shift 2
  local t0=$(date +%s)
  SW_TIMEOUT=${TMO:-1800} SW_MEM_GB=3 swarm/sw run X78 "$@" > $OUT/$tag.out 2> $OUT/$tag.err
  local rc=$? t1=$(date +%s)
  local cmp=nodiff
  if [ -n "$ref" ] && [ -f swarm/X78/$ref ]; then
    if diff -q <(grep -v 'peak\|elapsed\| s;\|seconds\|time' swarm/X78/$ref) <(grep -v 'peak\|elapsed\| s;\|seconds\|time' $OUT/$tag.out) >/dev/null; then cmp=SAME; else cmp=DIFF; fi
  fi
  echo "$tag rc=$rc $((t1-t0))s $cmp :: $*" >> $OUT/TIMES.txt
}
run cyl "proj6_cylinder.txt" swarm/X78/proj6_cylinder.py
run cylfaces "proj6_cylinder_faces.txt" swarm/X78/proj6_cylinder_faces.py
run cylrem "proj6_cylinder_remaining.txt" swarm/X78/proj6_cylinder_faces.py --remaining --depth 3
run stat "proj6_stationary.txt" swarm/X78/proj6_stationary.py
run active "proj6_active.txt" swarm/X78/proj6_active.py
run onepos "proj6_one_position.txt" swarm/X78/proj6_one_position.py
run onecert "proj6_one_certificate.txt" swarm/X78/proj6_one_certificate.py
run regcheck "regular_check.txt" swarm/X78/regular_check.py
run regseries "regular_series.txt" swarm/X78/regular_series.py
run speedc "speed_corner.txt" swarm/X78/speed_corner.py
run blogs1 "bounded_logs_1.txt" swarm/X78/bounded_logs.py 1 3
run blogs2 "bounded_logs_2.txt" swarm/X78/bounded_logs.py 2 2
run blogsA "bounded_logs_affine.txt" swarm/X78/bounded_logs.py 2 1 --affine-zero
run logfaces "logarithmic_faces.txt" swarm/X78/logarithmic_faces.py
run sqwall "square_wall.txt" swarm/X78/square_wall.py
run cone44 "irregular_cone.txt" swarm/X78/irregular_cone.py --mu 4 --lam 4
run axial "irregular_axial.txt" swarm/X78/irregular_axial.py
run fastax "irregular_fast_axial.txt" swarm/X78/irregular_fast_axial.py
run fastpl "irregular_fast_plane.txt" swarm/X78/irregular_fast_plane.py
run wall1 "irregular_wall_one.txt" swarm/X78/irregular_wall_one.py
run halff "irregular_half_faces.txt" swarm/X78/irregular_half_faces.py
run corner "irregular_corner.txt" swarm/X78/irregular_corner.py
run ties "irregular_ties_checked.txt" swarm/X78/irregular_tie_deriv.py --low-only --max-e 17
run critid "critical_ideal.txt" swarm/X78/critical_ideal.py
run critid6 "critical_level6.txt" swarm/X78/critical_ideal.py --six
run critsec "critical_second.txt" swarm/X78/critical_second.py
run critdbl "critical_double.txt" swarm/X78/critical_double.py
run conorm "proj6_conormal_axis.txt" swarm/X78/proj6_conormal.py
run syz65537 "proj6_linear_65537.txt" swarm/X78/proj6_linear_syz.py --maxdeg 8 --gcap 1 --prime 65537
run syz65521 "proj6_linear_65521.txt" swarm/X78/proj6_linear_syz.py --maxdeg 8 --gcap 1 --prime 65521
run cone147 "irregular_thin.txt" swarm/X78/irregular_cone.py --mu 1 --lam 47
run wlow "irregular_rays_low.txt" swarm/X78/irregular_weight.py --all 3 12
run whigh "irregular_rays_high.txt" swarm/X78/irregular_weight.py --all 13 23
echo ALLDONE >> $OUT/TIMES.txt
