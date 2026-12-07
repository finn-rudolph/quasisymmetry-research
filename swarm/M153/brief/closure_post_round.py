"""M153 brief writer: dependency closure of (N) after round 17's decisions (not yet in the graph).
Run from the repo root: python3 swarm/M153/brief/closure_post_round.py
Graph edges from `swarm/sw facts show` (Uses/Assumes/Tools, as in M147 check/closure.py), with these overrides:
- top layer = M147 composition: direct inputs a282cf5c, c398917b, 8af2d63b, 64f35a61, c0286807 (M147 REVIEW item A);
- a282cf5c (T at h_F != 0): threefold leaves 28d6e278, 669e3fa2, 5e09f856, 935284c5 replaced by X89's
  N = 0 (866bc8b6) with the dominance half of 5d4db2d5 (X89 REVIEW verdict 6); d5aef20e and 90f798f4 kept
  (pruning (a) inside (T) is open, M147 REVIEW open question 1);
- 5d4db2d5: dominance half only (X78 v1 or M148), uses bd5c8b3e (I) and beca9ab9 (K3);
- 866bc8b6: uses X88's rows and boundary (bd5c8b3e, beca9ab9), 64f35a61, c0286807.
"""
import re, subprocess
def raw_uses(i):
    out = subprocess.run(['swarm/sw','facts','show',i],capture_output=True,text=True).stdout
    title = out.splitlines()[0] if out else i
    body = out.split('- File:')[0]
    ids=set()
    for m in re.finditer(r'(Uses|Assumes|Tools):(.*?)(?:Files:|Verdicts:|Checked by:|\n- |$)', body, re.S):
        ids |= set(re.findall(r'\[([0-9a-f]{8})[\],]', m.group(2)))
    return title, ids
OVR = {
 'a282cf5c': {'bd5c8b3e','0e11e0c0','5d4db2d5','866bc8b6','d5aef20e','90f798f4'},
 '5d4db2d5': {'bd5c8b3e','beca9ab9'},
 '866bc8b6': {'bd5c8b3e','beca9ab9','64f35a61','c0286807'},
}
ROOTS = ['a282cf5c','c398917b','8af2d63b','64f35a61','c0286807']
seen={}; stack=list(ROOTS)
while stack:
    i=stack.pop()
    if i in seen: continue
    t,u = raw_uses(i)
    if i in OVR: u = OVR[i]
    seen[i]=(t,sorted(u)); stack.extend(x for x in u if x not in seen)
print('post-round closure of (N) via M147 top layer:', len(seen), 'facts')
for i,(t,u) in sorted(seen.items(), key=lambda kv: kv[1][0]):
    print(f'{i}  {t[:110]}\n          uses: {" ".join(u) if u else "-"}')
