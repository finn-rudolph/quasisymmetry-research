"""Negative tests of the lane's checker: each mutated certificate must be rejected.

The lane's check.py is imported unchanged; only the directory it reads the certificates from is replaced
by a scratch copy with one mutation.
"""
import copy, json, shutil, sys, tempfile, traceback
from pathlib import Path

LANE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LANE))
import check  # noqa: E402


def leaf(tree, label):
    if 'split' in tree:
        for ch in tree['children']:
            r = leaf(ch, label)
            if r is not None:
                return r
        return None
    return tree if tree.get('label') == label else None


def m_face(c):
    f = leaf(c['tree'], 'small pole, wall')['faces']['W']
    f['face'] = f['face'].replace('9*L^2*P/4', '8*L^2*P/4')


def m_top(c):
    f = leaf(c['tree'], 'subwall')['faces']['B']
    f['top'] = f['top'][:-1]


def m_split(c):
    c['tree']['split'][3] -= 1


def m_weight(c):
    f = leaf(c['tree'], 'derivative-spin tie')['faces']['F']
    w = next(w for w in f['comparisons'] if w)
    w[0][1] = str(int(w[0][1]) + 1)


def m_kind(c):
    lf = leaf(c['tree'], 'wall')
    lf['kind'] = 'exclude'
    lf['obstruction'] = '1'
    lf['nonzero'] = {'scalar': '1', 'factors': []}
    lf['identities'] = [{'power': 1, 'cofactors': {'S': '1'}}]


def m_strict(c):
    lf = leaf(c['tree'], 'subwall')
    lf['strict'] = {'P': [[0, '1']]}


def m_cofactor(c):
    lf = leaf(c['tree'], 'large quadrupole')
    ident = lf['identities'][0]
    k = next(iter(ident['cofactors']))
    ident['cofactors'][k] = '2*(' + ident['cofactors'][k] + ')'


def m_drop_leaf_to_empty(c):
    lf = leaf(c['tree'], 'unit pole, subwall')
    for key in list(lf):
        del lf[key]
    lf['hull'] = []
    lf['empty'] = [[0, '1']]


MUTATIONS = [('polar', m_face), ('regular', m_top), ('C', m_split), ('fast', m_weight),
             ('regular', m_kind), ('regular', m_strict), ('D', m_cofactor), ('polar', m_drop_leaf_to_empty)]

if __name__ == '__main__':
    results = []
    for mode, fn in MUTATIONS:
        tmp = Path(tempfile.mkdtemp())
        for f in LANE.glob('cert_*.json'):
            shutil.copy(f, tmp / f.name)
        c = json.loads((tmp / f'cert_{mode}.json').read_text())
        c2 = copy.deepcopy(c)
        fn(c2)
        assert c2 != c
        (tmp / f'cert_{mode}.json').write_text(json.dumps(c2))
        check.HERE = tmp
        try:
            check.main()
            outcome = 'ACCEPTED (bad)'
        except (AssertionError, Exception) as e:
            outcome = 'rejected: %s' % (type(e).__name__)
        shutil.rmtree(tmp)
        print('%-8s %-22s %s' % (mode, fn.__name__, outcome), flush=True)
        results.append(outcome.startswith('rejected'))
    print('all mutations rejected:', all(results))
