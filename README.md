# The Metro Fare Mystery — Gaussian Elimination on a 3 × 3 System

**M3 (Linear Algebra and Calculus) · Internal Assessment · Project Option 1: Animation Video**
**Student:** Satyashri Mali · **ID:** E25B070895 · **Tool:** Manim Community v0.22 (Python)

## Learning objective
By the end of the video, the viewer can **explain** how row operations turn a 3 × 3 linear system into echelon form
without changing its solution, and **use** back-substitution to solve it.

## Story
A metro fare display is broken. Three friends only know their weekly totals (₹60, ₹110, ₹140), each from a different mix of
short, medium and long trips. Each total is one linear equation; Gaussian elimination recovers the three fares (₹10, ₹20, ₹30 — illustrative numbers, not official fares):

```
 x +  y +  z =  60
2x + 3y +  z = 110
 x + 2y + 3z = 140          ->  R2-2R1, R3-R1, R3-R2  ->  (0,0,3 | 90)  ->  z=30, y=20, x=10
```

## Repository contents
| File / folder | What it is |
|---|---|
| `E25B070895_Video.mp4` | Final video, 1920×1080, 30 fps, MP4 (6 min 02 s) with opening frame and closing frame (summary + credits) |
| `E25B070895_Code/` | Complete Manim source (`scenes.py`, `common.py`), narration script, audio / music / assembly scripts, maths check |
| `E25B070895_Storyboard.pdf` | 6-scene storyboard, learning objective, narration script |
| `README.md` | This file |

## Re-creating the video
```bash
cd E25B070895_Code
pip install -r requirements.txt            # plus system: ffmpeg, LaTeX + dvisvgm, pango/cairo headers
python3 verify_math.py                     # re-checks every number shown in the video
python3 voice_swap.py                      # own voice (voice_recordings/) -> aligned per-beat clips + durations.json
# (make_audio.py is the earlier AI text-to-speech draft; the final video uses the student's own voice)
./render_all.sh                            # renders scenes S0..S6 (1080p30) with Manim
python3 make_music.py                      # original ambient music -> music.wav
python3 assemble.py <scene-mp4-folder> ../E25B070895_Video.mp4
```
`scenes.py` reads `durations.json` so that every animation step lands on the matching sentence of the narration.

## Scenes (code class → storyboard scene)
`S0` opening · `S1`, `S1b` hook (receipts, then 3D planes) · `S2` concept (augmented matrix, row operations, pivots) ·
`S3`, `S3b` visual intuition (2D lines, 3D planes) · `S4` worked example · `S5`, `S5b`, `S5c` interpretation · `S6` summary and credits.

## Mathematical verification
`verify_math.py` recomputes everything in exact arithmetic: R2−2R1 = (0,1,−1|−10); R3−R1 = (0,1,2|80);
R3−R2 = (0,0,3|90); z = 30, y = 20, x = 10; all three receipts match; the 2 × 2 example (1, 2) and the plane y − z = −10 through (10, 20, 30) are checked too.

## Credits, music and AI disclosure
* **Animation:** [Manim Community Edition](https://docs.manim.community) v0.22.
* **References:** G. Strang, *Introduction to Linear Algebra* (Wellesley-Cambridge Press); D. C. Lay, *Linear Algebra and Its Applications* (Pearson).
* **Music:** original ambient track synthesised from scratch with Python / NumPy (`make_music.py`); no third-party audio. Mixed well below the narration.
* **AI tools used:** Claude (Anthropic) assisted with the script, the Manim code, the storyboard and the maths checks.
  The voice-over is **recorded by the student** (`voice_recordings/`), cleaned and levelled with ffmpeg and aligned to the animation by `voice_swap.py`. AI text-to-speech (Kokoro-82M) was used only for an early timing draft and is not in the final video.
* Fare values are illustrative and not official metro fares; no metro branding is used.
