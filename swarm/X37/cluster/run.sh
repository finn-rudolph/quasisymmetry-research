# Last updated 2026-11-18 23:12 by X37
# From the repository root inside the orchestrator's cluster allocation.
set -eu
prime=$1
target=$2
case "$prime" in 65521|32009) ;; *) exit 64;; esac
case "$target" in
    nr2) form=ratio_h; stage=11; seconds=82800 ;;
    ni2_after_nr2) form=imag_h; stage=10; seconds=41400 ;;
    *) exit 64 ;;
esac
out="swarm/X37/runs/AX11R_p$prime"
file="$out/L${stage}_$target.ms"
generator="\"${PYTHON:-python3}\" swarm/X37/generate.py --line plane --level $stage --form $form --prime $prime --out $file"
bash qslib/cluster/gen_solve.sh -g "$generator" -t "$seconds" -j "${SLURM_CPUS_PER_TASK:-32}" \
    -m 2000 -G g2 -l 2 -o "$out" -- "$file"
