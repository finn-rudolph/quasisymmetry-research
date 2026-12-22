"""Check paths in code spans, generator docstrings and Lean comments, and module names.
Also check the index of generated tables. Does not search the build directories.
"""
from public_text import *
import fnmatch
from urllib.parse import unquote
from functools import lru_cache

paths={str(f.relative_to(ROOT)) for f in files()}
base={Path(p).name for p in paths}
separator='| **Original writer, absent here** | **Tables supplied as Lean source** |'
producers={w for w in re.findall(r'\x60([A-Za-z0-9_]+\.py)\x60',(ROOT/'gen/README.md').read_text().split(separator)[1])}

seen=collections.Counter()
def expand(s):
    m=re.search(r'\{([\w,]+)\}',s)
    if m is None:yield s
    else:
        for i in m[1].split(','):
            yield from expand(s[:m.start()]+i+s[m.end():])

@lru_cache(None)
def valid(path,folder):
    def ok(p):
        if '/' not in p and p in base:return True
        if p in paths:return True
        rel=ROOT/folder/p
        if rel.resolve().is_relative_to(ROOT) and rel.is_file():return True
        if '*' in p:
            return bool(fnmatch.filter(paths if '/' in p else base,p))
        return False
    return all(ok(p) for p in expand(path))

def inspect():
    problems=collections.defaultdict(list)
    for k,t in flat_text():
        p,i=k.rsplit(':',1)
        for m in re.finditer(r'(?<![\w$#-])(?:[A-Za-z0-9._{},*/?-]+)\.(?:lean|py|md|sh|json|tex)\b',t):
            path=m.group().lstrip('*,')
            # The --small switch creates this new file. replay.py tested the
            # write and compared the result with the archived script.
            if p=='gen/conic_shapes.py' and path=='FifthShapeTwo.lean':
                assert t==path
                seen['optional output filenames']+=1
                continue
            if path in producers:
                seen['supplied-only producer names']+=1
                continue
            if path in {'.lean','.py','.md','*.lean','*.md','*.py'}:continue
            if valid(path,str(Path(p).parent)):
                seen['source paths and filenames']+=1
            else:
                problems[path].append(k)
        for m in re.finditer(r'\bQS\.(?:Lib|Proofs|Defs|Data|Statements)\.[\w*]+',t):
            path=m.group().replace('.','/')+'.lean'
            # The writers concatenate a module suffix at runtime. Verify the
            # prefix here. compare.py checks every resulting Lean import.
            if p.startswith('gen/') and m.group() in {
                'QS.Proofs.MixedArc','QS.Proofs.Transverse','QS.Proofs.TransverseAlg',
                'QS.Proofs.TransverseEnd','QS.Proofs.TransverseInv'}:
                path=path[:-5]+'*.lean'
                seen['constructed import prefixes']+=1
            if valid(path,''):
                seen['module names']+=1
            else:
                problems[path].append(k)
    for path,sources in sorted(problems.items()):print(path,len(sources),' '.join(sources[:4]))
    for k,v in sorted(seen.items()):print(k,v)
    if problems:print(len(problems),'distinct unresolved paths or module names')
    else:print('PASS: all literal references resolve or name explicitly documented producers.')
    return problems

if __name__=='__main__':sys.exit(int(bool(inspect())))
