#!/bin/bash
# Last updated 2026-11-25 08:25 by M91 (Claude Opus 5.5)
# Build msolve master (commit 0ae16f24, the cluster builds' commit, swarm/M84/runs/build_master.txt) on the
# workstation into ~/opt/msolve-master-ws, next to the system's 0.11.0 (/usr/bin/msolve).  Same recipe as
# swarm/M84/cluster/build_master.sh (autogen, configure, make, make install; -g -O2), here with -march=native and the
# system's gmp / mpfr / flint (Fedora packages).  The source comes as the commit's tarball from GitHub (no git).
# Usage (from the repository root):  bash swarm/M91/build_master_ws.sh [cores, default 16-19]
set -eu
COMMIT=0ae16f24d3c6ef2457448e39f2de33a5ac1d6b72
CORES=${1:-16-19}
NJ=$(taskset -c "$CORES" nproc)
SRC=$HOME/opt/msolve-master-src-ws
B=$HOME/opt/build-master-ws
P=$HOME/opt/msolve-master-ws
mkdir -p "$HOME/opt"
if [ ! -f "$SRC/.commit" ] || [ "$(cat "$SRC/.commit")" != "$COMMIT" ]; then
  rm -rf "$SRC"; mkdir -p "$SRC"
  curl -sSL "https://github.com/algebraic-solving/msolve/archive/$COMMIT.tar.gz" -o "$SRC.tar.gz"
  echo "tarball sha256 $(sha256sum "$SRC.tar.gz" | cut -d' ' -f1)"
  tar -xzf "$SRC.tar.gz" -C "$SRC" --strip-components=1
  echo "$COMMIT" > "$SRC/.commit"
fi
echo "source $COMMIT ($(grep -m1 AC_INIT "$SRC/configure.ac" | tr -s ' '))"
rm -rf "$B"; cp -a "$SRC" "$B"; cd "$B"
t0=$(date +%s)
taskset -c "$CORES" ./autogen.sh > autogen.log 2>&1
taskset -c "$CORES" ./configure --prefix="$P" "CFLAGS=-g -O2 -march=native" > configure.log 2>&1
taskset -c "$CORES" make -j"$NJ" > make.log 2>&1
make install > install.log 2>&1
echo "ws: built in $(( $(date +%s) - t0 )) s; -V: $(OMP_NUM_THREADS=1 "$P/bin/msolve" -V 2>&1 | head -1)"
echo "binary sha256 $(sha256sum "$P/bin/msolve" | cut -d' ' -f1)"
echo "cpu$(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2); gcc $(gcc -dumpfullversion); flint $(grep -m1 '#define __FLINT_VERSION ' /usr/include/flint/flint.h | awk '{print $3}').$(grep -m1 '#define __FLINT_VERSION_MINOR' /usr/include/flint/flint.h | awk '{print $3}')"
echo "SIMD flags in make.log: $(grep -o -- '-m[a-z0-9]*avx[a-z0-9]*' make.log | sort -u | tr '\n' ' ')"
