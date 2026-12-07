#!/bin/bash
# M152 referee: own row perturbations of cert/curve_ii_full.json (each must FAIL); weights of (R2) kept
CHK=$1; CERT=$2
for m in "R0_Xi:a^2" "R5_H22:c^3*d^3" "D_e:a^3" "R2_W21:u^7" "R7_H40:omF*a^10" "A:u^2*omG*dl" "R6_H31:hF*c^2*d^2*a^2"; do
  out=$(python "$CHK" --mutate-row "$m" "$CERT" 2>&1 | grep -E "^(PASS|FAIL|INCOMPLETE)" | head -1 | cut -c1-230)
  echo "$m -> $out"
done
