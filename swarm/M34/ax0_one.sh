#!/usr/bin/env bash
# one run of ax0_par.py + msolve on all its test files; usage: ax0_one.sh <tag> <timeout> <ax0_par options...>
cd "$(dirname "$0")/../.."
tag=$1; to=$2; shift 2
out=$(SW_MEM_GB=2 swarm/sw run M34 swarm/M34/ax0_par.py --tag $tag "$@" 2>&1)
echo "$out" | grep -E '^BUILT' | sed -E 's/"active".*"maxdeg"/"maxdeg"/' | cut -c1-200
echo "$out" | grep -E 'GUARD|constant' | cut -c1-200
res=""
for f in $(echo "$out" | grep '^TESTFILE' | awk '{print $3}' | grep '\.ms$'); do
  r=$(swarm/M34/msrun.sh $f $to 2000 | sed -E 's/^msrun: [^:]*_L[0-9]+_([a-z0-9]+)\.ms: rc ([0-9]+), ([0-9]+) s, peak RSS ([0-9]+) MB: (.{0,70}).*/\1[\3s,\4MB]:\5/')
  res="$res | $r"
  rm -f $f $f.out
done
echo "   $*$res"
