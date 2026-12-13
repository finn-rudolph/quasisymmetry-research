"""Check that reviewed source, links, graph citations and replay transcripts are tracked."""
from pathlib import Path
import re
import subprocess
import sys

def git(*args):
    return subprocess.check_output(['git', *args], text=True).strip()

def main():
    lane = Path("swarm/X140")
    root = Path(git("rev-parse", "--show-toplevel"))
    src = set(git("ls-tree", "-r", "--name-only", "19d7305", "--", str(lane)).splitlines())
    references = set("""rules/COMMON.md rules/REFEREE.md OPEN_QUESTIONS.md PROBLEM_STATEMENT.md
        lean/statements/N.md rounds/R21/aim.md rounds/R21/strategy/strategy.tex
        rounds/R19/N_to_physics.md swarm/X62/lane/result.md swarm/X10/theorem.md
        swarm/M145/hierarchy.md swarm/M145/REVIEW.md swarm/M147/composition.tex
        swarm/M147/REVIEW.md swarm/M156/composition.tex""".split())
    for path in (*sorted(src), str(lane / "REVIEW.md")):
        if not path.endswith(".md"):
            continue
        data = (root / path).read_text()
        for g in re.findall(r"\[([0-9a-f]{8})\]",data):
            references.add(f"knowledge/graph/{g}.md")
        for link in re.findall(r"\]\(([^)\s]+)\)",data):
            file = link.split('#')[0]
            if not file or file == "s-s_i":  # product of factors in individual.md, not a link
                continue
            target = ((root / path).parent / file).resolve()
            if target.is_dir():
                if not git("ls-files","--",str(target.relative_to(root))):
                    raise ValueError(link)
            else:
                references.add(str(target.relative_to(root)))
    targets=src | references
    seen=set(git("ls-files","--error-unmatch","--",*sorted(targets)).splitlines())
    if seen!=targets:
        raise ValueError(targets ^ seen)
    git("diff","--exit-code","19d7305","--",*sorted(targets))
    print("PASS",len(src),"files at reviewed revision, tracked and unchanged")
    print("PASS",len(references-src),"other tracked references, including",
          sum(path.startswith("knowledge/graph/") for path in references),"graph records")
    names=re.findall(r"^PASS ([^ ]+) \(",(root/lane/'review/replay.txt').read_text(),re.M)
    if len(set(names))!=30 or any(str(lane/(s+ext)) not in src for s in names for ext in (".py",".txt")):
        raise ValueError(names)
    print("PASS all 30 replayed script and transcript pairs are in git")

if __name__ == "__main__":
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        print("INCOMPLETE")
        sys.exit(3)
