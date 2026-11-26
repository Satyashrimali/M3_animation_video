"""Generate AI text-to-speech (Kokoro-82M, voice af_heart) per sentence; write durations.json
with the start time of every sentence inside its beat, so animations can sync to the voice."""
import json, math, re, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from narration import SCRIPT
VOICES = "/home/claude/work/voices/"
FPS, GAP, SGAP = 30, 0.45, 0.16
k = Kokoro(VOICES+"kokoro-v1.0.onnx", VOICES+"voices-v1.0.bin")
dur, SR = {}, 24000
for scene, beats in SCRIPT.items():
    for key, text in beats:
        sents = re.split(r"(?<=[.?!:])\s+", text.strip())
        chunks, starts, t = [], [], 0.0
        for s in sents:
            a, sr = k.create(s, voice="af_heart", speed=0.98, lang="en-us"); assert sr == SR
            starts.append(round(t, 3)); chunks.append(a)
            pad = np.zeros(int(SGAP*SR), dtype=a.dtype); chunks.append(pad); t += len(a)/SR + SGAP
        audio = np.concatenate(chunks[:-1]); d = len(audio)/SR
        sf.write(f"audio/{key}.wav", audio, SR)
        dur[key] = {"audio": round(d,3), "beat": round(math.ceil((d+GAP)*FPS)/FPS,4),
                    "starts": starts, "sentences": sents}
json.dump(dur, open("durations.json","w"), indent=1)
tot = {sc: round(sum(dur[k]["beat"] for k,_ in b),2) for sc,b in SCRIPT.items()}
print(tot, "TOTAL", round(sum(tot.values()),1))
