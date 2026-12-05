import unittest

from tile_floor import tile_floor


class TileFloorTests(unittest.TestCase):
    def test_expected_counts(self):
        cases = {
            0: 1,
            1: 1,
            2: 2,
            3: 3,
            5: 8,
            10: 89,
        }

        for width, expected in cases.items():
            with self.subTest(width=width):
                self.assertEqual(tile_floor(width), expected)

    def test_rejects_invalid_input(self):
        for value in (-1, 2.5, "3", True):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    tile_floor(value)


if __name__ == "__main__":
    unittest.main()
