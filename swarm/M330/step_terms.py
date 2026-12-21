"""M330: integer terms (pairs) of the conversion steps' multipliers N and q*, and of all CPoly literals,
in a data file given as a path or as git REV:PATH. Usage: step_terms.py FILE..."""
import re
import subprocess
import sys

for arg in sys.argv[1:]:
    text = subprocess.run(['git', 'show', arg], capture_output=True, text=True, check=True).stdout \
        if ':' in arg else open(arg).read()
    pair = r'\(Int\.(?:ofNat|negSucc) \(nat_lit \d+\), nat_lit \d+\)'
    q = sum(len(re.findall(pair, m)) for m in re.findall(r'^def q\w+ : CPoly := (.*)$', text, re.M))
    n = sum(len(re.findall(pair, m)) for m in re.findall(r'^  N := (.*)$', text, re.M))
    h = sum(len(re.findall(pair, m)) for m in re.findall(r'^def hV\w+ : CPoly := (.*)$', text, re.M))
    allp = len(re.findall(pair, text))
    print(f'{arg}: N {n}, q {q}, hV {h}, steps {n + q + h}; all literals {allp}; bytes {len(text.encode())}')
