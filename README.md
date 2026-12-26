# Python Tkinter mini projects

Four small animated drawings made with Python's built-in Tkinter.

| Script | What you see |
| --- | --- |
| `magic_circle.py` | A wheel of random coloured slices that changes twice a second |
| `color_circles.py` | Four coloured rings drifting across each other |
| `random_tree.py` | Colourful branches growing from the corner (click for a new tree) |
| `thorana.py` | Nested squares flashing colours, like a festival light arch |

## Run

You only need Python 3 (on Ubuntu also run `sudo apt install python3-tk`).

```bash
python magic_circle.py
```

## How they are built

- `shapes.py` holds the drawing maths (colours, slices, circles, branches, squares). It has no Tkinter, so it can be tested.
- Each script animates with `canvas.after(...)` instead of `time.sleep` in a loop, so the window stays responsive and closes cleanly.

## Tests

```bash
python -m unittest discover -s tests
```
