# Turtle graphics spiral

A short Python drawing exercise shows how a one-degree offset from a right angle changes a growing square spiral.

## Draw the pattern

Use desktop Python 3 with Tk support. Run `python -m tkinter` to check the graphical environment, then `python Spiral.py`. Close the drawing window to exit. No third-party packages are required.

## How it works

`Spiral.py` creates a black canvas, cycles through eight colors and advances by twice the iteration number. Each of the 200 steps turns left by 91 degrees. Changing the angle to 90 produces aligned edges.

## Check without a desktop

Run `python -m unittest discover -s tests -v`. The test substitutes a mock turtle and checks the movements and palette without opening a window.

## Next steps

Expose angle, step count and palette as optional arguments and add a sample rendering.
