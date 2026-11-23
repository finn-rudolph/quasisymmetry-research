#!/bin/bash
# Last updated 2026-11-23 18:10 by M84 (Claude Opus 5.5)
# Build msolve master as a SECOND build next to the 0.11.0 builds, on the Engaging login node (an AMD EPYC 9734,
# Zen 4c; the 0.11.0 builds were made the same way, see their config.log).
# Usage (from a workstation checkout):  timeout 1800 ssh -o BatchMode=yes engaging 'bash -s' -- <commit> [arch ...] \
#                                          < swarm/M84/cluster/build_master.sh
#   arch in znver4 spr v3 (default: all three, the CPU types swarm/ORCH/cluster/shell_job.sbatch picks).
# Same toolchain and flags as the 0.11.0 builds: the conda env qs's compiler, gmp, mpfr and flint; -g -O2 -march=<arch>;
# ax_cv cache overrides that stop configure's AX_EXT from adding CPU flags of the build host that the target lacks.
# Source ~/opt/msolve-master-src (git clone of github.com/algebraic-solving/msolve), build trees
# ~/opt/build-master-<arch> (a copy of the source, built in place), installs ~/opt/msolve-master-<arch>.
# Never touches the 0.11.0 trees (~/opt/msolve-src, ~/opt/build-<arch>, ~/opt/msolve-0.11.0-<arch>).
set -eu
COMMIT=$1; shift
ARCHS=${*:-znver4 spr v3}
source /etc/profile.d/modules.sh 2>/dev/null || true
module load miniforge >/dev/null 2>&1
eval "$(conda shell.bash hook)"; conda activate qs
ENV=$CONDA_PREFIX
SRC=$HOME/opt/msolve-master-src
[ -d "$SRC/.git" ] || git clone -q https://github.com/algebraic-solving/msolve.git "$SRC"
cd "$SRC"; git fetch -q origin; git checkout -q "$COMMIT"
echo "source $(git log -1 --format='%H %cd') $(git describe --tags)"
[ -x configure ] || ./autogen.sh > autogen.log 2>&1
NO512="ax_cv_have_avx512f_cpu_ext=no ax_cv_have_avx512cd_cpu_ext=no ax_cv_have_avx512vl_cpu_ext=no ax_cv_have_avx512bw_cpu_ext=no ax_cv_have_avx512dq_cpu_ext=no ax_cv_have_avx512ifma_cpu_ext=no ax_cv_have_avx512vbmi_cpu_ext=no"
for A in $ARCHS; do
  case $A in
    znver4) MARCH=znver4; EXTRA="" ;;
    spr)    MARCH=sapphirerapids; EXTRA="ax_cv_have_sse4a_cpu_ext=no" ;;
    v3)     MARCH=x86-64-v3; EXTRA="$NO512 ax_cv_have_sse4a_cpu_ext=no ax_cv_have_sha_cpu_ext=no" ;;
    *) echo "unknown arch $A"; exit 64 ;;
  esac
  B=$HOME/opt/build-master-$A; P=$HOME/opt/msolve-master-$A
  rm -rf "$B"; cp -a "$SRC" "$B"; cd "$B"
  t0=$(date +%s)
  # shellcheck disable=SC2086
  ./configure --prefix="$P" CC="$ENV/bin/x86_64-conda-linux-gnu-cc" "CFLAGS=-g -O2 -march=$MARCH" \
      CPPFLAGS="-I$ENV/include" "LDFLAGS=-L$ENV/lib -Wl,-rpath,$ENV/lib" $EXTRA > configure.log 2>&1
  make -j16 > make.log 2>&1
  make install > install.log 2>&1
  echo "$A: built in $(( $(date +%s) - t0 )) s; $("$P/bin/msolve" -V 2>&1 | head -1 || echo 'cannot run here'); SIMD flags: $(grep -o -- '-m[a-z0-9]*avx512[a-z0-9]*' make.log | sort -u | tr '\n' ' ')"
done
