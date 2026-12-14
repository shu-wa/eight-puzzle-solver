import unittest

from main import goalstate, nextmoves, solver


class SolverTest(unittest.TestCase):
    def test_solved(self):
        self.assertEqual(solver(goalstate), [])

    def test_two_moves(self):
        start = [1, 2, 3, 4, 5, 6, 0, 7, 8]
        self.assertEqual(solver(start), [[1, 2, 3, 4, 5, 6, 7, 0, 8], goalstate])

    def test_thirty_one_moves(self):
        start = [8, 6, 7, 2, 5, 4, 3, 0, 1]
        path = solver(start)
        self.assertEqual(len(path), 31)
        self.assertEqual(path[-1], goalstate)
        for before, after in zip([start, *path], path):
            self.assertIn(after, nextmoves(before))

    def test_invalid_or_unsolvable(self):
        self.assertIsNone(solver([0] * 9))
        self.assertIsNone(solver([2, 1, 3, 4, 5, 6, 7, 8, 0]))
