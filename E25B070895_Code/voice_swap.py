"""Replace the AI voice-over with the student's own recordings.
For each of the 5 recordings: clean + level it, align it to the script with DTW against the AI reference voice
(MFCC features), snap each beat/sentence boundary to the nearest natural pause, slice it into per-beat clips and
rewrite durations.json so every animation waits for the real voice.
Usage: python3 voice_swap.py  (expects /home/claude/voice/r1..r5.m4a; AI reference in ../audio_ai_backup)"""
import json, math, re, subprocess, numpy as np, soundfile as sf, librosa
from narration import SCRIPT
REF = "../audio_ai_backup"; DREF = json.load(open("../durations_ai_backup.json"))
RECS = [[k for s in ss for k, _ in SCRIPT[s]] for ss in (['s0','s1','s1b'], ['s2','s3','s3b'], [], [], ['s6'])]
RECS[2] = ['w1','w2','w3','w4','w5']
RECS[3] = ['w6','w7','w8'] + [k for s in ['s5','s5b','s5c'] for k, _ in SCRIPT[s]]
SR, HOP, FPS = 16000, 320, 30
def feats(y):
    m = librosa.feature.mfcc(y=y, sr=SR, n_mfcc=20, hop_length=HOP, n_fft=1024)[1:]
    return (m - m.mean(1, keepdims=True)) / (m.std(1, keepdims=True) + 1e-6)
def silences(y, minlen=0.22):
    r = librosa.feature.rms(y=y, frame_length=800, hop_length=160)[0]; db = 20*np.log10(r+1e-9)
    thr = np.percentile(db, 95) - 32; q = db < thr; out = []; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if (j-i)*0.01 >= minlen: out.append((i*0.01, j*0.01))
            i = j
        else: i += 1
    return out
def snap(x, sil, win=2.0):
    best = None
    for s, e in sil:
        d = 0 if s <= x <= e else min(abs(x-s), abs(x-e))
        if d <= win and (best is None or d < best[0]): best = (d, s, e)
    return None if best is None else max(best[1], best[2]-0.1)
newD = {}
for i, keys in enumerate(RECS, 1):
    src = f"/home/claude/voice/r{i}.m4a"
    subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-ar","24000","-ac","1","-af",
        "highpass=f=70,afftdn=nr=10:nf=-45,loudnorm=I=-18:TP=-2:LRA=9",f"/home/claude/voice/c{i}.wav"], check=True)
    y24, _ = sf.read(f"/home/claude/voice/c{i}.wav"); y = librosa.resample(y24, orig_sr=24000, target_sr=SR)
    ref, marks, t = [], [], 0.0                     # (key, sentence-index, ref time)
    for k in keys:
        a, sr = sf.read(f"{REF}/{k}.wav"); a = librosa.resample(a, orig_sr=sr, target_sr=SR)
        n = int(round(DREF[k]["beat"]*SR)); a = np.pad(a, (0, max(0, n-len(a))))[:n]; ref.append(a)
        for si, st in enumerate(DREF[k]["starts"]): marks.append((k, si, t+st))
        t += n/SR
    A, B = feats(np.concatenate(ref)), feats(y)
    _, wp = librosa.sequence.dtw(X=A, Y=B, metric="cosine"); wp = wp[::-1]
    rt, ut = wp[:, 0]*HOP/SR, wp[:, 1]*HOP/SR
    sil = silences(y); times = []; prev = 0.0
    for k, si, rtime in marks:
        x = float(np.interp(rtime, rt, ut)); s = snap(x, sil)
        v = s if (s is not None and si >= 0) else x
        if si == 0 and k == keys[0]: v = 0.0
        v = max(v, prev + 0.15); times.append((k, si, v)); prev = v
    # speech start of the very first beat: first non-silent moment
    beat_start = {k: v for k, si, v in times if si == 0}
    sent_start = {}
    for k, si, v in times: sent_start.setdefault(k, []).append(v)
    for j, k in enumerate(keys):
        b0 = beat_start[k]; b1 = beat_start[keys[j+1]] if j+1 < len(keys) else len(y)/SR
        if j == 0: b0 = 0.0
        clip = y24[int(b0*24000):int(b1*24000)]
        # trim trailing silence to find true audio length
        env = np.abs(clip); idx = np.where(env > env.max()*0.03)[0]; aud = (idx[-1]/24000 + 0.12) if len(idx) else len(clip)/24000
        sf.write(f"audio/{k}.wav", clip, 24000)
        beat = max(round(b1-b0, 4), aud + 0.3) if j+1 < len(keys) else aud + 0.45
        cut = len(clip) > 2400 and np.abs(clip[-2400:]).max() > 0.15*env.max()   # boundary falls inside speech
        beat = round((b1-b0)*FPS)/FPS if (cut and j+1 < len(keys)) else math.ceil(beat*FPS)/FPS
        newD[k] = {"audio": round(aud, 3), "beat": round(beat, 4), "starts": [round(s-b0, 3) for s in sent_start[k]],
                   "sentences": DREF[k]["sentences"]}
    print(i, "recording", round(len(y)/SR, 1), "s ->", [(k, round(beat_start[k], 1)) for k in keys])
json.dump(newD, open("durations.json", "w"), indent=1)
tot = {sc: round(sum(newD[k]["beat"] for k, _ in b), 2) for sc, b in SCRIPT.items()}
print(tot, "TOTAL", round(sum(tot.values()), 1))
