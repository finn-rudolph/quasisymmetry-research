#!/usr/bin/env bash
# The sandbox for `lake comparator` on the cluster (COMPARATOR_BWRAP=<this file>): its bwrap is 0.4.0, which has no
# --clearenv (the comparator passes it; bubblewrap 0.5.0 added it). --clearenv empties the environment, then the
# --setenv variables are set: the same as running bwrap 0.4.0 with an empty environment (env -i) without the option.
# Every other argument is passed unchanged; an option 0.4.0 does not know still fails (bwrap: Unknown option).
# On the compute nodes /home is a link (to /orcd/home/002), and bwrap 0.4.0 cannot mount the sandbox's empty /home on a
# link: every argument that is /home or starts with /home/ is given with the link resolved, so the sandbox covers the
# real home directories, as the comparator means it to.
# BWRAP_LOG=<file>: append each call's arguments to <file>.
H=$(readlink -f /home)
args=(); opts=1
for a in "$@"; do
  if [ $opts = 1 ] && [ "$a" = -- ]; then opts=0; fi
  if [ $opts = 1 ] && [ "$a" = --clearenv ]; then continue; fi
  if [ "$H" != /home ] && { [ "$a" = /home ] || [ "${a#/home/}" != "$a" ]; }; then a=$H${a#/home}; fi
  args+=("$a")
done
[ -n "${BWRAP_LOG:-}" ] && printf '%q ' "${args[@]}" >> "$BWRAP_LOG" && echo >> "$BWRAP_LOG"
exec env -i /usr/bin/bwrap "${args[@]}"
