"""Measure the typeset width, in em, of the GitHub Markdown displays."""
from project import *
import os, sys
from tempfile import TemporaryDirectory
def formulas():
    docs=[ROOT/'README.md',ROOT/'PROOF.md',*(ROOT/'statements').glob('*.md'),*(ROOT/'gen').rglob('*.md')]
    for p in sorted(docs):
        s=p.read_text()
        for m in re.finditer(r'\$\$(.*?)\$\$',s,flags=re.S):
            yield p.relative_to(ROOT),s.count('\n',0,m.start())+1,m[1].strip()
def measure(eqs):
    src=r'''\documentclass[10pt]{article}
\usepackage{amsmath,amssymb}
\begin{document}
'''
    for n,(p,i,s) in enumerate(eqs):
        assert not re.search(r'\\(?:input|include|usepackage|write|read|special|openin|openout|directlua|catcode|newcommand|def)',s)
        src+=r'\setbox0\hbox{$\displaystyle '+s+r'$}'+'\n'+r'\typeout{MEASURE '+str(n)+r' \the\wd0}'+'\n'
    src+=r'\end{document}'+'\n'
    tmp=WORK/'working'
    tmp.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=tmp) as d:
        path=Path(d)/'width.tex'
        path.write_text(src)
        env=dict(os.environ,TMPDIR=d,TEXMFVAR=d,TEXMFCONFIG=d,TEXMFHOME=d,TEXMFCACHE=d,MKTEXPK='0')
        p=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-no-shell-escape',path.name],cwd=d,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        output=p.stdout.decode(errors='replace')
        if p.returncode:
            print(output[-1200:])
            raise SystemExit(p.returncode)
        values={int(i):float(u)/10 for i,u in re.findall(r'MEASURE (\d+) ([.\d]+)pt',output)}
        assert len(values)==len(eqs),(len(values),len(eqs))
        return values
if __name__=='__main__':
    eqs=list(formulas())
    values=measure(eqs)
    print(f'{len(eqs)} expressions parsed by pdfLaTeX. Widths at 10pt in em. Widest: {max(values.values()):.1f} em.')
    for i,w in sorted(values.items(), key=lambda row:-row[1]):
        p,n,s=eqs[i]
        if w>=(float(sys.argv[1]) if len(sys.argv)>1 else 39):print(f'{w:.1f} {p}:{n}', ' '.join(s.split())[:55])
