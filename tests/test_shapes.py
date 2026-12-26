import random
import re
import unittest

from shapes import four_circles, nested_squares, random_color, tree_branches, wheel_slices


class ShapesTests(unittest.TestCase):
    def test_random_color_is_tk_hex(self):
        rng = random.Random(0)
        for _ in range(50):
            self.assertRegex(random_color(rng), re.compile(r"^#[0-9a-f]{6}$"))

    def test_wheel_slices_cover_full_circle(self):
        for gap in (1, 7, 30, 360):
            slices = wheel_slices(gap)
            self.assertEqual(sum(extent for _, extent in slices), 360)
            self.assertEqual(slices[0][0], 0)
        with self.assertRaises(ValueError):
            wheel_slices(0)

    def test_four_circles_match_original_and_scale(self):
        self.assertEqual(four_circles(0)[0], (200, 0, 600, 400))
        self.assertEqual(four_circles(10, size=400)[1], (195.0, 105.0, 395.0, 305.0))

    def test_tree_is_capped(self):
        segments = tree_branches(0, 780, depth=10, rng=random.Random(1))
        self.assertLessEqual(len(segments), 2 ** 10 - 1)
        self.assertGreater(len(segments), 0)
        for x1, y1, x2, y2 in segments:
            self.assertGreaterEqual(x2, x1)  # grows right
            self.assertLessEqual(y2, y1)     # grows up

    def test_tree_stops_at_top(self):
        self.assertEqual(tree_branches(0, -1, depth=5), [])

    def test_nested_squares_shrink(self):
        boxes = nested_squares()
        self.assertEqual(len(boxes), 25)
        widths = [x2 - x1 for x1, _, x2, _ in boxes]
        self.assertEqual(widths, sorted(widths, reverse=True))


if __name__ == "__main__":
    unittest.main()
