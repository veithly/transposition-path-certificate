import random
import unittest
from fractions import Fraction
from itertools import combinations, permutations
from transposition_path_certificate import (
    exact_energy_terms, has_path_certificate, sorting_transpositions, swap_values,
    weakest_complete_pair,
)


class TestCertificate(unittest.TestCase):
    def test_all_small_paths(self):
        for k in range(8):
            for p in permutations(range(k)):
                s = sorting_transpositions(p)
                self.assertLessEqual(len(s), max(0,k-1))
                self.assertEqual(len(s), len(set(s)))
                for i,j in s:
                    self.assertLess(i,j)
                    p = swap_values(p,i,j)
                self.assertEqual(p, tuple(range(k)))

    def test_energy_against_pair_loop(self):
        r = random.Random(519)
        for k in range(5):
            ps = tuple(permutations(range(k)))
            for _ in range(45):
                f = {p:Fraction(r.randrange(-12,13),r.randrange(1,5)) for p in ps}
                w = {e:r.randrange(6) for e in combinations(range(k),2)}
                a,b = exact_energy_terms(k,w,f)
                self.assertEqual(a,sum((f[p]-f[q])**2 for p in ps for q in ps))
                self.assertEqual(b,2*len(ps)*sum(w[i,j]*(f[p]-f[swap_values(p,i,j)])**2
                    for i,j in w for p in ps))

    def test_certified_cases(self):
        r = random.Random(140)
        for k in range(2,7):
            ps = tuple(permutations(range(k)))
            for _ in range(30):
                f = {p:r.randrange(-50,51) for p in ps}
                w = {e:k//2+r.randrange(3) for e in combinations(range(k),2)}
                self.assertTrue(has_path_certificate(k,w))
                a,b = exact_energy_terms(k,w,f)
                self.assertLessEqual(a,b)

    def test_missing_edges_are_inconclusive(self):
        self.assertFalse(has_path_certificate(3,{(0,1):1,(0,2):1}))
        self.assertEqual(weakest_complete_pair(3,{(0,1):1,(0,2):1}),0)
        self.assertTrue(has_path_certificate(1,{}))

    def test_validation(self):
        with self.assertRaises(ValueError): sorting_transpositions((1,1))
        with self.assertRaises(ValueError): sorting_transpositions((True,0))
        with self.assertRaises(ValueError): weakest_complete_pair(3,{(2,0):1})
        with self.assertRaises(ValueError): weakest_complete_pair(3,{(0,1):-1})
        with self.assertRaises(ValueError): exact_energy_terms(8,{}, {})
        with self.assertRaises(ValueError): exact_energy_terms(2,{}, {(0,1):0})
        with self.assertRaises(ValueError): exact_energy_terms(1,{}, {(0,):1.0})
