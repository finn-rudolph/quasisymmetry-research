#!/bin/bash
# M138: regenerate the stage-11 cores mod 65521 of X69 (exp60 + core60 --order lin + restrict) into OUT and check them.
# usage (repository root, conda env qs): bash swarm/M138/cluster/gen.sh OUT {plane|h0|both}
# plane: raw_L11_sss.json -> core_all_65521.pkl -> core_plane.pkl (plane 3:1:5:2:7:4, params t, u)   (~6 min, 2 GB)
# h0:    raw_L11_0ss.json -> core_h0_65521.pkl (plane h0 = 0, params t = g0, u = s0)               (~3 min, 2 GB)
# A product already present with the right hash is kept (and what it is made from is not rebuilt). Exit 1 on any
# mismatch (raw: sha256; cores: the content hash of swarm/M138/corehash.py, independent of the pickle's bytes).
set -eu
OUT=$1; WHAT=${2:-both}; B=swarm/X69/brief; mkdir -p "$OUT"
rawchk() { [ -f "$1" ] && [ "$(sha256sum "$1" | cut -c1-64)" = "$2" ]; }
corechk() { [ -f "$1" ] && python swarm/M138/corehash.py "$1" "$2"; }
RS=5ea8f2d269ec90353d9b3726877c761a57c23e9af439735e82b4bd7e69771f31
R0=f33e0798ffd46da696488cc85be974f128c2c7dcc7c5d2c4bbbd090fa0a6617d
if [ "$WHAT" != h0 ] && ! corechk $OUT/core_plane.pkl 9462fe7cf751ed7f; then
  if ! corechk $OUT/core_all_65521.pkl b741830e58071cfc; then
    R=$OUT/raw_L11_sss.json
    rawchk $R $RS || python swarm/M60/exp60.py 11 sym sym sym $R
    rawchk $R $RS || { echo "GEN: raw sss hash mismatch"; exit 1; }
    python swarm/M60/core60.py $R 65521 t u v $OUT/core_all_65521.pkl --order lin
    corechk $OUT/core_all_65521.pkl b741830e58071cfc || { echo "GEN: core_all mismatch"; exit 1; }
  fi
  python $B/restrict.py $OUT/core_all_65521.pkl 3:1:5:2:7:4 $OUT/core_plane.pkl
  corechk $OUT/core_plane.pkl 9462fe7cf751ed7f || { echo "GEN: core_plane mismatch"; exit 1; }
fi
if [ "$WHAT" != plane ] && ! corechk $OUT/core_h0_65521.pkl 624af22e218fd1aa; then
  R=$OUT/raw_L11_0ss.json
  rawchk $R $R0 || python swarm/M60/exp60.py 11 0 sym sym $R
  rawchk $R $R0 || { echo "GEN: raw 0ss hash mismatch"; exit 1; }
  python swarm/M60/core60.py $R 65521 - t u $OUT/core_h0_65521.pkl --order lin
  corechk $OUT/core_h0_65521.pkl 624af22e218fd1aa || { echo "GEN: core_h0 mismatch"; exit 1; }
fi
echo "GEN OK $WHAT"
