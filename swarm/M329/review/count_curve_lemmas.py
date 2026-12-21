#!/usr/bin/env python3
"""Referee check of NL2b §5.4 'about 600 lemmas ... stated for u : Curve': count theorem/lemma/def commands in the
modules of the new route that name Curve (the lane's map.py set), and those in modules with a Curve-typed variable.
usage: swarm/sw run M329 swarm/M329/review/count_curve_lemmas.py"""
import re
src = open('swarm/M329/scan/map.py').read().split("HEAVY = 1000.0")[0]
g = {}
exec(compile(src, 'map_head', 'exec'), g)
S = g['names_curve'] & g['new25']
cmd = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable )*(theorem|lemma|def|abbrev|structure|instance)\b', re.M)
var = re.compile(r'variable\b[^\n]*\b(?:u|v|w)\s*:\s*(?:Curve|EndPlace)\b')
tot = withvar = cmds_var = 0
for m in S:
    s = g['strip'](g['src'][m])
    n = len(cmd.findall(s))
    tot += n
    if var.search(s):
        withvar += 1
        cmds_var += n
print(f'{len(S)} modules name Curve (new route); {tot} theorem/def commands in them; '
      f'{withvar} modules declare a Curve/EndPlace-typed variable, with {cmds_var} commands')
