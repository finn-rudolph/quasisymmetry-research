"""Cross-check Markdown structure and math delimiters with local parsers."""
from project import *
from collections import Counter
import sys
import importlib.util
for p in ['mdurl','markdown_it','mistune']:
    if importlib.util.find_spec(p) is None:
        a=next((Path.home()/'.cache/uv/archive-v0').glob('*/'+p))
        sys.path.insert(0,str(a.parent))
from markdown_it import MarkdownIt
import mistune

def descendants(items):
    for item in items:
        yield item
        yield from descendants(item.get('children',[]))

def main():
    m=mistune.create_markdown(renderer='ast',plugins=['math','table','mistune.plugins.math.math_in_list','mistune.plugins.math.math_in_quote'])
    md=MarkdownIt('commonmark').enable('table')
    counts=Counter()
    docs=[*ROOT.glob('*.md'),*(ROOT/'statements').rglob('*.md'),*(ROOT/'gen').rglob('*.md')]
    for p in sorted(docs):
        s=p.read_text()
        want=re.findall(r'\]\(([^)]*)\)',s)
        items=md.parse(s)
        links=[k.attrGet('href') for t in items for k in (t.children or []) if k.type=='link_open']
        assert want==links,(p.name,len(want),len(links),set(want)-set(links))
        counts['links']+=len(links)
        counts['tables']+=sum(t.type=='table_open' for t in items)
        if p==ROOT/'gen/README.md':
            assert sum(t.type=='table_open' for t in items)==1
            assert sum(t.type=='tr_open' for t in items)==len([l for l in s.splitlines() if l.startswith('| ')])
        if p==ROOT/'PROOF.md':
            assert [t.info for t in items if t.type=='fence']==['mermaid']
        sections=list(descendants(m(s)))
        other=[t['attrs']['url'] for t in sections if t['type']=='link']
        assert other==want,(p.name,'second parser links:',len(want),len(other),set(want)-set(other))
        math=[t for t in sections if t['type'] in {'inline_math','block_math'}]
        blocks=[t['raw'] for t in math if t['type']=='block_math']
        inline=[t['raw'] for t in math if t['type']=='inline_math']
        counts['math blocks']+=len(blocks)
        counts['inline formulas']+=len(inline)
        text=re.sub(r'^~~~[^\n]*\n.*?^~~~$', '', s, flags=re.S|re.M)
        text=re.sub(r'\x60[^\x60]*\x60','',text)
        literalblocks=re.findall(r'\$\$(.*?)\$\$',text,re.S)
        literalinline=re.findall(r'\$([^$\n]+)\$',re.sub(r'\$\$.*?\$\$','',text,flags=re.S))
        def compact(eq):return re.sub(r'\s+',' ',eq).strip()
        assert list(map(compact,literalblocks))==list(map(compact,blocks)),(p.name,'display formula changed')
        assert literalinline==inline,(p.name,'inline formula changed',str(list((Counter(literalinline)-Counter(inline)).keys())[:2])[:100])
        assert sum(t.type=='heading_open' and t.tag=='h1' for t in items)==1,p
    print('PASS: markdown-it and Mistune parse all links. Mistune math expressions agree with source.',len(docs),'Markdown files,',dict(counts))
if __name__=='__main__':main()
