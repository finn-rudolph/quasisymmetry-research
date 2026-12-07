"""M147: transitive Uses/Assumes/Tools closure of the old (aaa52484) and new direct inputs of (N). Run from the repo root: python3 swarm/M147/check/closure.py"""
import re, subprocess, sys
def uses(i):
    out = subprocess.run(['swarm/sw','facts','show',i],capture_output=True,text=True).stdout
    body = out.split('- File:')[0]
    ids=set()
    for m in re.finditer(r'(Uses|Assumes|Tools):(.*?)(?:Files:|Verdicts:|Checked by:|\n- |$)', body, re.S):
        ids |= set(re.findall(r'\[([0-9a-f]{8})[\],]', m.group(2)))
    return ids
def closure(roots):
    seen=set(); stack=list(roots)
    while stack:
        i=stack.pop()
        if i in seen: continue
        seen.add(i); stack.extend(uses(i)-seen)
    return seen
new = closure(['a282cf5c','c398917b','8af2d63b','64f35a61','c0286807','bd5c8b3e'])
old = closure(['aaa52484'])
print('new closure size', len(new), 'old', len(old))
for x in ['4e61c220','9a2c8571','5c076437','d5aef20e','7f4c1a9f','90f798f4']:
    print(x, 'in new:', x in new, 'in old:', x in old)
print('old minus new:', sorted(old-new))
print('new minus old:', sorted(new-old))
