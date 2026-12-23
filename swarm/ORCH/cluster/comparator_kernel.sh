#!/usr/bin/env bash
# Comparator, part 2 (orchestrator): one kernel on the exports of comparator_export.sh, one job per kernel (the user, 22 Dec).
#   bash swarm/ORCH/cluster/comparator_kernel.sh <export directory> match|paranoid|lean4lean|nanoda|con-leche|con-ron
# match: `lake comparator` on the exports: the proof's theorem is the challenge's statement, only the three permitted
# axioms, and Lean's own kernel. The others run the checker directly, as the comparator would, but without --silent, so
# that a rejection says why. Exit 0 only if the kernel accepts. No checkpoints: a preempted run starts again.
set -uo pipefail
dir=$(cd "$1" && pwd -P) kernel=$2 cores=${SLURM_CPUS_PER_TASK:-1}
(cd "$dir" && sha256sum --quiet -c SHA256SUMS) || exit 2
work=/tmp/orch-kernel-$kernel-${SLURM_JOB_ID:?}
rm -rf "$work"; mkdir -p "$work/toolchain" "$work/tmp" "$work/p"
trap 'cd /; rm -rf "$work"' EXIT
export TMPDIR=$work/tmp LEAN_ABORT_ON_PANIC=1
cp -a "$(ls -d "$HOME"/.elan/toolchains/*"$(sed 's#.*:##' "$dir/lean-toolchain")")/." "$work/toolchain/"
export PATH="$work/toolchain/bin:$PATH"
sol=$dir/solution.ndjson log=$dir/$kernel-$SLURM_JOB_ID-${SLURM_RESTART_COUNT:-0}.log
echo "$kernel on $sol, $cores cores, ${SLURM_MEM_PER_NODE:-?} MiB, restart ${SLURM_RESTART_COUNT:-0}"
case $kernel in
    match)
        cp "$dir"/{comparator.json,lean-toolchain,lakefile.toml,lake-manifest.json} "$work/p/"; cd "$work/p"
        mkdir -p .lake; ln -s "$(readlink -f "$HOME/lean/mathlib_base/.lake/packages")" .lake/packages
        export COMPARATOR_BWRAP=$OLDPWD/swarm/ORCH/final/bwrap_noclearenv.sh
        cmd=(lake comparator --config=comparator.json --challenge-from-export="$dir/challenge.ndjson" --solution-from-export="$sol") ;;
    paranoid) cmd=(leanchecker-paranoid --from-export "$sol") ;;
    lean4lean) cmd=(lean4lean --import "$sol") ;;
    nanoda)
        printf '{"use_stdin":false,"export_file_path":"%s","permitted_axioms":["propext","Quot.sound","Classical.choice"],"unpermitted_axiom_hard_error":false,"num_threads":%d,"nat_extension":true,"string_extension":true}\n' "$sol" "$cores" > "$work/nanoda.json"
        # nanoda 0.4.17 (bundled with Lean 4.36) gives its workers a small fixed stack, which overflows on this proof
        # (34105004); later versions make it configurable. The checker stays as it is: a preloaded wrapper only raises
        # the stack size its threads are created with, to 16 GiB of address space each.
        cat > "$work/stack.c" <<'C'
#define _GNU_SOURCE
#include <dlfcn.h>
#include <pthread.h>
int pthread_attr_setstacksize(pthread_attr_t *attr, size_t size) {
    static int (*real)(pthread_attr_t *, size_t);
    if (!real) real = (int (*)(pthread_attr_t *, size_t))dlsym(RTLD_NEXT, "pthread_attr_setstacksize");
    size_t least = (size_t)16 << 30;
    return real(attr, size < least ? least : size);
}
C
        gcc -O1 -shared -fPIC -o "$work/stack.so" "$work/stack.c" -ldl || exit 2
        cmd=(env LD_PRELOAD="$work/stack.so" nanoda_bin "$work/nanoda.json") ;;
    con-leche) cmd=(con-leche --verified --jobs="$cores" --progress=20000 "$sol") ;;
    con-ron)
        # Linux allows a process 65,530 memory mappings here (vm.max_map_count). With glibc's defaults con-ron ran out of
        # memory at 238 of 440 GiB (34105015). Fewer and larger mappings: no single mapping per large block.
        cmd=(env MALLOC_MMAP_MAX_=1000 MALLOC_MMAP_THRESHOLD_=33554432 MALLOC_TOP_PAD_=67108864 MALLOC_TRIM_THRESHOLD_=1099511627776
             con-ron --verified --jobs="$cores" --progress=20000 "$sol") ;;
    *) echo "unknown kernel $kernel"; exit 2 ;;
esac
(while sleep 60; do  # time, mappings and resident GiB of the checker, every minute
    p=$(pgrep -u "$USER" -n -f "^[^ ]*(leanchecker|leanchecker-paranoid|lean4lean|nanoda_bin|con-leche|con-ron) .*solution" || true)
    [[ -n $p ]] && printf '%s %s %s\n' "$(date +%H:%M)" "$(wc -l < "/proc/$p/maps")" "$(awk '/VmRSS/{print int($2/1048576)}' "/proc/$p/status")"
done) >"${log%.log}.mem" 2>/dev/null & monitor=$!
/usr/bin/time -v "${cmd[@]}" >"$log" 2>&1; rc=$?
kill $monitor 2>/dev/null
grep -v -E '^\s*(Average|Page size|Socket|Signals|Swaps|File system|Voluntary|Involuntary|Minor|Major|Percent)' "$log" | tail -40 | cut -c1-600
echo "KERNEL $kernel $([ $rc = 0 ] && echo ACCEPTS || echo "exit $rc, no acceptance")"
exit $rc
