import os, re, sys, subprocess
root = sys.argv[1] if __name__ == "__main__" else "."
def imports(mod):
    p = os.path.join(root, *mod.split('.')) + '.lean'
    out = []
    for line in open(p):
        m = re.match(r'\s*(?:public\s+)?(?:meta\s+)?import\s+(\S+)', line)
        if m and m.group(1).startswith('QS.'):
            out.append(m.group(1))
    return out
def closure(starts):
    seen = set(); st = list(starts)
    while st:
        m = st.pop()
        if m in seen: continue
        seen.add(m); st.extend(imports(m))
    return seen
if __name__ == '__main__':
    for m in sorted(closure(sys.argv[2:])):
        print(m)
