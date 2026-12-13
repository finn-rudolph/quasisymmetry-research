"""Pin the sources used here and check local links. Run at repository root.

--record prints a sha256sum-compatible manifest. The default validates
that manifest, including the list of inputs as well as their contents.
"""
import hashlib
from pathlib import Path
import re
import sys
import traceback

root = Path.cwd()
lane = root/"swarm"/"X162"
papers = "result proof geometry disk fields projection criterion force_free".split()
# X152 is imported only by the polynomial comparison. Q5's disk and
# the X151 multipliers are already explicit links in the documents.
extra = ["swarm/X152/"+s+".py" for s in ("transfer","meridian","check")]


def slug(heading):
    return re.sub(r"[^\w\s-]", "", heading.strip().lower()).replace(" ", "-")


def check():
    files = {root/key for key in extra}
    links = 0
    errors = []
    for paper in papers:
        name = lane/(paper+".md")
        for ref in re.findall(r"\]\(([^()\s]+)\)",name.read_text()):
            if "://" in ref:
                continue
            links += 1
            path,_,mark = ref.partition("#")
            target = (lane/path).resolve() if path else name
            if not target.is_relative_to(root) or not target.is_file():
                errors.append((name.name,ref,"missing file"))
                continue
            if not target.is_relative_to(lane):
                files.add(target)
            if not mark:
                continue
            contents = target.read_text()
            if re.fullmatch(r"L\d+",mark):
                i=int(mark[1:])-1
                lines=contents.splitlines()
                ok=0 <= i < len(lines) and lines[i].strip()
            else:
                ok = mark in {slug(h) for h in re.findall(r"^#{1,6} (.+)",contents,re.M)}
            if not ok:
                errors.append((name.name,ref,"missing anchor"))
    if errors:
        for msg in errors:
            print(*msg,file=sys.stderr)
        raise ValueError("broken source links")
    data = []
    for path in sorted(files):
        data.append(hashlib.sha256(path.read_bytes()).hexdigest()+"  "+str(path.relative_to(root)))
    if sys.argv[1:]==["--record"]:
        print("\n".join(data))
        return
    assert not sys.argv[1:]
    saved = (lane/"sources.sha256").read_text().splitlines()
    if saved!=data:
        for diff in sorted(set(saved)^set(data)):
            print("difference",diff)
        raise ValueError("source set or version changed")
    print("PASS",len(papers),"documents,",links,"local links,",len(data),"external files pinned.")


if __name__=="__main__":
    try:
        check()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
