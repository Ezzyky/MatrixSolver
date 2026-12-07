import unittest

from gauss import rang


class RangTests(unittest.TestCase):
    def test_skips_columns_without_a_pivot(self):
        matrice = [
            [0, 1, 1],
            [0, 0, 1],
            [0, 2, 2],
        ]

        self.assertEqual(rang(matrice), 2)

    def test_counts_full_rank_matrix_with_pivot_row_swap(self):
        matrice = [
            [0, 1],
            [1, 0],
        ]

        self.assertEqual(rang(matrice), 2)

    def test_zero_matrix_has_rank_zero(self):
        self.assertEqual(rang([[0, 0], [0, 0]]), 0)

    def test_single_row_matrix(self):
        self.assertEqual(rang([[2, 0]]), 1)
        self.assertEqual(rang([[0, 0]]), 0)


if __name__ == "__main__":
    unittest.main()
