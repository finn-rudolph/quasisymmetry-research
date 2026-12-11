"""Portable row and group tables in the bijective monomial-code convention."""
import json
from math import lcm

from rows import HERE, NAMES, CNAMES, chart_rows, groups

def code(exponents):
    """A factor with index i appends digit i+1 in bijective base len(NAMES)."""
    n=0
    for i,e in enumerate(exponents):
        for _ in range(int(e)):
            n=n*len(NAMES)+i+1
    return n

def bundle(chart):
    rows,den=chart_rows(chart)
    tables={}
    for name in ('SFWAB' if chart=='Z' else 'FWB'):
        row=rows[name]
        scale=lcm(*(int(cf.q) for _,cf in row.terms()))
        monomials=[[int(scale*cf),code(ex)] for ex,cf in row.terms()]
        support=groups(chart)[name]
        tables[name]={'one_over_scale':scale,'terms':sorted(monomials,key=lambda pair:pair[1]),
                      'extra_clearing':den.get(name,{}),
                      'groups':[[list(k),str(support[k])] for k in sorted(support)]}
    return {'chart':chart,'jet_alphabet':NAMES,'coefficient_alphabet':CNAMES,'rows':tables}

def verify(chart):
    calc=bundle(chart)
    assert json.loads((HERE/f'rows_{chart}.json').read_text())==calc
    print(chart,'terms/groups',[(n,len(v['terms']),len(v['groups'])) for n,v in calc['rows'].items()])

if __name__=='__main__':
    for ch in 'ZCD':
        (HERE/f'rows_{ch}.json').write_text(json.dumps(bundle(ch),separators=(',',':'))+'\n')
