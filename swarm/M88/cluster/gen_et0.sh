#!/usr/bin/env bash
# M88 generator for the cluster requests ET0L and ET0P (swarm/M88/cluster/README.md): ET0 (E_T on h0 = 0, M70's
# exact h = 0 chart) and its charts, as msolve inputs.
# Last updated 2026-11-25 11:09 by M88 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M88/cluster/gen_et0.sh <prime> <OUT dir>
# 1. builds M70's Q-model (swarm/M70/qmodel.py 15 4: CRT over 16 primes, 4 processes, about 70 s; canonical sha256
#    88ab5152... checked) and the exact h = 0 chart (swarm/M70/h0_chart.py, 5 s) into <OUT>/m70 (once);
# 2. writes all inputs of swarm/M88/gate_inputs.sh into <OUT> (ET0 and the control on the lines s = 2 and
#    (5 + 3t, 2 + 7t), the plane in DRL and weighted, the charts main / e24 / e32; swarm/M88/et0.py), lints them;
# 3. at 65521 and 65519 checks the sha256 of every ET0 target and control used by the requests against the inputs tested on
#    the workstation and exits 1 on a difference (fail-closed).
set -euo pipefail
P=$1; OUT=$2
mkdir -p "$OUT/m70"
OUT=$(cd "$OUT" && pwd)
export M70_TMP="$OUT/m70" PYTHONDONTWRITEBYTECODE=1
PY=${PYTHON:-python3}
if [ ! -s "$M70_TMP/qmodel.pkl" ]; then
  "$PY" -B swarm/M70/qmodel.py 15 4 > "$M70_TMP/qmodel.txt"
  grep -E '^(Q-model|canonical)' "$M70_TMP/qmodel.txt" | cut -c1-200
fi
grep -q 'canonical sha256 of the Q-model: 88ab5152bf3c220a86180645d66bbb375395a7b6a949ec60c1809645600eafc1' \
  "$M70_TMP/qmodel.txt" || { echo "Q-model differs from M56's / M70's (88ab5152...)"; exit 1; }
if [ ! -s "$M70_TMP/h0_chart.pkl" ]; then
  "$PY" -B swarm/M70/h0_chart.py | grep -E '^(even reduction|odd elimination|saved)' | cut -c1-160
fi
PYTHON="$PY" bash swarm/M88/gate_inputs.sh "$P" "$OUT" | sed "s#$OUT/##" | cut -c1-220
expect() {
  case $1 in
    ctle24_plane_w_65521.ms) echo dedb6c7f354335af8057551c6a26490bd74496dbb05df69d61e9247a09f78812 ;;
    ctle32_plane_w_65521.ms) echo 1bf3bdbd52a10991d94d8caaa429b29b3535428b6a5953451bff52690d4fb27f ;;
    ctl_s2_w_65521.ms) echo 42841e8a9e0d574cc39e1443b11bf4f2cf839700935b929f26f462c898bb3ab4 ;;
    et0e24_gl_w_65521.ms) echo b68daa5eab2f40faa065a2124f9e304f330abc5734cbd4f99e2a42ba7257cce6 ;;
    et0e24_plane_w_65521.ms) echo 82f9b4f53571db9ffcd76d348201f3656d0011d295d38f2c5a9050904c3d7640 ;;
    et0e32_gl_w_65521.ms) echo 8f9989652816e26385a6167202a7b8a417cadd99faab0c0f1b4356283b9aaf2f ;;
    et0e32_plane_w_65521.ms) echo 108851e4ae72d5186e992c92b2b1ffa4eab8b0ef6e88fcdb96f87dad07b7e236 ;;
    et0_gl_drl_65521.ms) echo 40ebb621223b5b97f823b587ea3a5b15d0aa4933c0ab1293626a1df4ba708f23 ;;
    et0_gl_w_65521.ms) echo 04445ffc50f9ccffb831df3a3d46fc3ecb639c952be5b2b23e392dacb9a1c321 ;;
    et0m2A_gl_w_65521.ms) echo dbc83023496b7fe18de7b7ec7174a052d55bc039fc56f2f8f8a0d299f2571bc9 ;;
    et0m2A_plane_w_65521.ms) echo 642fef3361a8da4d60e727d671092330e50e31aeb6889edf0be982ddf904d750 ;;
    et0m2B_gl_w_65521.ms) echo e38cb0e7a2d8e2483c43046ceabd92eb766de4176c1763114be2b4d592fb1b83 ;;
    et0m2B_plane_w_65521.ms) echo e1a5ad8a85897b0230f30b310fa10abecee9df16d75e69f60740b1447967a101 ;;
    et0m_gl_w_65521.ms) echo a70b76e9851acca6343568719b15c8bfde18e3ac642387c10f89a31231e8b187 ;;
    et0m_plane_w_65521.ms) echo 4498cdc2f56c6d997c2416f8180527856c1ec5123a6f46eec4fab631921f41f1 ;;
    et0_plane_drl_65521.ms) echo 13ec0f87a24119d0ae06d5c2c370574f5e33596ddf4939bf42dfef1c9531c581 ;;
    et0_plane_w_65521.ms) echo 84800ed538f385e5254464057a0073af4768195c6fa95e4259da4c7738255ac6 ;;
    ctle24_plane_w_65519.ms) echo 7db0f0a6ee5fca1b4024b174ab0ca5b49d0cf1bed914466e19f4aab19836663c ;;
    ctle32_plane_w_65519.ms) echo 368e24e952277a170c361af9bc68ea512b4aa23e7c6922805f6bad6b58837f0b ;;
    ctl_s2_w_65519.ms) echo dcb5a830656f13abe8647470eb1a2109a91e0b9cc5b5d5520f97a8a1ed84c25f ;;
    et0e24_gl_w_65519.ms) echo 9da79e8c5b93dc5aaf25cd0f38a384d8499abafc8d63a170cf1c2aba2343c757 ;;
    et0e24_plane_w_65519.ms) echo 6c947357beb4ed590ffe944e5980abc28cbdb1288322da87d1a30c24be24bfac ;;
    et0e32_gl_w_65519.ms) echo f6d161f49a888ce00769effee3b45828e611f9d97ddd188a5418272e21c230b5 ;;
    et0e32_plane_w_65519.ms) echo 180a0d6234be661cec846029a1dd842ecc1d86a538ba55f67d6eb9f3a0818434 ;;
    et0_gl_drl_65519.ms) echo 55120cb78f0c9bc4b78acf8902ab0c7d5b63d7d33d8125365aceed1eddea6090 ;;
    et0_gl_w_65519.ms) echo 1268ac318a275c973744cc31cb7df80f0d4d062af957ddf00ad06b0758021499 ;;
    et0m2A_plane_w_65519.ms) echo 598cf7cf2e333e7996f8aca2ac274bed20d7eb0b39e23c9c816e6f109e4be047 ;;
    et0m2B_plane_w_65519.ms) echo 020db3fb49cc74c51bab7587c0953ed59b87c3d1b5ca8dc2cb50912a3a19cce0 ;;
    et0m_gl_w_65519.ms) echo df305a2148eab1542db27d73d433b5b9c1fd5c5417a182d29b912021b244f9ee ;;
    et0m_plane_w_65519.ms) echo 6113e5ab58d24ca02c02b843151862e3789708f95e1973b0df8370d584b29152 ;;
    et0_plane_drl_65519.ms) echo 32e6c2d82d91154f784b2124724b6d09bf25cfed5b158f723edb9f9d2b3d8554 ;;
    et0_plane_w_65519.ms) echo 987cd9c7dcc89a521f90624d5769640de7dcae512a2f714f8f98531b95704615 ;;
    *) echo "" ;;
  esac
}
bad=0; n=0
for f in "$OUT"/et0*_"$P".ms "$OUT"/ctl*_"$P".ms; do
  b=$(basename "$f"); e=$(expect "$b")
  [ -n "$e" ] || continue
  n=$((n + 1))
  g=$(sha256sum "$f" | cut -c1-64)
  [ "$g" = "$e" ] || { echo "INPUT HASH MISMATCH $b: got $g, expected $e"; bad=1; }
done
[ "$bad" = 0 ] || exit 1
echo "input hashes as tested on the workstation: $n targets OK"
