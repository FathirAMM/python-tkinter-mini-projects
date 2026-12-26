"""Random tree: colourful branches grow from the bottom-left corner.

Run: python random_tree.py   (click the window to grow a new tree)
"""
import tkinter as tk

from shapes import random_color, tree_branches

WIDTH, HEIGHT = 1000, 800
DEPTH = 12        # up to 4,095 branches
BATCH = 40        # branches drawn per frame, so you can watch it grow


def grow(canvas, segments):
    for seg in segments[:BATCH]:
        canvas.create_line(*seg, fill=random_color(), width=3)
    if len(segments) > BATCH:
        canvas.after(10, grow, canvas, segments[BATCH:])


def new_tree(canvas):
    canvas.delete("all")
    grow(canvas, tree_branches(0, HEIGHT - 20, DEPTH))


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Random tree")
    canvas = tk.Canvas(root, background="black", width=WIDTH, height=HEIGHT)
    canvas.pack(fill="both", expand=True)
    canvas.bind("<Button-1>", lambda event: new_tree(canvas))
    new_tree(canvas)
    root.mainloop()
