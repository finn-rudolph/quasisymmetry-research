"""Optional replacement for copying an entire donor when scratch inodes are scarce.

Run in the extracted lean-pressure project. Only a private copy is written.
The standard Lake build checks freshness and supplies any missing files.
"""
from pathlib import Path
import re
import shutil
import sys
import traceback


def dependencies(root, roots):
    modules = set()
    todo = list(roots)
    while todo:
        module = todo.pop()
        if module in modules:
            continue
        if not re.fullmatch(r"QS(?:\.\w+)+", module):
            raise ValueError(module)
        path = root.joinpath(*module.split(".")).with_suffix(".lean")
        if not path.is_file():
            raise FileNotFoundError(path)
        modules.add(module)
        with path.open() as stream:
            for line in stream:
                if re.match(r"^\s*(?:(?:public|meta|private)\s+)*import\s", line):
                    todo.extend(re.findall(r"\bQS(?:\.\w+)+", line.split("--")[0]))
    return modules


def main():
    args = sys.argv[1:]
    dry = args[0] == "--dry"
    if dry:
        args = args[1:]
    root, donor = map(Path, args[:2])
    modules = dependencies(root, args[2:])
    if not modules:
        raise ValueError("No targets")
    cached = donor / ".lake/build"
    output = root / ".lake/build"
    if not (cached / "lib/lean/QS").is_dir():
        raise ValueError("No cached Lean artifacts")
    if not dry and output.exists():
        raise FileExistsError(output)
    count = size = 0
    for sub in ("lib/lean", "ir"):
        for module in sorted(modules):
            base = Path(sub).joinpath(*module.split("."))
            for src in (cached / base).parent.glob(base.name + ".*"):
                dst = output / base.parent / src.name
                if src.is_file():
                    size += src.stat().st_size
                    count += 1
                    if not dry:
                        dst.parent.mkdir(exist_ok=True, parents=True)
                        shutil.copy2(src, dst)
    print("Targets", args[2:], "closure", len(modules), "files", count, "bytes", size, "dry", dry)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
