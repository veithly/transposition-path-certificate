# Transposition Path Certificate

Deterministic paths in the symmetric group, a sufficient weighted variance
certificate, and exact validation on small domains. No dependencies.

>>> from transposition_path_certificate import has_path_certificate, exact_energy_terms
>>> has_path_certificate(3, {(0, 1): 1, (0, 2): 1, (1, 2): 1})
True
>>> exact_energy_terms(2, {(0, 1): 1}, {(0, 1): 0, (1, 0): 2})
(8, 32)

Let D(i,j) be the sum over permutations of the squared change from swapping
image values i and j. Given an unordered edge weight w(i,j), we check

    sum_(σ,τ) (f(σ)-f(τ))² <= 2*|G|*sum_(i<j) w(i,j)*D(i,j).

Scan positions in increasing order and swap an incorrect image with the
correct one. No fixed position is disturbed; the smaller endpoint of each
swap equals the current position and no edge repeats. There are at most
k−1 swaps. Apply Cauchy–Schwarz to the telescoping difference and sum
over translates of each path. This gives the upper bound
|G|*(k−1)*sum_(i<j) D(i,j). Thus twice the smallest edge weight at
least k−1 certifies the inequality for every function. Failure of the
certificate is inconclusive.

Only the optional exact audit enumerates permutations, bounded by default
to seven labels. Values must be integers or Fraction instances. The
certificate takes quadratic time and constant additional storage.

Tests: python -m unittest; python -m doctest README.md transposition_path_certificate.py.
