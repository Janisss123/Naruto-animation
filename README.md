# What If Naruto Joined the Akatsuki? — procedural anime short

A 2:30 (150 s), 1920×1080, 30 fps fan-animation built entirely from code. No footage or images from the anime are used. The voice, music and sound effects are all generated.

| Part | How it is made |
|---|---|
| Story & narration script | `src/script.py` (48 lines of narration with a shot id per line) |
| Voice | [Kokoro-82M](https://github.com/thewh1teagle/kokoro-onnx), an open-weight Apache-2.0 TTS model running locally. It blends two American male voices (`am_fenrir` + `am_michael`). Japanese names use custom IPA so they are pronounced correctly (`src/tts.py`). |
| Characters, backgrounds, FX | Vector drawing with [Skia](https://github.com/kyamagu/skia-python) (`src/chars.py`, `src/fx.py`, `src/shots.py`) |
| Film assembly | `src/render.py`: 49 shots with camera moves, fades and flash transitions. It also draws the title (first 3 s only) and subtitles synced to each narration line, and renders on 4 parallel workers. |
| Music & SFX | Original score and sound design synthesized with NumPy/SciPy (`src/audio.py`), plus sidechain ducking under the voice. The final track is normalized to -14 LUFS. |
| QA | `src/verify_asr.py` transcribes the mix with Whisper (sherpa-onnx) and compares it against the script. |

## Rebuild
```bash
pip install kokoro-onnx soundfile scipy skia-python sherpa-onnx pillow
# model files: kokoro-v1.0.onnx + voices-v1.0.bin -> /opt/tts (GitHub release "model-files-v1.0" of thewh1teagle/kokoro-onnx)
python3 src/tts.py 1.17          # narration + timeline
python3 src/audio.py             # score, sfx, mix
python3 src/render.py video 4    # frames -> build/video.mp4
bash src/mux.sh                  # final MP4 in out/
python3 src/thumbnail.py         # out/thumbnail.png
```

The fonts in `assets/fonts` are Bangers and Anton (SIL Open Font License).
Naruto and its characters © Masashi Kishimoto / Shueisha / Studio Pierrot. This is a non-commercial fan work.
