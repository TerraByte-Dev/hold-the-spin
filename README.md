<!-- Hero: CRT wordmark — see docs/assets/README.md for the image-gen prompt. -->
<p align="center">
  <img src="docs/assets/hold-the-spin-wordmark.png" alt="Hold the Spin" width="680" />
</p>

<p align="center">
  <strong>It only turns one way. Can you see it reverse?</strong><br/>
  A wireframe cat (and a coupe) that turns in one direction forever, yet many people see it flip. A no-install browser kit, plus a guide to make your own.
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-9ED3FF.svg"></a>
  <a href="https://t8.dev/spin/"><img alt="Live at t8.dev/spin" src="https://img.shields.io/badge/live-t8.dev%2Fspin-9ED3FF"></a>
  <img alt="No build, server or install" src="https://img.shields.io/badge/no%20build-no%20server-9ED3FF">
  <img alt="HTML · JS · Python" src="https://img.shields.io/badge/HTML%20%C2%B7%20JS%20%C2%B7%20Python-9ED3FF">
</p>

<p align="center">
  <a href="#try-it">Try it</a> ·
  <a href="#why-the-direction-is-ambiguous">Why it flips</a> ·
  <a href="#use-it">Use it</a> ·
  <a href="#make-your-own-object">Make your own</a> ·
  <a href="#license">License</a> ·
  <a href="https://discord.gg/MXBYHMpWk8">Discord</a>
</p>

<p align="center">
  <sub>brought to you by</sub><br/>
  <a href="https://github.com/TerraByte-Dev"><img src="docs/assets/terrabyte-logo.png" alt="TerraByte Solutions LLC" width="84" /></a>
</p>

---

The model turns one way the whole time. **There is no hidden reversal in the turn.** The lines are drawn without perspective or depth sorting, so your eyes have to choose which side is in front, and that choice can flip.

<p align="center">
  <img src="docs/assets/screenshots/mooncat-spin.gif" alt="The Mooncat wireframe turning through one full revolution at full detail" width="420" />
  <br/><sub><b>Mooncat, one full turn</b> — recorded from <code>index.html</code> at full detail. Watch the far ear: is it coming toward you or going away?</sub>
</p>

## Try it

1. Open <https://t8.dev/spin/>, or paste a Hold the Spin post link on <https://t8.dev>.
2. Or download this repo and open `index.html` for the cat or `car/index.html` for the car. **No build step, server or install.**
3. Watch the wires build in, then tap **I lost it** when the spin flips back.

## Screenshots

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="docs/assets/screenshots/mooncat.png" alt="The Mooncat page at full wire detail" /><br/>
      <sub><b>Mooncat</b> — <code>index.html</code> at 100% wire detail, with the depth hints and speed controls.</sub>
    </td>
    <td width="50%" valign="top">
      <img src="docs/assets/screenshots/strada.png" alt="The Strada coupe page at full wire detail" /><br/>
      <sub><b>Strada</b> — <code>car/index.html</code>, the coupe, in its own palette.</sub>
    </td>
  </tr>
</table>

## Why the direction is ambiguous

The lines are projected without perspective or depth sorting. Swapping front and back while reversing the angle and tilt leaves the projected paths unchanged. Your visual system picks one reading. There is no hidden reversal in the turn.

The **Left** and **Right** hints only make one side's wires brighter to give your eyes a lead. The rotation never changes.

## Use it

- Set detail with the slider, drag to turn the model, tap the speed to cycle 1×, ½×, ¼×. Arrow keys step the rotation when the drawing has focus.
- **Share** copies a challenge link that reopens the model at your angle, detail and speed.
- `spin.js`: `secondsPerTurn`, `quiet`, `build`. Add `model.accent = '#588cff'` below `'use strict'` to recolor the accent wires.
- `spin.css`: palettes.

## Make your own object

`models.py` and `shapes.py` define the strokes. With Python 3.11, NumPy, SciPy and opencv-python:

```sh
python export_web.py
```

This rewrites `cat.js` and `car.js` (XYZ strokes plus 480 silhouette poses per turn). Work on a copy. See [RECREATE.md](RECREATE.md) to turn a new object into a short video, or hand [prompt.txt](prompt.txt) to your coding agent for a guided remix.

Made something flip? [Come show me in the Discord](https://discord.gg/MXBYHMpWk8).

## Architecture

Plain static files. The geometry is baked once in Python, and the page only draws it.

- `index.html`, `car/index.html` — the two pages (Mooncat and Strada)
- `spin.js` — the renderer, timing, controls, depth hints and share links
- `spin.css` — layout and the per-model palettes
- `cat.js`, `car.js` — generated geometry: editable XYZ wires plus 480 silhouette poses per turn
- `models.py`, `shapes.py`, `export_web.py` — the Python that builds and exports the geometry
- `README.txt` — the notes that ship in the offline ZIP

## License

[MIT](LICENSE). Made by Tate ([t8.dev](https://t8.dev)) with Codex.

---

<p align="center">
  <a href="https://github.com/TerraByte-Dev"><img src="docs/assets/terrabyte-logo.png" alt="TerraByte Solutions LLC" width="64" /></a><br/>
  <sub>An open-source project by <strong>TerraByte Solutions LLC</strong></sub>
</p>
