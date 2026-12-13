#!/bin/bash
# Additional checks of historical parameter grid and ODE success on truncated intervals.
set -eu
export SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 SW_CORES=8-11
lane=swarm/M180
dir=$(mktemp -d "$lane/review/tmp.XXXXXX")
trap 'rm -f "$dir"/*.py "$dir"/*.out; rmdir "$dir"' EXIT
sed -e 's/m, k = 1.0, -0.5$/m, k = 1.0, -1.0/' \
    -e 's/^Ps = .*/Ps = np.r_[np.arange(-60., 0., 4.), np.linspace(-3., 0.4, 18)]/' \
    "$lane/checks/flat_mode_ff.py" >"$dir/grid.py"
start=$(date +%s%N)
code=0
swarm/sw run M180 "$dir/grid.py" >"$dir/grid.out" || code=$?
echo "Historical grid with current solver: $((($(date +%s%N)-start)/1000000)) ms, exit $code"
[[ $code = 1 ]]
diff -u "$lane/checks/flat_mode_ff_first.txt" "$dir/grid.out"
echo 'Grid and sign pattern reproduced.'
cat >"$dir/wrap.py" <<'PY'
from scipy.integrate import solve_ivp as original_ivp
def solve_ivp(fun, span, *args, **kwargs):
    sol = original_ivp(fun, span, *args, **kwargs)
    assert sol.success and sol.t[-1] == span[1]
    if sol.sol is not None:
        dense = sol.sol
        def checked(r):
            assert min(span) <= r <= max(span)
            return dense(r)
        sol.sol = checked
    return sol
PY
for name in flat_match harmonic2; do
    sed '/^from scipy.integrate import solve_ivp/r '"$dir/wrap.py" "$lane/checks/$name.py" >"$dir/$name.py"
    start=$(date +%s%N)
    swarm/sw run M180 "$dir/$name.py" >"$dir/$name.out"
    cmp "$lane/checks/$name.txt" "$dir/$name.out"
    echo "$name: $((($(date +%s%N)-start)/1000000)) ms, success, no extrapolation, identical output"
done
