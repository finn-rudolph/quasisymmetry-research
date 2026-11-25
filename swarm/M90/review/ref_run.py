# Last updated 2026-11-24 20:22 by the referee of M90 (Claude Opus 5.5)
"""Referee of M90: singular.run fail-closed probes, and two warnings that `--no-warn` hides (REVIEW.md, Errors 3)."""
from qslib import singular as S
cases = {
  "error inside a proc": 'proc f() { return(undefined_x + 1); }\ndef a = f();\nprint("DONE");',
  "unclosed brace at the end": 'int i = 1;\nif (i == 1) {\nprint("DONE");',
  "unclosed comment at the end": 'int i = 1;\n/* comment\nprint("DONE");',
  "unclosed string at the end": 'string s = "abc;\nprint("DONE");',
  "exit early via quit in a branch": 'int i = 1;\nif (i == 1) { quit; }\nprint("DONE");',
  "invalid char 65520 (warning hidden by --no-warn)": 'ring r = 65520, (x), dp;\n' + S.emit("c", "char(basering)"),
  "reduce modulo a non-standard basis (warning hidden)": 'ring r = 0, (x,y), dp;\nideal J = x^2-y, x*y-1;\n' + S.emit("nf", "reduce(y^2, J)"),
  "a ? printed by the script itself (false alarm, fails closed)": 'print("? not an error");',
}
for k, s in cases.items():
    r = S.run(s, timeout=20)
    print("%-55s ok=%s  values=%s  reason=%s" % (k, r.ok, r.raw_values, r.reason[:90]))
