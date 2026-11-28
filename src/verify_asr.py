"""Transcribe each narration segment with Whisper (sherpa-onnx) and compare to script."""
import json, sys, re, difflib
import numpy as np, soundfile as sf, sherpa_onnx
d = '/opt/asr/sherpa-onnx-whisper-small.en/'
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'small.en-encoder.int8.onnx', decoder=d+'small.en-decoder.int8.onnx', tokens=d+'small.en-tokens.txt', num_threads=4)
wav = sys.argv[1] if len(sys.argv) > 1 else __import__('os').environ.get('BUILD','build') + '/narration.wav'
a, sr = sf.read(wav, dtype='float32')
if a.ndim > 1: a = a.mean(1)
tl = json.load(open(__import__('os').environ.get('BUILD','build') + '/timeline.json'))
norm = lambda s: re.sub(r"[^a-z' ]", "", s.lower().replace('-', ' ')).split()
tot = ok = 0
for s in tl['segments']:
    clip = a[int(max(0, s['start'] - 0.05) * sr):int((s['end'] + 0.05) * sr)]
    st = rec.create_stream(); st.accept_waveform(sr, clip); rec.decode_stream(st)
    hyp = st.result.text.strip()
    r = difflib.SequenceMatcher(None, norm(s['text']), norm(hyp)).ratio()
    tot += 1; ok += r
    flag = '' if r > 0.85 else '  <<<'
    print(f"{s['start']:6.2f} {r:.2f} | {s['text']}\n              -> {hyp}{flag}")
print('mean similarity', ok / tot)
