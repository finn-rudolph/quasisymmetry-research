#!/usr/bin/env python3
"""Referee's fault injection for the M91 master suite (swarm/M91/REVIEW.md, verdict 1).
Usage (about 75 s; expect RESULT: FAIL with 25 failures, all in the nine cases below, `review/suite_fault.txt`):
  SW_MEM_GB=2 swarm/sw run M91 -m qslib.msolve suite --test swarm/M91/review/fault_msolve.py
The wrapper: a 'master' that runs the real ws build and then corrupts a few
chosen answers silently (well-formed output, right header length), each a different kind of wrong build:
  F1 near-unit (ptk1, 1 zero left) answered [1] under -l 44         F6 -g 1 at the 31-bit prime answered [1]
  F2 one coefficient of the 338-vdim pipeline basis off by one       F7 a parser pin changed (like-terms refused)
  F3 nondeterminism: the 2nd -t 4 run of bez_2223 off by one         F8 -P 1 with guards answered 'no solution'
  F4 -e 3 with master's default elim-drl: one basis element dropped  F9 over Q: one rational coefficient off
  F5 positive-dimensional leading ideal (pcross L9 base): one monomial dropped
"""
import os
import re
import subprocess
import sys

REAL = os.path.expanduser("~/opt/msolve-master-ws/bin/msolve")
args = sys.argv[1:]
if args[:1] in (["-V"], ["-h"]):
    os.execv(REAL, [REAL] + args)
inp = args[args.index("-f") + 1] if "-f" in args else ""
out = args[args.index("-o") + 1] if "-o" in args else ""
tag = os.path.basename(out)

if inp.endswith("/test/like-terms.bad.ms"):                                     # F7
    sys.exit(1)
rc = subprocess.call([REAL] + args)
if rc != 0 or not out:
    sys.exit(rc)
text = open(out).read()


def body(t):
    head, _, rest = t.partition("#---\n[")
    head2, _, rest2 = rest.partition("#---\n[")
    if rest2:                                    # two '#---' blocks: header ends at the second
        return t[: len(t) - len(rest2) - 1], rest2
    return t[: len(t) - len(rest) - 1], rest


def elements(t):
    pre, b = body(t)
    b = b.rstrip()
    assert b.endswith("]:"), t[-200:]
    return pre, [e.strip() for e in re.split(r",\s*\n", b[:-2])]


def write(pre, els, kind):
    pre = re.sub(r"#length of basis:\s+\d+ elements?", "#length of basis:      %d element%s" % (
        len(els), "" if len(els) == 1 else "s"), pre)
    with open(out, "w") as fh:
        fh.write(pre + "[" + ",\n".join(els) + "]:\n")


def bump(e, char):
    """add 1 to the last integer coefficient of an element (mod char)"""
    m = list(re.finditer(r"(?<![\^\d/])(\d+)(?=\*|$)", e))
    if not m:
        m = list(re.finditer(r"(\d+)$", e))
    x = m[-1]
    v = int(x.group(1)) + 1
    if char:
        v %= char
        v = v or 2
    return e[: x.start(1)] + str(v) + e[x.end(1):]


char = int(re.search(r"#field characteristic:\s*(\d+)", text).group(1)) if "#field characteristic" in text else 0
if tag.startswith("ptk1_n3k12_65521__g2-l44__test"):                           # F1
    pre, els = elements(text)
    write(pre, ["1"], "g2")
elif tag.startswith("m61_an9_35__g2__test"):                                   # F2
    pre, els = elements(text)
    els[-1] = bump(els[-1], char)
    write(pre, els, "g2")
elif tag == "bez_2223_65521__g2-t4-x2__test__d__1.out":                        # F3
    pre, els = elements(text)
    els[0] = bump(els[0], char)
    write(pre, els, "g2")
elif tag == "ptk_n4k20_65519__e3__test__d__0.out":                             # F4
    pre, els = elements(text)
    write(pre, els[1:], "g2")
elif tag.startswith("pcross_L9_base_65521__g1__test"):                         # F5
    pre, els = elements(text)
    write(pre, els[:-1], "g1")
elif tag.startswith("pt1_n4d3_2147483629__g1__test"):                          # F6
    pre, els = elements(text)
    write(pre, ["1"], "g1")
elif tag.startswith("ptkg_n3k12_65521__P1__test"):                             # F8
    with open(out, "w") as fh:
        fh.write("[-1]:\n")
elif tag.startswith("q_bez_222__g2__test"):                                    # F9
    pre, els = elements(text)
    els[-1] = bump(els[-1], 0)
    write(pre, els, "g2")
sys.exit(0)
