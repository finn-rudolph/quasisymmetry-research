# Last updated 2026-11-18 22:43 by X37
# From the repository root. Each generator and solver uses the lane runner.
set -eu
lane=swarm/X37
case "${1:-recorded}" in
  recorded)
    swarm/sw run X37 "$lane/report.py"
    swarm/sw run X37 "$lane/report.py" --checks
    swarm/sw run X37 "$lane/report.py" --archive
    ;;
  exact)
    # Compare a fresh export with the archived coefficients before invoking the separate CAS.
    SW_TIMEOUT=120 swarm/sw run X37 "$lane/resultants.py" --export "$lane/runs/replayed.raw.json" > "$lane/runs/diag_s9_resultants.txt"
    cmp "$lane/runs/replayed.raw.json" "$lane/stage9_equations.json"
    SW_TIMEOUT=130 swarm/sw run X37 "$lane/verify_resultants.py" > "$lane/runs/diag_s9_singular.txt"
    ;;
  benchmarks)
    for series in diag-chart g6-chart m27-g6 m27-diag append stage11 drop large chart_h ratio_h; do
      bash "$lane/campaign.sh" "$series"
    done
    bash "$lane/paired.sh" common
    bash "$lane/check_diagonal.sh" 9 append
    bash "$lane/check_diagonal.sh" 10 r2only
    for series in diag-stage11 dilation m27-saturation reconstruct; do bash "$lane/extras.sh" "$series"; done
    for series in g6h11 diag11b g6r11; do bash "$lane/followup.sh" "$series"; done
    bash "$lane/extend.sh" chart_h
    bash "$lane/extend.sh" ratio_h
    bash "$lane/paired.sh" unappended
    bash "$lane/paired.sh" independent
    SW_TIMEOUT=100 swarm/sw run X37 "$lane/check_sat.py" > "$lane/runs/toy_saturation.txt"
    swarm/sw run X37 "$lane/capture.py"
    ;;
  *) echo "Use recorded, exact, or benchmarks." >&2; exit 2 ;;
esac
