"""Referee: rebuild bench.py's typed Mid and RawTangent from 9efd254 and diff them with production at 2df7ddd."""
import difflib, hashlib, re, subprocess
def show(rev, p): return subprocess.check_output(["git", "show", f"{rev}:lean-pressure/{p}"], text=True)
for name in ("Mid", "RawTangent"):
    p = f"QS/Data/TransverseInv{name}.lean"
    original = show("9efd254", p)
    exp = re.sub(r'\^ (\d+)', r'^ (\1 : ℕ)', original)
    typed = re.sub(r'\((-?\d+(?:/\d+)?)\)', r'(\1 : F)', exp)
    typed = re.sub(r'(?<![\w/^-])(\d+) \*', r'(\1 : F) *', typed)
    prod = show("2df7ddd", p)
    print(name, hashlib.sha256(typed.encode()).hexdigest()[:12], "production", hashlib.sha256(prod.encode()).hexdigest()[:12])
    d = [l for l in difflib.unified_diff(typed.splitlines(), prod.splitlines(), lineterm="", n=0) if not l.startswith(("---", "+++"))]
    print(" diff lines:", len(d)); [print("  ", l[:200]) for l in d[:12]]
