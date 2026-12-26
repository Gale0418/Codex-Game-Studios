# Pixel Perfect Audit | 精準畫素美術（適用時）

Optional only when the approved art bible specifies pixel art or discrete pixel-grid rendering. Do **not** force pixel art onto a 3D, painted or cinematic game. Pixel fidelity is partly style-specific: intentional subpixel effects or HD-2D may require an explicit documented exception.

## Check the actual pipeline

- Define native logical resolution, **integer scale**, viewport/pillarbox policy and camera alignment; test different real window sizes, DPI / devicePixelRatio, OS/browser scaling and motion. Avoid camera subpixel jitter for intentional pixel-grid fidelity.
- Verify nearest-neighbor sampling and atlas padding/extrusion to avoid texture bleeding; ensure tiles, sprites, particles, fonts and outlines follow one declared density/scale policy where appropriate. No accidental bilinear smoothing on game pixel surfaces.
- Validate material/readability design: silhouettes at play size, palette roles, value contrast, animation timing, effects that don't hide telegraphs, deliberate background texture noise. Pixel-perfect isn't equivalent to 'every pixel has identical size' for styles intentionally mixing densities.
- Inspect real screenshots and short clips at target resolutions and movement speeds, including pause menu, HUD, subtitles/localization and controller/keyboard/touch affordances. Compare matched reference and actual build with known scale and crop; do not replace human review with an image-diff score.
- Check motion and accessibility (reduced motion, color-independent threat cues), browser scaling, hitboxes aligned to *visible* player bodies, memory/texture load and target hardware frame time. No assertion of 120 FPS without actual GPU evidence.
- Keep content provenance and licenses, no copying identifiable commercial sprites or another game's visual identity merely to match its style.

## Evidence

| Engine / browser / build | Native and display resolution, DPI | Filter, camera, atlas settings | Visual sample | Observed defect or intentional exception | PASS / FAIL / BLOCKED / NOT ASSESSED |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

Recheck representative screenshots after sprite atlas or camera changes. Existing [Visual Lab](../../workflows/visual-lab.md) and [art direction](../genres/upstream/art-direction.md) own implementation-side decisions; this reference adds an audit, not a new renderer.
