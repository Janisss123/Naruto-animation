"""Generate narration with Kokoro (open-weight, Apache-2.0) using custom IPA for names.
Outputs build/narration.wav and build/timeline.json"""
import json, re, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import os
BUILD = os.environ.get('BUILD', 'build')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', os.environ.get('PROJ', 'src')))
import importlib
_sm = importlib.import_module(os.environ.get('SCRIPT_MOD', 'script'))
SCRIPT, NAMES = _sm.SCRIPT, _sm.NAMES

SR = 24000
SPEED = float(sys.argv[1]) if len(sys.argv) > 1 else 1.08
START = 0.15
k = Kokoro("/opt/tts/kokoro-v1.0.onnx", "/opt/tts/voices-v1.0.bin")
voice = 0.6 * k.get_voice_style("am_fenrir") + 0.4 * k.get_voice_style("am_michael")

name_re = re.compile(r"\b(" + "|".join(sorted(map(re.escape, NAMES), key=len, reverse=True)) + r")\b")

def to_phonemes(text):
    out = []
    pos = 0
    for m in name_re.finditer(text):
        chunk = text[pos:m.start()]
        if chunk.strip():
            out.append(k.tokenizer.phonemize(chunk, "en-us"))
        out.append(NAMES[m.group(1)])
        pos = m.end()
        # keep trailing punctuation attached to the name
    tail = text[pos:]
    if tail.strip():
        if re.fullmatch(r"[\s.,!?;:…]+", tail):
            out[-1] += tail.strip()
        else:
            out.append(k.tokenizer.phonemize(tail, "en-us"))
    return " ".join(o.strip() for o in out if o.strip())

def trim_silence(a, thr=0.008):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    s = max(0, idx[0] - int(0.02 * SR)); e = min(len(a), idx[-1] + int(0.06 * SR))
    return a[s:e]

def main():
    pieces = []
    timeline = []
    t = START
    pieces.append(np.zeros(int(START * SR), np.float32))
    for i, (shot, text, pause) in enumerate(SCRIPT):
        ph = to_phonemes(text)
        a, sr = k.create(ph, voice=voice, speed=SPEED, is_phonemes=True)
        a = trim_silence(a.astype(np.float32))
        d = len(a) / SR
        timeline.append(dict(i=i, shot=shot, text=text, start=round(t, 3), end=round(t + d, 3), ph=ph))
        pieces.append(a)
        gap = pause + 0.06
        pieces.append(np.zeros(int(gap * SR), np.float32))
        t += d + gap
        print(f"{t:7.2f} {shot:10s} {text}")
    audio = np.concatenate(pieces)
    peak = np.max(np.abs(audio)); audio = audio / peak * 0.89
    sf.write(BUILD + "/narration.wav", audio, SR)
    json.dump(dict(total=t, segments=timeline), open(BUILD + "/timeline.json", "w"), indent=1)
    print("TOTAL", t)

main()
