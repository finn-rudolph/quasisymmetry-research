"""Check the exact source changes made by the two steps, from the repository root."""
from pathlib import Path
import collections, re, subprocess

base='9efd254ba52b2c006d6f014624e377066fcb2d0c'
split='ca8c9d55f52d813b75cce3a7388dbdaa8db3872b'
def git(*args):
    return subprocess.check_output(['git',*args],text=True)
def source(rev,path):
    return git('show',rev+':'+path)
decl = re.compile(r'^(?:theorem|def|structure) [^\n]*\n(?:[ \t].*\n)*',re.M)
def blocks(rev):
    texts=[]
    for f in git('diff','--name-only',base,split,'--','lean-pressure/QS/').splitlines():
        if rev==base and f.endswith(('InvEquations.lean','InvConditions.lean')):
            continue
        texts.extend(decl.findall(source(rev,f)))
    return collections.Counter(texts)
old,new=blocks(base),blocks(split)
assert old==new
print('Split retained',sum(old.values()),'declaration blocks (header and consecutive indented lines).')

# Match only annotated numeric literals. Restore previous parentheses
# around fractions and negative integers. No other edits are allowed here.
typed=re.compile(r'\((-?\d+(?:/\d+)?) : (ℕ|ℝ|F|R)\)')
# The wC generator already parenthesized positive coefficients.
real_arg=re.compile(r'(f\.wC \(\(-?\d+(?:/\d+)?) : ℝ\)')
def erase(m):
    n=m[1]
    return n if n.isdigit() else '('+n+')'
def bare(src):
    return typed.sub(erase,real_arg.sub(r'\1)',src))
counts=collections.Counter()
changed=git('diff','--name-only',split,'--','lean-pressure/QS/').splitlines()
for p in changed:
    assert p.startswith('lean-pressure/QS/Data/Transverse')
    s=source(split,p)
    t=Path(p).read_text()
    assert bare(s)==bare(t),p
    c=collections.Counter(k for n,k in typed.findall(t))
    c.subtract(k for n,k in typed.findall(s))
    counts.update(c)
    print(Path(p).stem,*(c[k] for k in ['ℕ','ℝ','F','R']))
print(len(changed),'files equal after erasing annotations. Added counts',dict(counts))
