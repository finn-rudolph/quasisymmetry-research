# Last updated 2026-11-24 19:54 by M90 (Claude Opus 5.5)
"""Apply a unified diff (a/ b/ paths, as swarm/M90/gen_solve.patch) to copies of the files, without git or `patch`
(neither is available to lanes), and compare with expected results or write the patched files.
usage: apply_check.py PATCH ORIG_ROOT WANT_ROOT      prints '<file> OK' or '<file> MISMATCH' per file
Every context and removed line must match the original exactly (AssertionError otherwise)."""
import re
import sys


def apply(patch_text, read):
    """{path: patched text} for every file in the patch; read(path) gives the original text."""
    pl = patch_text.split("\n")
    files, order, i = {}, [], 0
    is_header = lambda k: pl[k].startswith("--- a/") and k + 1 < len(pl) and pl[k + 1].startswith("+++ b/")
    while i < len(pl):
        if is_header(i):
            cur = pl[i + 1][6:]
            files[cur] = {"lines": read(cur).split("\n"), "res": [], "pos": 0}
            order.append(cur)
            i += 2
            continue
        m = re.match(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", pl[i])
        if m:
            f = files[cur]
            start = int(m.group(1)) - 1
            f["res"].extend(f["lines"][f["pos"]:start])
            f["pos"] = start
            i += 1
            while i < len(pl) and pl[i][:1] in (" ", "-", "+", "\\") and not is_header(i):
                t = pl[i]
                if t[:1] in (" ", "-"):
                    assert f["lines"][f["pos"]] == t[1:], (cur, f["pos"] + 1, t)
                    if t[:1] == " ":
                        f["res"].append(t[1:])
                    f["pos"] += 1
                elif t[:1] == "+":
                    f["res"].append(t[1:])
                i += 1
            continue
        i += 1
    return {p: "\n".join(files[p]["res"] + files[p]["lines"][files[p]["pos"]:]) for p in order}


if __name__ == "__main__":
    patch, orig_root, want_root = sys.argv[1], sys.argv[2], sys.argv[3]
    got = apply(open(patch).read(), lambda f: open(orig_root + "/" + f).read())
    bad = 0
    for f, text in got.items():
        ok = text == open(want_root + "/" + f).read()
        bad += not ok
        print(f, "OK" if ok else "MISMATCH")
    sys.exit(1 if bad else 0)
