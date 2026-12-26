"""Colour circles: four rings drift across each other.

Run: python color_circles.py
"""
import tkinter as tk

from shapes import four_circles

SIZE = 800
COLORS = ["red", "blue", "yellow", "green"]
DELAY_MS = 100


def draw(canvas, step=0):
    if step >= 200:
        return
    for box, color in zip(four_circles(step, SIZE), COLORS):
        canvas.create_oval(box, outline=color)
    canvas.after(DELAY_MS, draw, canvas, step + 2)


if __name__ == "__main__":
    window = tk.Tk()
    window.title("Colour circles")
    canvas = tk.Canvas(window, background="white", width=SIZE, height=SIZE)
    canvas.pack()
    draw(canvas)
    window.mainloop()
