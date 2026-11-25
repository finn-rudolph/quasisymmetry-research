"""Apply a unified diff to copies of the files (no `patch` or git here) and compare with the expected results."""
import re, sys
def apply(patch_text, read):
    out, files, cur, lines, i = {}, {}, None, None, 0
    pl = patch_text.split("\n")
    while i < len(pl):
        ln = pl[i]
        if ln.startswith("--- a/") and pl[i + 1].startswith("+++ b/"):
            cur = pl[i + 1][6:]; lines = read(cur); res, pos = [], 0; out[cur] = (lines, res); i += 2; files[cur] = [res, pos]
            continue
        m = re.match(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", ln)
        if m:
            res, pos = files[cur]; start = int(m.group(1)) - 1
            res.extend(lines[pos:start]); pos = start; i += 1
            while i < len(pl) and pl[i][:1] in (" ", "-", "+", "\\") and not (pl[i].startswith("--- a/") and i + 1 < len(pl) and pl[i + 1].startswith("+++ b/")):
                t = pl[i]
                if t[:1] == " ":
                    assert lines[pos] == t[1:], (cur, pos, lines[pos], t); res.append(t[1:]); pos += 1
                elif t[:1] == "-":
                    assert lines[pos] == t[1:], (cur, pos); pos += 1
                elif t[:1] == "+":
                    res.append(t[1:])
                i += 1
            files[cur] = [res, pos]
            continue
        i += 1
    return {f: files[f][0] + out[f][0][files[f][1]:] for f in files}
patch, orig_root, want_root = sys.argv[1], sys.argv[2], sys.argv[3]
got = apply(open(patch).read(), lambda f: open(orig_root + "/" + f).read().split("\n"))
for f, lines in got.items():
    ok = "\n".join(lines) == open(want_root + "/" + f).read()
    print(f, "OK" if ok else "MISMATCH")
