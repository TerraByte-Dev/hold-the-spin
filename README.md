# Hold the Spin

A wireframe cat (and a coupe) that turns one way forever, yet many people see it reverse. Open `index.html` for the cat or `car/index.html` for the car. No build step, server or install.

Live: <https://t8.dev/spin/>, or paste a Hold the Spin post link on <https://t8.dev>.

## Why the direction is ambiguous

The lines are projected without perspective or depth sorting. Swapping front and back while reversing the angle and tilt leaves the projected paths unchanged. Your visual system picks one reading. There is no hidden reversal in the turn.

## Use it

- Set detail with the slider, drag to turn the model, tap the speed to cycle 1×, ½×, ¼×.
- `spin.js`: `secondsPerTurn`, `quiet`, `build`. Add `model.accent = '#588cff'` below `'use strict'` to recolor the accent wires.
- `spin.css`: palettes.

## Make your own object

`models.py` and `shapes.py` define the strokes. With Python 3.11, NumPy, SciPy and opencv-python:

```
python export_web.py
```

This rewrites `cat.js` and `car.js` (XYZ strokes plus 480 silhouette poses per turn). Work on a copy. See [RECREATE.md](RECREATE.md) to turn a new object into a short video.

Made by Tate ([t8.dev](https://t8.dev)) with Codex. MIT licensed.
