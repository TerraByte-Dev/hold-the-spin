# Recreate the video with your own object

Paste this file to your AI coding agent together with this repo.

## The format

- One object as an orthographic wireframe on a dark dial. No perspective, no depth sorting.
- It turns in one direction the whole time. Four 8 second turns, about 32 seconds.
- Hook on screen: a question about direction ("When does it flip back?").
- Detail builds as it turns: outline first, then features (eyes, whiskers, a pendant), shown by a detail meter.
- It ends back on the first outline, so the clip loops.
- Vertical 1080 × 1350. Optional quiet synthetic audio.

## Steps

1. Pick an object with a strong silhouette and a few recognizable features. Symmetric objects flip more easily.
2. Add a model function in `models.py` following `kitten()`: `spline` from `shapes.py` for surfaces, `d.solid` for the cage and `d.line` for timed feature strokes. Keep features as separate timed strokes so they reveal one by one.
3. Run `python export_web.py`, open `index.html` and check it at 0%, 50% and 100% detail.
4. Record the page at 1080 × 1350 for four full turns. The web renderer blends lines slightly differently from the original film. That is fine.
5. Write a two-line caption: what never changes, and one thing to watch for.
6. Keep it honest. Only claim what the page actually does.

## Make it a series

The format is repeatable. Swap the object each episode (an animal, a car, a chair, a logo) and keep the dial, timing and hook. Change one variable at a time: speed, detail order or accent colour.
