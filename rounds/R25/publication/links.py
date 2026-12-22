"""Check relative Markdown links and heading fragments with no network access."""
from project import *
from urllib.parse import unquote
from functools import lru_cache
import sys
import unicodedata

@lru_cache(None)
def anchors(f):
    result=set()
    for line in f.read_text().splitlines():
        if not re.match(r'^#{1,6}\s',line): continue
        title=re.sub(r'^#+\s+|\s+#+$','',line.strip())
        title=re.sub(r'\[([^\]]*)\]\([^)]+\)',r'\1',title)
        fragment=''.join(c for c in title.lower() if c in ' _-' or unicodedata.category(c)[0] in 'LMN').replace(' ','-')
        name=fragment
        i=1
        while name in result:
            name=f'{fragment}-{i}'
            i+=1
        result.add(name)
    return result

def check(partial=False):
    docs=[f for d in ['statements','gen'] for f in (ROOT/d).rglob('*.md')]+list(ROOT.glob('*.md'))
    problems=targets=fragments=deferred=0
    for p in sorted(docs):
        s=p.read_text()
        if p.parent.name=='statements':
            for folder in ['Statements','Proofs']:
                assert f'../QS/{folder}/{p.stem}.lean' in s,p
        assert s.count('$$')%2==0,p
        if re.search(r'(?m)^ *\[[^]]+\]: |<https?://|<a[ \n]',s):
            raise ValueError(f'Additional link syntax in {p}')
        for match in re.finditer(r'\]\(([^)]*)\)',s):
            name=unquote(match[1].strip())
            file,_,anchor=name.partition('#')
            dest=(p.parent/file).resolve() if file else p.resolve()
            if partial and not dest.exists() and dest in (ROOT/'PROOF.md',ROOT/'gen/README.md'):
                deferred+=1
                continue
            targets+=1
            if anchor: fragments+=1
            if not dest.is_relative_to(ROOT) or not dest.exists() or (anchor and (not dest.is_file() or anchor not in anchors(dest))):
                print(p.relative_to(ROOT),s[:match.start()].count('\n')+1,name)
                problems+=1
    print(f'{len(docs)} Markdown files. Checked {targets} local targets including {fragments} fragments. {problems} unresolved. {deferred} deferred.')
    return problems
if __name__=='__main__': sys.exit(int(bool(check('--partial' in sys.argv))))
