#!/usr/bin/env bash
# From lean/ in the canonical build, using successful X118 artifacts.
# Target the public rows outside the four M152/M155 series allocations.
set -eu
modules=()
while IFS=$'\t' read -r name rest; do
    case "$name" in
        basename|statement|name|'') continue ;;
        M152CurveIi*SeriesR[0-7]*Accept|M155Alt1R[12]FiniteSeriesR[3-7]*Accept|M155Alt1R2SqrtFiniteW0[pm]1SeriesR[0-7]*Accept|M155Alt1R2SqrtFiniteW0[pm]1SeriesW11Accept|M155Alt1R2SqrtFiniteW2ne1SeriesR[0-7]*Accept|M155Alt1R43SqrtFiniteSeriesR[1-7]*Accept) continue ;;
    esac
    if [[ -f "QS/Proofs/${name}.lean" ]]; then modules+=("QS.Proofs.${name}"); fi
done < ../swarm/X118/statement_changes.tsv
(( ${#modules[@]} >= 180 && ${#modules[@]} <= 200 ))
LEAN_NUM_THREADS=8 /usr/bin/time -v lake build "${modules[@]}"
