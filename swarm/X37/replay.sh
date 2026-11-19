# Last updated 2026-11-18 23:19 by X37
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
    SW_TIMEOUT=140 swarm/sw run X37 "$lane/lift.py" --name hzero_s10_imag_Q --verify > "$lane/runs/hzero_s10_imag_Q_verify.txt"
    ;;
  benchmarks)
    for series in diag-chart g6-chart m27-g6 m27-diag append stage11 drop large chart_h ratio_h point0; do
      bash "$lane/campaign.sh" "$series"
    done
    bash "$lane/paired.sh" common
    bash "$lane/check_diagonal.sh" 9 append
    bash "$lane/check_diagonal.sh" 10 r2only
    for series in diag-stage11 dilation m27-saturation reconstruct; do bash "$lane/extras.sh" "$series"; done
    for series in g6h11 diag11b g6r11; do bash "$lane/followup.sh" "$series"; done
    bash "$lane/extend.sh" chart_h
    bash "$lane/extend.sh" ratio_h
    bash "$lane/followup.sh" slim11
    bash "$lane/followup.sh" slim
    bash "$lane/paired.sh" unappended
    bash "$lane/paired.sh" independent
    SW_TIMEOUT=100 swarm/sw run X37 "$lane/check_sat.py" > "$lane/runs/toy_saturation.txt"
    bash "$lane/rational.sh" first
    bash "$lane/rational.sh" conditional
    bash "$lane/followup.sh" g6second 65521
    if rg -q '"status": "unit"' "$lane/runs/g6_second_65521.probe.json"; then
        bash "$lane/followup.sh" g6second 32009
    fi
    bash "$lane/followup.sh" plane
    SW_TIMEOUT=240 swarm/sw run X37 "$lane/probe.py" "$lane/runs/plane_s11_ratio_h_65521.ms" > "$lane/runs/plane_s11_ratio_h_65521_probe.txt" 2>&1
    SW_TIMEOUT=260 swarm/sw run X37 "$lane/check_chart.py" --plane > "$lane/runs/plane_reconstruction.txt"
    /usr/bin/time -f 'generator wall %e s, peak %M KiB' env SW_TIMEOUT=320 swarm/sw run X37 "$lane/generate.py" --line plane --level 11 --form imag_h --out "$lane/runs/plane_s11_imag_h_65521.ms" > "$lane/runs/plane_s11_imag_h_65521_gen.txt" 2>&1
    bash "$lane/part_i.sh"
    for prime in 65521 32009; do bash "$lane/secondary.sh" point0 "$prime"; done
    bash "$lane/secondary.sh" g6 65521
    if rg -q '"status": "unit"' "$lane/runs/g6_s10_imag_65521.probe.json"; then
        bash "$lane/secondary.sh" g6 32009
    fi
    for line in plane hzero; do
        for prime in 65521 32009; do bash "$lane/secondary.sh" "$line" "$prime"; done
    done
    SW_TIMEOUT=200 swarm/sw run X37 "$lane/check_chart.py" --decided > "$lane/runs/decided_reconstruction.txt"
    SW_TIMEOUT=360 swarm/sw run X37 "$lane/independent.py" --h 1 --p 65521 --imag > "$lane/runs/independent_imag.txt"
    SW_TIMEOUT=300 swarm/sw run X37 "$lane/independent.py" --h 0 --g 13 --p 32009 --imag > "$lane/runs/independent_imag_hzero.txt"
    for check in second-hzero second-plane second-g6; do bash "$lane/rational.sh" "$check"; done
    swarm/sw run X37 "$lane/capture.py"
    ;;
  *) echo "Use recorded, exact, or benchmarks." >&2; exit 2 ;;
esac
