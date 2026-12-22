"""Iterate public text independent of the edits and the staged working files."""
from compare import *
import ast, io, tokenize

def files():
    for path in sorted(ROOT.iterdir()):
        if path.name in {'.agents','.aws','.codex','.git','.lake'}: continue
        if path.is_file(): yield path
        else:
            assert path.name in {'gen','QS','statements'} and not path.is_symlink(),path
            yield from sorted(f for f in path.rglob('*') if f.is_file())

def pytext(s):
    # Include every string literal, since some printed strings are Lean documentation.
    for token in tokenize.generate_tokens(io.StringIO(s).readline):
        if token.type==tokenize.COMMENT:yield token.start[0],token.string
    for node in ast.walk(ast.parse(s)):
        if isinstance(node,ast.Constant) and isinstance(node.value,str):
            yield node.lineno,node.value

def leantext(s):
    last=0
    line=1
    for a,b in comments(s):
        line+=s.count('\n',last,a)
        last=a
        yield line,s[a:b]

def text_frags(f,s):
    if f.suffix=='.lean':yield from leantext(s)
    elif f.suffix=='.py':yield from pytext(s)
    elif f.suffix=='.md':
        for m in re.finditer(r'(?:\A|\n\n+)(.+?)(?=\n\n|\Z)',s,re.S):
            yield s.count('\n',0,m.start(1))+1,m.group(1)
    else:return

def flat_text():
    for p in files():
        for n,s in text_frags(p,p.read_text()):
            t=' '.join(s.split())
            if t:yield str(p.relative_to(ROOT))+':'+str(n),t
if __name__=='__main__':
    for name,value in flat_text():print(name,value,sep='\t')
