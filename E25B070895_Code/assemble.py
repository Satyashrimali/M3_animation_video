"""Join the rendered scene files, lay the AI voice-over on the timeline, mix in the low-volume music, write the MP4.
Usage: python3 assemble.py <folder-with-scene-mp4s> <output.mp4>"""
import json, subprocess, sys, os, numpy as np, soundfile as sf
from narration import SCRIPT, ORDER
scene_dir, out = sys.argv[1], sys.argv[2]
D = json.load(open("durations.json"))
NAME = {"s0": "S0", "s1": "S1", "s1b": "S1b", "s2": "S2", "s3": "S3", "s3b": "S3b", "s4": "S4",
        "s5": "S5", "s5b": "S5b", "s5c": "S5c", "s6": "S6"}
def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
os.makedirs("build", exist_ok=True)
files = [f"{scene_dir}/{NAME[s]}.mp4" for s in ORDER]
starts, t = {}, 0.0
for s, f in zip(ORDER, files):
    starts[s] = t; t += dur(f)
total = t; print("video length: %d:%05.2f" % (total // 60, total % 60))
SR = 24000
voice = np.zeros(int(total * SR) + SR)
for s in ORDER:
    off = starts[s]
    for key, _ in SCRIPT[s]:
        a, sr = sf.read(f"audio/{key}.wav"); assert sr == SR
        i = int(round(off * SR)); voice[i:i + len(a)] += a; off += D[key]["beat"]
sf.write("build/voice.wav", voice, SR)
open("build/list.txt", "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in files))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "build/list.txt", "-c", "copy", "build/video_only.mp4"], check=True)
fc = (f"[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[v];"
      f"[2:a]volume=0.14,afade=t=in:d=3,afade=t=out:st={total-4:.2f}:d=4,aresample=48000[m];"
      f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "build/video_only.mp4", "-i", "build/voice.wav", "-i", "music.wav",
                "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                "-t", f"{total:.3f}", "-movflags", "+faststart", out], check=True)
print("wrote", out)
