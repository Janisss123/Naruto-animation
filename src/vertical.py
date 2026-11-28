"""Per-shot horizontal framing for the 9:16 cut. The 16:9 world (1920x1080) is rendered at
scale 1920/1080, so a 607.5 px wide window of the world fills the 1080x1920 frame.
focus(shot, t, d) returns the world-x center of that window."""
from gfx import ease, seg, lerp

CROP_W = 1080 * 1080 / 1920  # 607.5

def pan(a, b, t, d, t0=0.0, t1=None):
    t1 = d if t1 is None else t1
    return lerp(a, b, ease(seg(t, t0, t1)))

def focus(shot, t, d):
    F = {
        'hook': 960, 'hook2': 960, 'valley': 960, 'council': 960, 'cell2': 960, 'storm': 960,
        'pain_eyes': 960, 'pain_talk': 900, 'pain_talk2': 1000, 'headband': 960, 'cloak': 960,
        'rain': 1160, 'rain2': 960, 'konan': 960, 'itachi': 820, 'kurama': 960, 'kurama2': 980,
        'power': 960, 'kakashi2': 800, 'sasuke': 820, 'sasuke2': 830, 'twist': 960, 'twist2': 960,
        'tobi': 960, 'war2': 960, 'shinra': 960, 'mask': 960, 'madara': 900, 'arrive': 1040,
        'arrive2': 960, 'combo': 960, 'combo3': 960, 'ending': 960, 'ending_k': 900, 'ending2': 920,
        'outro': 960, 'cell': 820,
    }
    if shot in F:
        return F[shot]
    if shot == 'village':
        return 960 + 30 * t / d
    if shot == 'village2':
        return pan(250, 1700, t, d, 0.1, 2.2) if t < 2.3 else 960
    if shot == 'hand':
        return pan(560, 1420, t, d, 1.8, 3.4)
    if shot == 'power2':
        return pan(720, 1000, t, d, 0.2, 2.0)
    if shot == 'pain_nod':
        return pan(680, 1420, t, d, 1.5, 2.2)
    if shot == 'kakashi':
        return pan(760, 1150, t, d, 0.8, 2.4)
    if shot == 'war':
        return pan(550, 1400, t, d)
    if shot == 'war3':
        return pan(500, 1350, t, d)
    if shot == 'madara2':
        return pan(450, 1450, t, d, 0.0, 1.2)
    if shot == 'madara3':
        return pan(650, 1300, t, d, 0.3, 2.6)
    if shot == 'team7':
        return pan(560, 1380, t, d, 0.2, d - 0.2) if t < d * 0.5 else pan(1380, 960, t, d, d * 0.75, d)
    if shot == 'combo2':
        return 520 if t < d * 0.5 else 1420
    return 960

def clamp_focus(x):
    return max(CROP_W / 2, min(1920 - CROP_W / 2, x))
