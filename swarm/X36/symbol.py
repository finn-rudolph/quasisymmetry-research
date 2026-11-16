"""Exact invariant Cartesian MHS top symbols for X32.

Read-only Cart descriptors are accepted as an argument.  Importing this
module neither constructs a model nor executes a run.  Every permitted
level-L coefficient is retained, including both profile coefficients.
"""
from fractions import Fraction

import numpy as np
from flint import fmpq, fmpq_mat


def rational(value):
    """Convert rational-looking scalars without a binary float round trip."""
    if isinstance(value, fmpq):
        return value
    value = Fraction(str(value))
    return fmpq(value.numerator, value.denominator)


def parity(monomial):
    return (monomial[1] + monomial[2]) % 2


def invariant_column(S, descriptor):
    kind, level, component, index = descriptor
    if kind == 'p':
        return parity(S.R.mons[index]) == 0
    if kind == 'B':
        return parity(S.R.mons[index]) == int(component == 0)
    return True


def invariant_row(S, descriptor):
    kind, level, component, index = descriptor
    wanted = int(component == 0) if kind == 'E1' else 1
    return parity(S.R.mons[index]) == wanted


def invariant_masks(S):
    return (np.array([invariant_column(S, c) for c in S.cols], dtype=bool),
            np.array([invariant_row(S, r) for r in S.rows], dtype=bool))


def invariant_symbol(S, level, c=1):
    """Return ``ri, ci, A, augmented_rref, pivot_columns`` over Q.

    Base normalization is B0=e_z, dp0=e_x, C0=c, hence u0=(0,-1,c).
    A includes ALL invariant rows, including the equation syzygies.
    If M is the augmented RREF of [A|I], then M[:,:nc]=T*A and
    M[:,nc:]=T.  The final rows are the complete symbol cokernel.
    Level >= 3 is the intended use; the same linear formula also works
    at level 2, where the nonzero inhomogeneous forcing is separate.
    """
    if level < 2:
        raise ValueError('The homogeneous MHS top symbol starts at level 2')
    c = rational(c)
    cm, rm = invariant_masks(S)
    ri = np.flatnonzero((S.rowlev == level) & rm)
    ci = np.flatnonzero((S.collev == level) & cm)
    row_index = {(S.rows[r][0], S.rows[r][2], tuple(S.R.mons[S.rows[r][3]])): i
                 for i, r in enumerate(ri)}
    nr, nc = len(ri), len(ci)
    entries = [[fmpq(0) for _ in range(nc)] for _ in range(nr)]

    def add(kind, component, monomial, column, value):
        if not value:
            return
        key = kind, component, tuple(monomial)
        if key not in row_index:
            raise AssertionError(('symbol term has forbidden parity', key))
        entries[row_index[key]][column] += value

    def derivative(kind, component, monomial, column, axis, scale):
        if monomial[axis]:
            m = list(monomial)
            m[axis] -= 1
            add(kind, component, m, column, scale * monomial[axis])

    for j, column in enumerate(ci):
        kind, _, component, index = S.cols[column]
        if kind == 'p':
            derivative('E3', 0, S.R.mons[index], j, 2, 1)
        elif kind == 'B':
            m = S.R.mons[index]
            derivative('E2', 0, m, j, component, 1)
            if component == 0:
                derivative('E1', 1, m, j, 2, 1)
                derivative('E1', 2, m, j, 1, -1)
                add('E3', 0, m, j, 1)
            elif component == 1:
                derivative('E1', 0, m, j, 2, -1)
                derivative('E1', 2, m, j, 0, 1)
            else:
                derivative('E1', 0, m, j, 1, 1)
                derivative('E1', 1, m, j, 0, -1)
                derivative('Q', 0, m, j, 1, -2)
                derivative('Q', 0, m, j, 2, 2*c)
        elif kind == 'd':
            add('E1', 2, (level - 2, 0, 0), j, 1)
        elif kind != 'c':
            raise ValueError(('unknown coefficient kind', kind))
        # c_(L-1) first enters E1 at degree L-1: its top column is zero.

    A = fmpq_mat(entries)
    augmented = fmpq_mat([row + [fmpq(int(i == j)) for j in range(nr)]
                          for i, row in enumerate(entries)])
    M, _ = augmented.rref()
    pivots = []
    for i in range(nr):
        for j in range(nc):
            if M[i, j]:
                pivots.append(j)
                break
        else:
            break
    if c and level >= 3:
        assert nc - len(pivots) == level // 2 + 5, (
            'unexpected invariant symbol kernel', level, nc, len(pivots), c)
    return ri, ci, A, M, pivots


# Concise alternate spelling convenient for model classes.
symbol = invariant_symbol
