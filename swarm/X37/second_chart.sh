# Last updated 2026-11-18 22:05 by X37
# Small exact attempts on the second chart only.
set -eu
lane=swarm/X37
runs=$lane/runs
case "$1" in
  added9)    name=diag_added9; set -- --level 9 --parity ;;
  added10)   name=diag_added10; set -- --level 10 --parity ;;
  free10)    name=diag_free10; set -- --level 10 --free-nr3 --parity ;;
  free9)     name=diag_free9; set -- --level 9 --free-nr3 --parity ;;
  *) exit 2 ;;
esac
/usr/bin/time -f 'whole certificate run %e s; peak %M KiB' env SW_TIMEOUT=155 swarm/sw run X37 "$lane/lift.py" --name "$name" --seconds 110 "$@" > "$runs/${name}_lift.txt" 2>&1
if [ -f "$runs/$name.certificate.json.xz" ]; then
  SW_TIMEOUT=55 swarm/sw run X37 "$lane/lift.py" --name "$name" --verify > "$runs/${name}_verify.txt" 2>&1
fi
