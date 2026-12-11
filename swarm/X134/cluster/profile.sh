#!/usr/bin/env bash
# From the project lean directory with dependencies for the two rows already built.
set -eu
name=${1:?row De or R3H04}
phase=${2:?phase}
base=M152CurveIiAlt2Series
row=${base}${name}
dir=scratch/X134
mkdir -p "$dir"
file="$dir/${name}_${phase}.lean"
cat > "$file" <<END
module
import QS.Data.$row
open QS.Cert QS.Cert.Place
open QS.Cert.Data.$base
open QS.Cert.Data.$row
noncomputable section
private abbrev inputsRead := (Branch.collect (Window.read cert.arity []) inputs).getD []
private abbrev velocity := (expand cert.arity .curve inputsRead none speed).getD .zero
END
case "$phase" in
  import) goal='True' ;;
  speed) goal='(Branch.collect (Window.read cert.arity []) inputs).isSome && (expand cert.arity .curve inputsRead none speed).isSome && velocity.terms.all (fun t => t.2.valid cert.arity) = true' ;;
  expected) goal='cert.expected.all (·.valid cert.arity) = true' ;;
  comparison) goal='cert.expected.all (fun p => p.equal p) = true' ;;
  structure) goal='(cert.compute .curve).isSome = true' ;;
  computed) goal='(cert.compute .curve).any (fun w => w.terms.all (fun t => t.2.valid cert.arity)) = true' ;;
  chart_*) goal="(expand cert.arity .curve inputsRead (some velocity) ${phase}).any (fun w => w.terms.all (fun t => t.2.valid cert.arity)) = true" ;;
  full) goal='checkSeries .curve cert = true' ;;
  *) exit 2 ;;
esac
cat >> "$file" <<END
-- Large, isolated timing probe at the same finite limit in each phase.
set_option maxHeartbeats 16000000 in
example : $goal := by decide +kernel
END
if [[ ${3:-} == emit ]]; then exit 0; fi
exec /usr/bin/time -f "$name $phase elapsed=%e rss_kib=%M exit=%x" lake lean "$file"
