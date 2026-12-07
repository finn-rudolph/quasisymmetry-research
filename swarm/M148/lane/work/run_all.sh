#!/bin/sh
# Runs every script that result.md relies on or cites as a cross-check; output goes to out/NAME.out.
# Usage:  cd work && sh run_all.sh        (about 15 s; dir_de.sing must run before dir_de2.sing)
mkdir -p out
for f in check_field fam_a fam_bc check_s0 check_ode check_lemma5 dir_de check_tinf dir_tan_Bk dir_tan_B0 dir_Y0 dir_de2 dir_tan \
         dir_tan_gen dir_tan_deg check_misc check_branch check_branch_c check_branch2 \
         check_point check_point_dir2 check_point2 check_point3 check_point4 check_point5 dir_Y0b; do
  Singular -q < $f.sing > out/$f.out 2>&1
  echo "$f: $(wc -l < out/$f.out) lines, $(grep -c 'FAIL\|NOT' out/$f.out) lines containing FAIL/NOT"
done
