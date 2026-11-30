#!/usr/bin/env bash
# M123 referee: the referee's refcheck.py on M123's LINES certificates, where they are kept on the cluster
# (../out/M123/LINES/TAG/TAG_D<D>.cert, residuals ../out/M123/LINES/TAG/res/full_residuals.txt).
# For each TAG: sha256 of the certificate against the logged one, then refcheck.py with the family named HERE
# (not read from the certificate) and the target given on the command line.
#
# usage (repository root, any python3 >= 3.8; standard library only):
#   bash swarm/M123/review/refcheck_lines.sh TAG SHA256 TARGET [TAG SHA256 TARGET ...]
# e.g. bash swarm/M123/review/refcheck_lines.sh 36s 0ec2a7a2...cd1 't^5'
# Exit 0 iff every certificate has its sha256 and prints REFCHECK OK.
set -uo pipefail
PY=${PY:-python3}
declare -A FAM DIV
FAM[1g1]="1 t 1 1";                         DIV[1g1]="t"
FAM[1m2s]="1 (-2) t 1";                     DIV[1m2s]="t"
FAM[36s]="3 6 t 1";                         DIV[36s]="t"
FAM[3m12s]="3 (-12) t 1";                   DIV[3m12s]="t"
FAM[3g2]="3 t 2 1";                         DIV[3g2]="t"
FAM[3m7s]="3 (-7) t 1";                     DIV[3m7s]="t"
FAM[hm72]="t (-7) 2 1";                     DIV[hm72]="t"
FAM[M60gen]="3+5*t (-7)+2*t 2+11*t 1";      DIV[M60gen]="3+5*t,(-7)+2*t,2+11*t"
FAM[lineA]="1+2*t 3-t 2+3*t 1";             DIV[lineA]="1+2*t,3-t,2+3*t"
FAM[TESTray112]="(-1) 2 (-1)/2 e";          DIV[TESTray112]=""        # local test of this driver only (parameter e)
OUT=${OUTROOT:-../out}/M123/LINES
all=0
echo "refcheck_lines: host $(hostname) start $(date -Is) commit $(git rev-parse --short HEAD 2>/dev/null) python $($PY -V 2>&1)"
echo "refcheck.py sha256 $(sha256sum swarm/M123/review/refcheck.py | cut -d' ' -f1)"
while [ $# -ge 3 ]; do
  tag=$1 sha=$2 target=$3; shift 3
  [ -n "${FAM[$tag]:-}" ] || { echo "== $tag: unknown TAG"; all=3; continue; }
  certs=("$OUT"/"$tag"/"$tag"_D*.cert)
  res=$OUT/$tag/res/full_residuals.txt
  if [ "${#certs[@]}" -ne 1 ] || [ ! -f "${certs[0]}" ]; then echo "== $tag: expected exactly one certificate, found: ${certs[*]}"; all=3; continue; fi
  cert=${certs[0]}
  got=$(sha256sum "$cert" | cut -d' ' -f1)
  echo "== $tag: $cert ($(stat -c %s "$cert") bytes) sha256 $got"
  if [ "$got" != "$sha" ]; then echo "== $tag: SHA256 MISMATCH (expected $sha)"; all=3; continue; fi
  read -r -a fam <<< "${FAM[$tag]}"
  start=$(date +%s)
  par=t; [ "${tag#TEST}" = "$tag" ] || par=e
  /usr/bin/time -f "time %e s, max rss %M kB" $PY swarm/M123/review/refcheck.py "$cert" "$res" --param "$par" \
      --family "${fam[@]}" --divide "${DIV[$tag]}" --target "$target"
  rc=$?
  echo "== $tag: refcheck exit $rc after $(( $(date +%s) - start )) s"
  [ "$rc" -eq 0 ] || all=3
done
echo "refcheck_lines: end $(date -Is) exit $all"
exit $all
