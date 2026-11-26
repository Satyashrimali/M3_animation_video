"""Original background music, synthesised from scratch with NumPy (no samples, no third-party audio).
Slow ambient pad on Am7 - Fmaj7 - Cmaj7 - G6 with sparse soft bell notes. Output: music.wav (stereo, 44.1 kHz)."""
import numpy as np, soundfile as sf
SR, DUR, CH = 44100, 350.0, 10.0          # sample rate, length (s), seconds per chord
rng = np.random.default_rng(7)
N = int(SR * DUR); t = np.arange(N) / SR
chords = [[110.00, 130.81, 164.81, 196.00], [87.31, 110.00, 130.81, 164.81],
          [130.81, 164.81, 196.00, 246.94], [98.00, 123.47, 146.83, 164.81]]
out = np.zeros((N, 2))
n_ch = int(DUR // CH) + 1
for k in range(n_ch):
    f_set = chords[k % 4]; s0 = k * CH; a, b = int(s0 * SR), min(N, int((s0 + CH + 3) * SR))
    if a >= N: break
    tt = t[a:b] - s0
    env = np.minimum(1, tt / 3.0) * np.minimum(1, (CH + 3 - tt) / 3.0)      # 3 s cross-fades between chords
    for j, f in enumerate(f_set):
        for det, amp in ((0.0, 1.0), (0.6, 0.6), (-0.5, 0.6)):               # slight detune = warmth
            ph = rng.uniform(0, 2 * np.pi)
            w = np.sin(2 * np.pi * (f + det) * tt + ph) + 0.25 * np.sin(2 * np.pi * 2 * (f + det) * tt + ph)
            pan = 0.35 + 0.3 * (j / 3)
            out[a:b, 0] += env * amp * w * (1 - pan) * 0.05
            out[a:b, 1] += env * amp * w * pan * 0.05
# soft bells (A minor pentatonic), sparse
for s0 in np.arange(6, DUR - 6, 5.0) + rng.uniform(-0.8, 0.8, size=int((DUR - 12) / 5.0 + 1))[: len(np.arange(6, DUR - 6, 5.0))]:
    f = rng.choice([440.0, 523.25, 659.25, 783.99, 880.0]); a = int(s0 * SR); L = int(3.2 * SR)
    if a + L >= N: continue
    tt = np.arange(L) / SR; bell = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 1.6) * np.minimum(1, tt / 0.02)
    p = rng.uniform(0.3, 0.7); out[a:a + L, 0] += bell * (1 - p) * 0.05; out[a:a + L, 1] += bell * p * 0.05
out *= (0.85 + 0.15 * np.sin(2 * np.pi * t / 23.0))[:, None]                  # slow breathing
out /= np.max(np.abs(out)); out *= 0.7
sf.write("music.wav", out.astype(np.float32), SR); print("music.wav", DUR, "s")
