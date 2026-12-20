#!/bin/bash
# Run from repository root. No changes to the lane files.
set -euo pipefail
export SW_THREADS=1 SW_MEM_GB=2 SW_ULIMIT=1 SW_CORES=8-11
b=swarm/X313
r=$b/review
tmp=$(mktemp -d "$r/run.XXXXXX")
trap 'rm -rf "$tmp"' EXIT
c=$tmp/swarm/X313
mkdir -p "$c/brief"
cp "$b"/*.py "$c/"
cp "$b"/brief/*.py "$c/brief/"
ln -s "$PWD/lean-pressure" "$tmp/lean-pressure"
for lane in X312 M273; do ln -s "$PWD/swarm/$lane" "$tmp/swarm/$lane"; done
for name in projection certificates replay price brief/level_split brief/lorentz_frame; do
    args=()
    if [ "$name" = replay ]; then args+=("$tmp/data.json"); fi
    echo "$name"
    /usr/bin/time -f "%es %M KiB" swarm/sw run X313 -u "$c/$name.py" "${args[@]}" >"$tmp/stdout"
    diff -u "$b/$name.txt" "$tmp/stdout"
    echo MATCH
    if [ "$name" = certificates ]; then
        echo 'certificates --json'
        /usr/bin/time -o "$tmp/timing" -f "%es %M KiB" swarm/sw run X313 -u "$c/$name.py" --json >"$tmp/data.json" 2>"$tmp/stderr" || { cat "$tmp/stderr"; exit 3; }
        diff -u "$b/certificates.txt" "$tmp/stderr"
        cat "$tmp/timing"
        sha256sum <"$tmp/data.json"
        echo 'independent reconstruction'
        /usr/bin/time -f "%es %M KiB" swarm/sw run X313 -u "$r/disk.py" "$tmp/data.json"
    fi
done
# Same report root, skipping this referee's file on later replays.
sed -e 's/Path(__file__).resolve().parent/Path("swarm\/X313").resolve()/' -e "s/('NOTES.md',/('REVIEW.md','NOTES.md',/" "$b/audit.py" >"$tmp/audit.py"
echo audit
/usr/bin/time -f "%es %M KiB" swarm/sw run X313 -u "$tmp/audit.py" >"$tmp/stdout"
diff -u "$b/audit.txt" "$tmp/stdout"
echo MATCH
for name in adjoint single audit; do
    echo "referee $name"
    /usr/bin/time -f "%es %M KiB" swarm/sw run X313 -u "$r/$name.py"
done
echo "PASS total ${SECONDS}s"
