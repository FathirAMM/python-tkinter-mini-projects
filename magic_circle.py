"""Magic circle: a wheel of random coloured slices that changes twice a second.

Run: python magic_circle.py   (close the window to stop)
"""
import random
import tkinter as tk

from shapes import random_color, wheel_slices

SIZE = 600
DELAY_MS = 500


def draw(canvas):
    canvas.delete("all")  # the old version piled new slices on top forever
    pad = 10
    for start, extent in wheel_slices(random.randint(1, 30)):
        canvas.create_arc(pad, pad, SIZE - pad, SIZE - pad, start=start, extent=extent,
                          fill=random_color(), outline="")
    canvas.after(DELAY_MS, draw, canvas)


if __name__ == "__main__":
    window = tk.Tk()
    window.title("Magic circle")
    canvas = tk.Canvas(window, background="white", width=SIZE, height=SIZE)
    canvas.pack()
    draw(canvas)
    window.mainloop()
