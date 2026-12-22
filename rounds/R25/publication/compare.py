"""Check the Lean export against Git, independently of any editing scripts.

Discard line comments and balanced (including nested) block comments, with
quoted text protected. Tokenize both sides and also require identical
nonblank code lines, including indentation, apart from trailing spaces.
This second, stricter check preserves the spelling of notation and internal
spacing even when Lean syntax extensions might group tokens differently.
"""
from project import *
from hashlib import sha1
import collections, itertools, sys

# The archived sources use ordinary strings and identifiers. Accept quoted
# identifiers, raw strings and escaped characters as well.
START = re.compile(r'--|/-|«|r#+"|"')
NEST = re.compile(r'/-|-/')
STRING = re.compile(r'"(?:[^"\\]|\\.)*"',re.S)
TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|«[^»]*»|[\w\u2070-\u209f\u0300-\u036f\']+|[^\s]',re.S)

def comments(s):
    """Yield start and exclusive end for each outer comment."""
    pos=0
    while hit:=START.search(s,pos):
        a=hit.start()
        mark=hit.group()
        if mark=='--':
            pos=s.find('\n',a)
            if pos<0: pos=len(s)
            yield a,pos
        elif mark=='/-':
            level=1
            pos=a+2
            while level:
                sub=NEST.search(s,pos)
                if sub is None: raise ValueError(f'comment left open at offset {a}')
                level+=1 if sub.group()=='/-' else -1
                pos=sub.end()
            yield a,pos
        elif mark=='"':
            quoted=STRING.match(s,a)
            if quoted is None: raise ValueError(f'string left open at offset {a}')
            pos=quoted.end()
        elif mark=='«':
            pos=s.index('»',a+1)+1
        else:
            end='"'+mark[1:-1]
            pos=s.index(end,hit.end())+len(end)

def strip_comments(s):
    pos=0
    parts=[]
    for a,b in comments(s):
        parts.extend((s[pos:a],' '))
        pos=b
    parts.append(s[pos:])
    return ''.join(parts)

def code(s):
    return '\n'.join(line for raw in strip_comments(s).split('\n') if (line:=raw.rstrip(' \t')))

def tokens(s):
    return (m.group() for m in TOKEN.finditer(s))

def git_files():
    raw=subprocess.check_output(['git','-C',str(MHD),'ls-tree','-rz',REV+':lean-pressure'])
    return {path:meta.split()[2] for item in raw.decode().strip('\0').split('\0') for meta,path in [item.split('\t',1)]}

def original(path,hashes):
    data=(SRC/path).read_bytes()
    blob=sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    if blob!=hashes[path]: raise ValueError(f'{path} does not match Git archive')
    return data.decode()

def check():
    archive()
    hashes=git_files()
    expected={f for f in hashes if (f.startswith('QS/') or f=='QS.lean') and f.endswith('.lean') and not f.startswith('QS/Tests/')}
    expected-={k.replace('.','/')+'.lean' for k in TEST_ONLY}
    actual={str(f.relative_to(ROOT)) for f in (ROOT/'QS').rglob('*') if f.is_file()}|{'QS.lean'}
    if expected!=actual: raise ValueError(f'Unexpected files {sorted(actual-expected)}. Missing {sorted(expected-actual)}')
    print(f'Comparing {len(actual):,} Lean files to {REV}:lean-pressure (original blobs verified against git ls-tree)',flush=True)
    total=changes=0
    perdir=collections.Counter()
    for path in sorted(expected):
        src=original(path,hashes)
        dest=(ROOT/path).read_bytes().decode()
        if src!=dest: changes+=1
        lhs=code(src)
        rhs=code(dest)
        # Compare streaming token lists. Never materialize the huge tables
        # as lists of tokens. Also compare code lines to preserve layout.
        for n,(x,y) in enumerate(itertools.zip_longest(tokens(lhs),tokens(rhs)),1):
            if x!=y: raise ValueError(f'{path} token {n}: {x!r} != {y!r}')
        if lhs!=rhs:
            for n,(x,y) in enumerate(itertools.zip_longest(lhs.splitlines(),rhs.splitlines()),1):
                if x!=y: raise ValueError(f'{path} code line {n}: {x!r} != {y!r}')
        total+=n
        perdir[str(Path(path).parent)]+=1
    print('  '+' · '.join(f'{k} {v:,}' for k,v in sorted(perdir.items())))
    print(f'PASS: {total:,} matching lexical tokens, 0 changed code lines. {changes:,} files differ only in comments or blank lines.')
    for path in BASE:
        assert original(path,hashes).replace('"qsPressure"','"quasisymmetry"')==(ROOT/path).read_text(),path
    print('PASS: toolchain, ignore file and Lake files unchanged except for the package name.')
    graph=deps(modules(ROOT))
    roots=set(graph)-set.union(*graph.values())
    assert reach(graph,roots)==set(graph)
    one=reach(graph,['QS.Proofs.Rigidity'])
    both=reach(graph,['QS.Proofs.Rigidity','QS.Proofs.Rigidity_witness'])
    statement=reach(graph,['QS.Statements.Rigidity'])
    assert (len(statement),len(one),len(both))==(9,4318,4332)
    print(f'PASS: all project imports resolve. {len(statement)} statement modules, {len(one):,} with proof, {len(both):,} with proof and witness.')

if __name__=='__main__': check()
