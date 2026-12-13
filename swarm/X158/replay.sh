#!/usr/bin/env bash
# Run in the repository root. Keep generated files out of the evidence.
set -eu
export SW_MEM_GB=2 SW_THREADS=1 PYTHONDONTWRITEBYTECODE=1
root=swarm/X158
case "${1:-}" in
  bounded)
    list=(first first_n first_fast first_cert first_graph first_chart first_d
      first_infinity first_clock shift_rate shift shift_full shift_p0 shift_v
      shift_angle shift_limits shift_pole shift_cancel shift_euler shift_scale
      shift_linear shift_audit fast_audit angle_audit)
    ;;
  cubic)
    list=(brief/transport check_mixed secondary audit logarithmic conic_cert
      curl_check survivor point_check closure)
    ;;
  *)
    echo "Use bash $root/replay.sh bounded or bash $root/replay.sh cubic"
    exit 3
    ;;
esac
out=$root/scratch/replay/$1
mkdir -p "$out/brief"
for name in "${list[@]}"; do
  echo "Running $name"
  args=()
  if [[ "$name" == brief/transport ]]; then args=(--compare); fi
  if ! swarm/sw run X158 "$root/$name.py" "${args[@]}" >"$out/$name.txt" 2>&1; then
    echo "Unfinished run of $name. See $out/$name.txt."
    exit 3
  fi
done
swarm/sw run X158 "$root/replay.py" "$1" "${list[@]}"
