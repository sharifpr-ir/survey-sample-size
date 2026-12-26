import csv
import unittest

import sample_size as s


class Test(unittest.TestCase):
    def test_textbook_values(self):
        self.assertEqual(s.cochran(), 385)
        self.assertEqual(s.cochran(1000), 278)
        self.assertEqual(s.cochran(confidence=0.99), 664)

    def test_krejcie_morgan_published_table(self):
        published = {10: 10, 50: 44, 100: 80, 200: 132, 500: 217, 1000: 278,
                     5000: 357, 10000: 370, 1000000: 384}
        for size, n in published.items():
            self.assertEqual(s.krejcie_morgan(size), n)

    def test_result_meets_the_margin_and_one_less_does_not(self):
        n = s.cochran()
        self.assertLessEqual(s.margin_of_error(n), 0.05)
        self.assertGreater(s.margin_of_error(n - 1), 0.05)

    def test_never_more_than_the_population(self):
        for size in range(1, 400):
            self.assertLessEqual(s.cochran(size, 0.01), size)

    def test_mean(self):
        self.assertEqual(s.for_mean(sd=15, margin=2), 217)

    def test_invitations(self):
        self.assertEqual(s.invitations(278, 0.4), 695)
        self.assertEqual(s.invitations(100, 0.1), 1000)

    def test_allocation_adds_up(self):
        got = s.allocate(278, {"BSc": 620, "MSc": 290, "PhD": 90})
        self.assertEqual(got, {"BSc": 172, "MSc": 81, "PhD": 25})

    def test_exact_coverage(self):
        self.assertAlmostEqual(s.coverage(278, 1000, 500), 0.9434, 4)
        self.assertAlmostEqual(s.coverage(277, 1000, 500), 0.9522, 4)
        self.assertAlmostEqual(s.coverage(1000, 1000, 500), 1)

    def test_bad_input(self):
        for call in (lambda: s.cochran(confidence=95), lambda: s.cochran(margin=5),
                     lambda: s.invitations(10, 0), lambda: s.for_mean(0, 1)):
            self.assertRaises(ValueError, call)

    def test_csv_is_current(self):
        with open("table.csv", encoding="utf-8") as f:
            self.assertEqual(list(csv.reader(f)), [[str(x) for x in r] for r in s.table()])


if __name__ == "__main__":
    unittest.main()
