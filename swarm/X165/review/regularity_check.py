"""Check tracked sources and optionally replay the unchanged disk certificates.

SW_THREADS=1 SW_MEM_GB=2 SW_CORES=0-3 swarm/sw run X165 swarm/X165/review/regularity_check.py --replay
"""
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

review = Path(__file__).resolve().parent
lane = review.parent
root = lane.parents[1]


def check_sources():
    tracked = set(subprocess.check_output(
        ["git", "ls-files", "-z"], cwd=root, text=True
    ).split("\0"))
    submitted = [
        lane / (name + ".md") for name in
        ("result", "magnetic_time", "fields", "disk_regularity", "rough", "rotation", "singular")
    ]
    new = [review / "definite.md", lane / "REVIEW.md"]
    existing = [path for path in new if path.is_file()]
    referee_files = {*new, Path(__file__).resolve()}
    assert all(str(path.relative_to(root)) in tracked for path in submitted)
    assert not subprocess.check_output(
        ["git", "diff", "--name-only", "6682553", "--", ":(glob)swarm/X165/*.py",
         ":(glob)swarm/X165/*.txt", "swarm/X165/REVIEW_1.md", "swarm/X165/result_1.md"], cwd=root
    )
    for group in (submitted, existing):
        targets = set()
        count = 0
        for path in group:
            for ref in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if "://" in ref:
                    continue
                name, _, anchor = ref.partition("#")
                dest = (path.parent / name).resolve() if name else path
                assert dest.is_file(), (path, ref)
                if dest not in referee_files:
                    assert str(dest.relative_to(root)) in tracked, (path, ref)
                    targets.add(dest)
                if re.fullmatch(r"L\d+(?:-L?\d+)?", anchor):
                    assert max(map(int, re.findall(r"\d+", anchor))) <= len(
                        dest.read_text().splitlines()
                    ), (path, ref)
                count += 1
        print(len(group), "notes,", count, "relative links,", len(targets), "distinct tracked sources")


def replay():
    with tempfile.TemporaryDirectory(dir=review) as folder:
        for path in lane.glob("*.py"):
            shutil.copyfile(path, Path(folder) / path.name)
        for name in "direct modes residue high_spin ordinary norm examples helix".split():
            start = time.monotonic()
            output = subprocess.check_output(
                [sys.executable, "-u", str(Path(folder) / (name + ".py"))], cwd=root
            )
            assert output == (lane / (name + ".txt")).read_bytes(), name
            print(name, "matched in %.2f s" % (time.monotonic() - start), flush=True)


if __name__ == "__main__":
    check_sources()
    if "--replay" in sys.argv:
        replay()
    print("PASS")
