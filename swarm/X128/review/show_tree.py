"""Print each certificate tree: the path constraints, leaf kind, rows and claimed faces."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
names = ['m','b','q']
def aff(v):
    s=[]
    for c,n in zip(v[:3],names):
        if c: s.append(f'{c:+d}{n}')
    if v[3] or not s: s.append(f'{v[3]:+d}')
    return ''.join(s)
def walk(node,path,depth=0):
    if 'split' in node:
        f=aff(node['split'])
        for rel,ch in zip(('<0','=0','>0'),node['children']):
            walk(ch,path+[f+rel],depth+1)
        return
    if 'empty' in node:
        print('  EMPTY', ' & '.join(path)); return
    print('  LEAF', node['label'],'|',node['kind'],'|',' & '.join(path))
    for r,f in node['faces'].items():
        print('      ',r,'top',f['top'],'face',f['face'][:150])
for mode in sys.argv[1:] or ['regular','iiX','iiSpin','fast','C','D','polar']:
    c=json.loads((HERE/f'cert_{mode}.json').read_text())
    print(mode)
    walk(c['tree'],[])
