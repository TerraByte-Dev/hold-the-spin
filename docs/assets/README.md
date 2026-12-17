# README brand assets

| File | Used by | How it is made |
|---|---|---|
| `hold-the-spin-wordmark.png` | README hero | Generated: `openai/gpt-image-2.5-sunburst`, 2304×768, high. Prompt below. |
| `social-preview.png` | Repo **Settings → General → Social preview** (1280×640) | Generated: `openai/gpt-image-2.5-sunburst`, 1280×640, high, wordmark as reference. **Not** referenced by the README; upload it by hand. |
| `terrabyte-logo.png` | "brought to you by" + footer | Existing TerraByte Solutions mark. Never generated. |
| `screenshots/mooncat.png`, `screenshots/strada.png` | README screenshots | Captured from `index.html` and `car/index.html` with headless Chromium at 1440×900, wire detail set to 100%. |
| `screenshots/mooncat-spin.gif` | README hero visual | 60 frames of the `#stage` element from `index.html` at full detail, stepping the rotation 8/480 of a turn per frame with the arrow keys (one full turn), 420×420, 133 ms per frame, 255-colour palette. |

Brand tokens: phosphor ice blue `#9ED3FF` (the Mooncat `--accent` in `spin.css`), bright core `#E6F5FF`, dim ink `#ACB9D2` (`--dim`), background `#000000`.

## Image-gen prompt: `hold-the-spin-wordmark.png`

> Wide banner logotype reading "HOLD THE SPIN" in a single line. Blocky pixelated bitmap typeface — chunky, low-resolution pixel letterforms like the VT323 / classic CRT-terminal / DOS-BIOS font, monospaced, uppercase, slightly wide letter-spacing. The letters glow in phosphor ice blue (#9ED3FF) with a brighter #E6F5FF core and a soft outer bloom/halo, like illuminated text on an old CRT monitor. Pure black (#000000) background. Subtle horizontal CRT scanlines across the whole image, very faint screen vignette in the corners, and a slight red/cyan chromatic-aberration fringe on the letter edges. Crisp, legible, centered, with generous padding around the words. Retro-futuristic terminal aesthetic, flat 2D (no 3D bevel, no perspective), no reflections, no extra text or icons. Aspect ratio 3:1 (wide). High resolution. Spell the three words exactly, letter for letter: H-O-L-D T-H-E S-P-I-N.

## Image-gen prompt: `social-preview.png`

> A 1280×640 social card on a pure black (#000000) CRT screen. Centered, the blocky pixelated bitmap-font logotype "HOLD THE SPIN" glowing in phosphor ice blue (#9ED3FF) with a brighter #E6F5FF core and soft bloom. Below it, in a smaller thin monospaced terminal font in dim blue-grey (#ACB9D2), one short tagline line reading exactly: "IT ONLY TURNS ONE WAY. CAN YOU SEE IT REVERSE?". Faint horizontal CRT scanlines, subtle corner vignette, slight red/cyan chromatic aberration on edges. Lots of negative space, balanced composition, flat 2D retro-terminal aesthetic, no other text, no logos, no icons. Spell the title exactly: H-O-L-D T-H-E S-P-I-N.
