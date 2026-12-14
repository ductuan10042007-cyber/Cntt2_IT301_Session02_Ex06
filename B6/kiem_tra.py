
import unittest

from khach_hang import above_average


class TestAboveAverage(unittest.TestCase):

    def test_four_customers(self):
        customers = [
            {"code": "KH01", "spent": 1000000},
            {"code": "KH02", "spent": 2000000},
            {"code": "KH03", "spent": 1500000},
            {"code": "KH04", "spent": 1500001}
        ]

        result = above_average(customers)

        self.assertEqual(result, (["KH02", "KH04"], 4))

    def test_equal_spending(self):
        customers = [
            {"code": "KH05", "spent": 500000},
            {"code": "KH06", "spent": 500000}
        ]

        result = above_average(customers)

        self.assertEqual(result, ([], 2))

    def test_empty_customers(self):
        self.assertEqual(above_average([]), ([], 0))

    def test_additions_count(self):
        customers_100 = [
            {"code": f"KH{i}", "spent": i * 1000}
            for i in range(100)
        ]

        customers_1000 = [
            {"code": f"KH{i}", "spent": i * 1000}
            for i in range(1000)
        ]

        self.assertEqual(above_average(customers_100)[1], 100)
        self.assertEqual(above_average(customers_1000)[1], 1000)

    def test_large_customers(self):
        customers = [
            {"code": f"KH{i}", "spent": i * 1000}
            for i in range(200000)
        ]

        result, additions = above_average(customers)

        self.assertEqual(additions, 200000)
        self.assertEqual(result[0], "KH100001")
        self.assertEqual(result[-1], "KH199999")
        self.assertEqual(len(result), 99999)


if __name__ == "__main__":
    unittest.main(verbosity=2)
