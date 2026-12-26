"""Thorana: nested squares that flash new colours, like a festival light arch.

Run: python thorana.py   (close the window to stop)
"""
import tkinter as tk

from shapes import nested_squares, random_color

WIDTH, HEIGHT = 1000, 700
DELAY_MS = 120


def flash(canvas, items):
    for item in items:
        canvas.itemconfig(item, fill=random_color())
    canvas.after(DELAY_MS, flash, canvas, items)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Thorana")
    canvas = tk.Canvas(root, background="black", width=WIDTH, height=HEIGHT)
    canvas.pack()
    # draw the squares once and only change their colour, instead of
    # stacking 2,500 new rectangles like the old loop did
    items = [canvas.create_rectangle(box) for box in nested_squares(WIDTH // 2, HEIGHT // 2)]
    flash(canvas, items)
    root.mainloop()
