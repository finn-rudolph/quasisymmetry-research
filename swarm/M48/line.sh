#!/usr/bin/env bash
# M48: decide one line at stage L with the two charts: core (one of h, s symbolic), chart B, chart AN.
# usage: bash swarm/M48/line.sh <h|sym> <s|sym> <prime> [stage=10] [maxdeg=20] [linalg=44] [pairs=300] [timeoutAN=1700]
# Output: swarm/M48/runs/line<L>_h<h>_s<s>_p<prime>.{build,B,AN}.txt  (one CHART / CORE JSON line each)
h=$1; s=$2; p=$3; L=${4:-10}; md=${5:-20}; la=${6:-44}; mp=${7:-300}; to=${8:-1700}
tag=line${L}_h${h//\//o}_s${s//\//o}_p${p}
SW_TIMEOUT=1500 swarm/sw run M48 swarm/M48/core.py --stage $L --h $h --s $s --prime $p --tag $tag > swarm/M48/runs/$tag.build.txt 2>&1
grep '^CORE' swarm/M48/runs/$tag.build.txt | cut -c1-300
SW_TIMEOUT=1000 swarm/sw run M48 swarm/M48/chart.py --core $tag --chart B --maxdeg $md --linalg $la --pairs $mp --timeout 900 --tagout ${tag}_B > swarm/M48/runs/$tag.B.txt 2>&1
grep -o '"n": .*' swarm/M48/runs/$tag.B.txt | cut -c1-600
SW_TIMEOUT=$((to + 100)) swarm/sw run M48 swarm/M48/chart.py --core $tag --chart AN --maxdeg $md --linalg $la --pairs $mp --timeout $to --verbose 2 --tagout ${tag}_AN > swarm/M48/runs/$tag.AN.txt 2>&1
grep -o '"n": .*' swarm/M48/runs/$tag.AN.txt | cut -c1-600
