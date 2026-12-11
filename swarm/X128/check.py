"""Replay the germ fan. No fan generation, LP, Groebner basis, or Singular."""
import json
import traceback
from collections import Counter
from rows import HERE, groups
from geometry import Cell,branch,poly,expr,chart
from algebra import same, check_closing
import link
import row_data

def check_face(cell,row,rec,stats):
    top=[tuple(key) for key in rec['top']]
    assert len(top)==len(set(top)) and top and set(top)<=row.keys()
    ref=top[0]
    for k,w in zip(sorted(row),rec['comparisons'],strict=True):
        diff=cell.vec(expr([a-b for a,b in zip(ref,k,strict=True)]))
        if k in top:
            assert not any(diff) and w==[]
        else:
            cell.verify(diff,w,True)
        stats['comparisons']+=1
    val=cell.on(poly(str(sum(row[k] for k in top))))
    assert same(val,poly(rec['face']))
    stats['faces']+=1
    return val

def walk(node,mode,extra,rows,stats):
    if 'split' in node:
        assert len(node['split'])==4 and all(type(i) is int for i in node['split'])
        f=expr(node['split'])
        for s,ch in zip((-1,0,1),node['children'],strict=True):
            walk(ch,mode,extra+[branch(f,s)],rows,stats)
        return
    cell=Cell(mode,extra,node['hull'])
    if 'empty' in node:
        cell.verify(cell.vec(0),node['empty'],True)
        stats['empty']+=1
    else:
        faces={n:check_face(cell,rows[n],part,stats) for n,part in node['faces'].items()}
        check_closing(node,cell,faces)
        stats[node['kind']]+=1
        print(' ',node['label'],node['kind'],''.join(faces))

def main():
    assert __debug__
    link.check()
    for ch in 'ZCD':
        row_data.verify(ch)
    stats=Counter()
    for mode in ('regular','iiX','iiSpin','fast','C','D','polar'):
        rows=groups(chart(mode))
        cert=json.loads((HERE/f'cert_{mode}.json').read_text())
        assert cert['mode']==mode
        print(mode,flush=True)
        walk(cert['tree'],mode,[],rows,stats)
    print('PASS',dict(sorted(stats.items())))

if __name__=='__main__':
    try:
        if not __debug__:
            raise RuntimeError('verification requires assertions')
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
