"""Drawing maths shared by the four mini projects.

No Tkinter here, so it can be tested without a screen. Each function
returns plain numbers that the scripts pass to a Tkinter Canvas.
"""
import random


def random_color(rng=random):
    """A random colour as a Tk hex string, e.g. '#1a2b3c'."""
    return "#%02x%02x%02x" % (rng.randint(0, 255), rng.randint(0, 255), rng.randint(0, 255))


def wheel_slices(gap):
    """(start, extent) pairs that cover a full circle in slices of `gap` degrees."""
    if not 1 <= gap <= 360:
        raise ValueError("gap must be between 1 and 360")
    return [(start, min(gap, 360 - start)) for start in range(0, 360, gap)]


def four_circles(step, size=800):
    """Box coordinates for the four overlapping circles at animation step `step`.

    Same shapes as the original script, scaled to any square canvas `size`.
    """
    s = size / 800
    i = step
    boxes = [
        (200 + i, 0 + i, 600 + i, 400 + i),
        (400 - i, 200 + i, 800 - i, 600 + i),
        (200 - i, 400 - i, 600 + i, 800 - i),
        (0 + i, 200 - i, 400 + i, 600 - i),
    ]
    return [tuple(v * s for v in box) for box in boxes]


def tree_branches(x, y, depth, rng=random, reach=160):
    """Line segments (x1, y1, x2, y2) for a random tree growing up and right.

    The original drew two branches at every point with no depth limit, so a
    tall window could ask for millions of lines and freeze. `depth` caps it:
    at most 2**depth - 1 segments.
    """
    segments = []
    stack = [(x, y, depth)]
    while stack:
        x0, y0, d = stack.pop()
        if d <= 0 or y0 < 0:
            continue
        x1 = rng.randint(int(x0), int(x0) + reach)
        y1 = rng.randint(int(y0) - reach, int(y0))
        segments.append((x0, y0, x1, y1))
        stack.append((x1, y1, d - 1))
        stack.append((x1, y1, d - 1))
    return segments


def nested_squares(center_x=500, center_y=350, half=250, step=10):
    """Boxes for the 'thorana' pattern: squares shrinking toward the centre."""
    return [(center_x - half + i, center_y - half + i, center_x + half - i, center_y + half - i)
            for i in range(1, half, step)]
