#!/usr/bin/env bash
# From lean/ in the allocated cluster worktree.
set -eu
full=(R0Xi R1W12 R2W21 R3H04 R4H13 R5H22 R6H31 R7H40)
hrows=(R3H04 R4H13 R5H22 R6H31 R7H40)
modules=()
append() {
    local chart=$1
    shift
    for row in "$@"; do modules+=("QS.Proofs.M155${chart}Series${row}Accept"); done
}
case "${1:?finite_rows, sqrt_plus or sqrt_minus}" in
    sqrt_plus) append Alt1R2SqrtFiniteW0p1 W11 "${full[@]}"; workers=16 ;;
    sqrt_minus) append Alt1R2SqrtFiniteW0m1 W11 "${full[@]}"; workers=16 ;;
    finite_rows)
        append Alt1R1Finite "${hrows[@]}"
        append Alt1R2Finite "${hrows[@]}"
        append Alt1R2SqrtFiniteW2ne1 "${full[@]}"
        append Alt1R43SqrtFinite "${full[@]:1}"
        workers=20 ;;
    *) exit 2 ;;
esac
git rev-parse --short HEAD
LEAN_NUM_THREADS=$workers /usr/bin/time -v lake build "${modules[@]}"
