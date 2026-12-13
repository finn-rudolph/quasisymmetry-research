#!/usr/bin/env bash
# From the repository root. Use the "plateau" argument to repeat just
# the largest calculation followed by the manifest and tracking checks.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 SW_CORES=12-15 SW_THREADS=1 SW_MEM_GB=2 PYTHONOPTIMIZE=0
lane=swarm/X162
copy=$(mktemp -d "$lane/review/copy.XXXXXX")
trap 'rm -f "$copy"/*.py "$copy"/*.txt "$copy"/verify.sh && rmdir "$copy"' EXIT
cp "$lane"/*.py "$lane"/*.txt "$copy/"
sed "s|^folder=.*|folder=$copy|" "$lane/verify.sh" > "$copy/verify.sh"
if [[ ${1:-} == plateau ]]; then
    /usr/bin/time -f 'level6 plateau elapsed %e s, peak %M KiB' swarm/sw run X162 -u "$copy/level6.py" plateau | cmp - "$copy/plateau.txt"
    echo 'PASS plateau identical'
else
    /usr/bin/time -f 'verify.sh elapsed %e s, peak %M KiB' bash "$copy/verify.sh" | tee /dev/stderr | cmp - "$copy/verify.txt"
fi
/usr/bin/time -f 'sources.py elapsed %e s' swarm/sw run X162 -u "$copy/sources.py" | tee /dev/stderr | cmp - "$copy/sources.txt"
git ls-files --error-unmatch $(cut -c67- "$lane/sources.sha256") "$lane"/*.{py,txt,sha256,sh} "$lane"/{BRIEF,BRIEF_NOTES,NOTES,INBOX,criterion,disk,fields,force_free,geometry,projection,proof,result}.md swarm/X160/review/disk.py >/dev/null
echo 'All lane inputs and manifest paths tracked.'
