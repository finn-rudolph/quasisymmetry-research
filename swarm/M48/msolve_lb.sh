#!/usr/bin/env bash
# M48: msolve with line-buffered messages (so that the F4 trace in the log is current). Used as the `executable` of
# qslib.msolve.run_msolve; same arguments.
exec stdbuf -oL -eL msolve "$@"
