# Last updated 2026-11-27 02:11 by X47
"""Convention-independent SCC block decomposition of the Cramer minor."""
import argparse
from collections import Counter
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components,maximum_bipartite_matching
from detinitial import entries

if __name__=='__main__':
    n,A=entries(sys.argv[1],Path(sys.argv[2]))
    rows,cols=map(np.array,zip(*((i,j) for i,j,p in A)))
    M=csr_matrix((np.ones(len(A)),(rows,cols)),shape=(n,n))
    match=maximum_bipartite_matching(M,perm_type='row')
    assert len(set(match))==n and min(match)>=0
    G=csr_matrix((np.ones(len(A)),(rows,match[cols])),shape=(n,n))
    count,labels=connected_components(G,directed=True,connection='strong')
    print('SCC count',count,'sizes',sorted(Counter(Counter(labels).values()).items()),flush=True)
    p=Path(sys.argv[3])
    np.savez(p,labels=labels,match=match)
