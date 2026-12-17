"""Exact complete-edge variance certificate on finite permutations."""
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial


def swap_values(p, i, j):
    """Apply a transposition to the image values of p."""
    return tuple(j if x == i else i if x == j else x for x in p)


def sorting_transpositions(p):
    """Swaps, in chronological order, that sort p to identity.

    >>> sorting_transpositions((2, 0, 1))
    ((0, 2), (1, 2))
    """
    p = tuple(p)
    if any(type(i) is not int for i in p) or sorted(p) != list(range(len(p))):
        raise ValueError("not a permutation of 0..k-1")
    swaps = []
    for i in range(len(p)):
        j = p[i]
        if i != j:
            swaps.append((i, j))
            p = swap_values(p, i, j)
    return tuple(swaps)


def weakest_complete_pair(k, weights):
    """A missing edge has weight zero; the empty pair set has minimum zero."""
    if type(k) is not int or k < 0:
        raise ValueError("number of labels must be a nonnegative integer")
    for (i, j), w in weights.items():
        if not (type(i) is int and type(j) is int and 0 <= i < j < k):
            raise ValueError("invalid canonical edge")
        if type(w) is not int or w < 0:
            raise ValueError("weights must be nonnegative integers")
    return min((weights.get(e, 0) for e in combinations(range(k), 2)), default=0)


def has_path_certificate(k, weights):
    """Check the sufficient certificate 2*w_min >= k-1."""
    w = weakest_complete_pair(k, weights)
    return k < 2 or 2*w >= k-1


def exact_energy_terms(k, weights, values, *, max_labels=7):
    """Return the exact two sides of the ordered-edge inequality."""
    weakest_complete_pair(k, weights)
    if type(max_labels) is not int or max_labels < 0 or k > max_labels:
        raise ValueError("label count above the audit limit")
    ps = tuple(permutations(range(k)))
    if len(values) != len(ps) or any(p not in values for p in ps):
        raise ValueError("a function value is required for each permutation")
    if any(type(x) not in (int, Fraction) for x in values.values()):
        raise ValueError("expected integers or exact fractions")
    m = factorial(k)
    lhs = 2*(m*sum(x*x for x in values.values()) - sum(values.values())**2)
    rhs = 2*m*sum(w*sum((values[p]-values[swap_values(p,i,j)])**2 for p in ps)
                  for (i,j),w in weights.items())
    return lhs, rhs
