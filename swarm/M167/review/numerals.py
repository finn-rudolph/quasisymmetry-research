"""Referee: rewrite a generated kernelrec file with ordinary numerals instead of raw literals
(`(-112, 856846)` for `(Int.negSucc (nat_lit 111), nat_lit 856846)`), to test the lane's claim that raw literals
remove the typeclass-inference cost of the data. Usage: python3 numerals.py <in.lean> <out.lean>"""
import re
import sys
s = open(sys.argv[1]).read()
def rep(m):
    c = int(m.group(2)) if m.group(1) == "Int.ofNat" else -int(m.group(2)) - 1
    return f"({c}, {m.group(3)})"
t, n = re.subn(r"\((Int\.ofNat|Int\.negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)", rep, s)
open(sys.argv[2], "w").write(t)
print(n, "terms rewritten")
