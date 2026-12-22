"""From the repository root run swarm/sw run X338 swarm/X338/check_text.py."""
from pathlib import Path
import re
import subprocess
import sys
import tarfile

root = Path("lean-pressure")
sys.path.insert(0, str(root))
import check

base = "022611c18aff0e090de547e48bba0f1b0f27d849"
# Skip quoted strings and character literals. Keep all non-comment bytes,
# including whitespace, and distinguish line, doc, module and block comments.
token = re.compile(r'''--[^\n]*|/-|"(?:\\.|[^"\\])*"|(?<![\w'!?.])'(?:\\[^']{1,8}|[^\\'\n])' ''',
                   re.VERBOSE | re.DOTALL)
block = re.compile(r"/-|-/")


def stripped(data):
    s = data.decode("utf-8")
    out, start, i = [], 0, 0
    while m := token.search(s, i):
        i = m.end()
        if s[m.start()] in "\"'":
            continue
        out.append(s[start:m.start()])
        if m[0] == "/-":
            out.append(s[m.start():i+1] if s[i] in "!-" else "/-")
            depth = 1
            while depth:
                marker = block.search(s, i)
                assert marker, "unterminated block comment"
                depth += 1 if marker[0] == "/-" else -1
                i = marker.end()
        else:
            out.append("--")
        start = i
    return out + [s[start:]]


if not __debug__:
    raise SystemExit("Run with assertions enabled")
files = check.project_files(root)
rows, problems = check.read_register(root)
assert not problems, problems
frozen = {f for f, r in rows.items() if r["state"] == "frozen"}
old_register = subprocess.check_output(["git", "show", base + ":lean-pressure/STATEMENTS.md"], text=True)
assert frozen == {line.split("|")[1].strip(" `") for line in old_register.splitlines()
                  if line.startswith("| `QS/") and line.split("|")[5].strip().startswith("frozen ")}
current = subprocess.check_output(
    ["git", "ls-files", "-co", "--exclude-standard", "*.lean"], cwd=root, text=True)
paths = set(current.splitlines())
assert set(files) <= paths
changed, seen = [], set()
with subprocess.Popen(["git", "archive", base + ":lean-pressure"], stdout=subprocess.PIPE) as git:
    with tarfile.open(fileobj=git.stdout, mode="r|") as archive:
        for entry in archive:
            f = entry.name
            if not f.endswith(".lean"):
                continue
            old = archive.extractfile(entry).read()
            new = (root / f).read_bytes()
            assert stripped(old) == stripped(new), f
            if old != new:
                assert f not in frozen, f
                changed.append(f)
            seen.add(f)
    git.stdout.read()
assert git.returncode == 0
assert paths == seen, paths ^ seen
assert frozen <= seen and len(frozen) == 192
print("Compared with", base)
print(len(files), "project files and", len(seen)-len(files), "auxiliary Lean files, same paths and code")
print(len(frozen), "frozen files byte-identical")
print(len(changed), "comment-only changes")
for f in changed:
    print(" ", f)

# Package check, steps 1 and 2. Require matching hashes even on draft rows.
assert set(rows) == {f for f in files if check.dir_class(f) in check.REGISTERED}
sources = 0
for f, row in rows.items():
    assert check.sha256(root / f) == row["sha"], f
    if check.dir_class(f) == "Data":
        with (root / f).open() as fp:
            for path, digest in re.findall(r"^(\S+\.\w+) ([a-f0-9]{64})", fp.read(5000), re.M):
                assert check.sha256(path) == digest, (f, path)
                sources += 1
print("Step 1 passed,", len(rows), "register hashes and", sources, "embedded digests match", flush=True)
hits = check.forbidden(root, files)
assert not hits, hits
print("Step 2 passed,", len(files), "files, 0 forbidden hits")
