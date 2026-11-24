#!/bin/bash
# Last updated 2026-11-23 19:34 by M84 (Claude Opus 5.5)
# Build DMTCP (Distributed MultiThreaded CheckPointing, github.com/dmtcp/dmtcp) in ~/opt on the Engaging login node;
# Engaging has no dmtcp module (checked 11-23: `module spider dmtcp` finds nothing; /usr/sbin/criu 3.18 exists, but
# `criu check` refuses to run without CAP_SYS_ADMIN or CAP_CHECKPOINT_RESTORE, which the binary does not carry).
# Usage (from a workstation checkout):  timeout 1800 ssh -o BatchMode=yes engaging 'bash -s' -- <tag> \
#                                          < swarm/M84/cluster/build_dmtcp.sh
# Source ~/opt/dmtcp-src (git clone), install ~/opt/dmtcp-<tag>. Compiler: the gcc/g++ on the login node's PATH
# (spack gcc 12.2.0), not the conda env's.
set -eu
TAG=$1
SRC=$HOME/opt/dmtcp-src
[ -d "$SRC/.git" ] || git clone -q https://github.com/dmtcp/dmtcp.git "$SRC"
cd "$SRC"; git fetch -q --tags origin; git checkout -q "$TAG"; git clean -qfdx
echo "source $(git log -1 --format='%H %cd') $(git describe --tags)"
echo "compiler $(command -v g++) $(g++ --version | head -1)"
P=$HOME/opt/dmtcp-$TAG
t0=$(date +%s)
./configure --prefix="$P" > configure.log 2>&1
make -j16 > make.log 2>&1
make install > install.log 2>&1
echo "built in $(( $(date +%s) - t0 )) s"
"$P/bin/dmtcp_launch" --version 2>&1 | head -2
