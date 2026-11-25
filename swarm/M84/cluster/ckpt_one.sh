#!/bin/bash
# Keep one DMTCP image instead of two (msolve_ckpt.sbatch with CKPT_ONE=1; K90). Written 2026-11-25 by the orchestrator.
# Usage: ckpt_one.sh <ckptdir> [poll_s (20)] [age_s (300)]      runs until killed; one line per removed image
# DMTCP writes a new image as <image>.temp and renames it over the old one when it is complete, so a run needs room for
# two images. This loop removes the old image as soon as a new write has begun: room for one, but while a write runs
# there is no complete image (a kill in that window restarts the run from scratch).
# Race-free against DMTCP's rename: the image is first moved aside, then removed only if it is older than age_s (the
# old image is about one checkpoint interval old, which must exceed age_s); an image that DMTCP had renamed into
# place just before was written moments ago, so it is younger and is moved back.
CK=$1; POLL=${2:-20}; AGE=${3:-300}
while sleep "$POLL"; do
  for t in "$CK"/ckpt_*.dmtcp.temp; do
    [ -e "$t" ] || continue
    f=${t%.temp}
    [ -e "$f" ] || continue
    mv "$f" "$f.old" 2>/dev/null || continue
    if [ $(( $(date +%s) - $(stat -c %Y "$f.old") )) -gt "$AGE" ]; then
      rm -f "$f.old" && echo "ckpt_one: removed the previous image $(basename "$f") at $(date -Is): a new one is being written"
    else
      mv -n "$f.old" "$f"
    fi
  done
done
