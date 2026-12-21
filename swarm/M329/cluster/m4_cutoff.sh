#!/bin/bash
# m4_cutoff.sh <out dir>: M329's M4. Does Lake v4.36 rebuild downstream modules after a public interface change of
# QS.Lib.ClockCurveExclusionCurve when their own imports' public interfaces are unchanged?
# Works on a copy of the verified project of job 33884030 (sources and .lake/build; packages linked read-only).
set -eu
OUT=$1
REF=$HOME/orcd/pool/orch/out/ORCH/checkM282/run-33884030-0/project/lean-pressure
W=$OUT/work/lean-pressure
mkdir -p "$OUT/work"
export PATH=$HOME/.elan/bin:$PATH
if [ ! -d "$W" ]; then
  rsync -a --exclude .lake/packages "$REF/" "$W/"
  mkdir -p "$W/.lake"; ln -s "$REF/.lake/packages" "$W/.lake/packages"
fi
cd "$W"
T="QS.Data.ClockSylvesterTests QS.Lib.ClockDivergentCheck"
echo "== before the edit (expect exit 0: the copy is up to date)"
rc=0; lake build --no-build $T > "$OUT/before.log" 2>&1 || rc=$?; echo "no-build exit $rc"; tail -3 "$OUT/before.log"
F=QS/Lib/ClockCurveExclusionCurve.lean
# Guard (orchestrator, 21 Dec): the verified packages are linked, so stop if the copy is stale before the edit
# (a build could then write into them). After a requeue the probe is already in F, and the build goes on.
if [ "$rc" -ne 0 ] && ! grep -q m4Probe "$F"; then echo "copy not up to date before the edit: stop"; exit 3; fi
grep -q m4Probe $F || printf '\ndef QS.ClockCurve.Curve.m4Probe (_u : QS.ClockCurve.Curve) : Nat := 0\n' >> $F
echo "== after the edit: no-build report, then the build"
rc=0; lake build --no-build $T > "$OUT/nobuild.log" 2>&1 || rc=$?; echo "no-build exit $rc"; tail -3 "$OUT/nobuild.log"
rc=0; /usr/bin/time -v lake build $T > "$OUT/build.log" 2> "$OUT/time.log" || rc=$?
echo "build exit $rc"
grep -E "Elapsed|Maximum resident" "$OUT/time.log"
echo "== modules rebuilt (Built lines):"
grep -E "Built QS\." "$OUT/build.log" | sed -E 's/.*Built (QS\.[^ ]+).*\(([^)]*)\).*/\2 \1/' | tee "$OUT/built.txt" | tail -40
echo "count rebuilt: $(wc -l < "$OUT/built.txt")"
for m in QS.Data.ClockSylvesterTests QS.Lib.ClockDivergentCheck QS.Lib.ClockCurveExclusionLiftCode; do
  if grep -q " $m\$" "$OUT/built.txt"; then echo "VERDICT $m REBUILT"; else echo "VERDICT $m not rebuilt"; fi
done
exit $rc
