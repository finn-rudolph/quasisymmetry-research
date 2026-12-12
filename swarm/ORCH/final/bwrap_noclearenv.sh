#!/usr/bin/env bash
# The sandbox for `lake comparator` on the cluster (COMPARATOR_BWRAP=<this file>): its bwrap is 0.4.0, which has no
# --clearenv (the comparator passes it; bubblewrap 0.5.0 added it). --clearenv empties the environment, then the
# --setenv variables are set: the same as running bwrap 0.4.0 with an empty environment (env -i) without the option.
# Every other argument is passed unchanged; an option 0.4.0 does not know still fails (bwrap: Unknown option).
# BWRAP_LOG=<file>: append each call's arguments to <file>.
args=(); opts=1
for a in "$@"; do
  if [ $opts = 1 ] && [ "$a" = -- ]; then opts=0; fi
  if [ $opts = 1 ] && [ "$a" = --clearenv ]; then continue; fi
  args+=("$a")
done
[ -n "${BWRAP_LOG:-}" ] && printf '%q ' "${args[@]}" >> "$BWRAP_LOG" && echo >> "$BWRAP_LOG"
exec env -i /usr/bin/bwrap "${args[@]}"
