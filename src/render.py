"""Render the film. Usage:
  python3 src/render.py stills t1 t2 ...      -> build/still_<t>.png
  python3 src/render.py video [workers]       -> build/video.mp4 (silent)"""
import sys, json, os, subprocess, math
sys.path.insert(0, os.path.dirname(__file__))
import skia
from gfx import *
from fx import vignette, grain, flash
BUILD = os.environ.get('BUILD', 'build')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', os.environ.get('PROJ', 'src')))
import importlib
_shm = importlib.import_module(os.environ.get('SHOTS_MOD', 'shots'))
SHOTS = _shm.SHOTS
TITLE = getattr(_shm, 'TITLE', ('WHAT IF NARUTO', 'JOINED THE AKATSUKI?'))
import fx as fxmod
from vertical import focus, clamp_focus, CROP_W

VERT = os.environ.get('VERT') == '1'
OW_, OH_ = (1080, 1920) if VERT else (W, H)
VS = 1920 / 1080

TOTAL = 150.0
NFRAMES = int(TOTAL * FPS)
TL = json.load(open(ROOT + '/' + BUILD + '/timeline.json'))
SEGS = TL['segments']

def build_shots():
    shots = []
    for s in SEGS:
        if not shots or shots[-1]['id'] != s['shot']:
            shots.append(dict(id=s['shot'], start=s['start']))
    shots[0]['start'] = 0.0
    for i, sh in enumerate(shots):
        sh['end'] = shots[i + 1]['start'] if i + 1 < len(shots) else TOTAL
    return shots
SHOTLIST = build_shots()

def subtitle_lines(text, f, maxw=1560):
    words = text.split()
    if f.measureText(text) <= maxw:
        return [text]
    best = None
    for i in range(1, len(words)):
        a, b = ' '.join(words[:i]), ' '.join(words[i:])
        m = max(f.measureText(a), f.measureText(b))
        if best is None or m < best[0]:
            best = (m, [a, b])
    if best[0] <= maxw:
        return best[1]
    # balanced greedy wrap onto as many lines as needed
    n = 3
    while True:
        target = f.measureText(text) / n
        lines, cur = [], ''
        for w_ in words:
            cand = (cur + ' ' + w_).strip()
            if cur and (f.measureText(cand) > maxw or (f.measureText(cur) >= target and len(lines) < n - 1)):
                lines.append(cur); cur = w_
            else:
                cur = cand
        lines.append(cur)
        if max(f.measureText(x) for x in lines) <= maxw or n >= 5:
            return lines
        n += 1

def draw_subs(c, T):
    active = None
    for i, s in enumerate(SEGS):
        nxt = SEGS[i + 1]['start'] if i + 1 < len(SEGS) else TOTAL
        if s['start'] - 0.03 <= T < min(s['end'] + 0.45, nxt - 0.02):
            active = s
    if not active:
        return
    f = font('inter_xb', 62 if VERT else 50)
    lines = subtitle_lines(active['text'], f, 940 if VERT else 1560)
    lh = 76 if VERT else 60
    y0 = (1560 if VERT else 1018) - (len(lines) - 1) * lh
    a = min(1.0, (T - active['start'] + 0.03) / 0.08)
    for k, ln in enumerate(lines):
        y = y0 + k * lh
        tw = f.measureText(ln)
        blob = skia.TextBlob.MakeFromString(ln, f)
        x = OW_ / 2 - tw / 2
        c.drawTextBlob(blob, x + 3, y + 4, P(hexc('#000000', 0.55 * a), blur=5))
        c.drawTextBlob(blob, x, y, P(hexc('#000000', a), stroke=9))
        c.drawTextBlob(blob, x, y, P(hexc('#ffffff', a)))

def draw_title(c, T):
    if T >= 3.0:
        return
    pop = ease_out(seg(T, 0.0, 0.35))
    fade = 1 - seg(T, 2.55, 2.95)
    if fade <= 0:
        return
    s = 0.6 + 0.4 * pop + 0.03 * T
    c.save()
    if VERT:
        c.translate(OW_ / 2, 1230 if len(TITLE) <= 2 else 1180)
        c.scale(s * 0.92, s * 0.92)
    else:
        c.translate(W / 2, 800)
        c.scale(s, s)
    c.saveLayer(None, P(alpha=fade * pop))
    if len(TITLE) > 2:
        n = len(TITLE)
        y = -(n - 1) * 62
        for k, ln in enumerate(TITLE):
            big = k == n - 1
            size = 150 if big else 100
            f = font('bangers', size)
            wmax = 1000 if VERT else 1500
            tw = f.measureText(ln) + 4 * len(ln)
            if tw > wmax:
                f = font('bangers', size * wmax / tw)
            fill = lin(0, y - size, 0, y, [hexc('#ffb02a'), hexc('#ff5a10'), hexc('#d01818')], [0, 0.5, 1]) if big else \
                   lin(0, y - size, 0, y, [hexc('#ffffff'), hexc('#ffe9a8')])
            text_center(c, ln, 0, y, f, fill, hexc('#120808'), 16, hexc('#ff3010', 0.85), 26, spacing=4)
            y += 150 if k == n - 2 else 108
        sw = 900 * ease_out(seg(T, 0.2, 0.6))
        c.drawPath(poly([(-sw / 2, y - 80), (sw / 2, y - 88), (sw / 2 - 30, y - 70), (-sw / 2 + 20, y - 65)]), P(hexc('#d01818')))
        c.restore(); c.restore()
        return
    f1 = font('bangers', 112)
    f2 = font('bangers', 124)
    fill1 = lin(0, -110, 0, 0, [hexc('#ffffff'), hexc('#ffe9a8')])
    fill2 = lin(0, 20, 0, 140, [hexc('#ffb02a'), hexc('#ff5a10'), hexc('#d01818')], [0, 0.5, 1])
    text_center(c, TITLE[0], 0, -10, f1, fill1, hexc('#120808'), 16, hexc('#ff3010', 0.85), 26, spacing=4)
    text_center(c, TITLE[1], 0, 112, f2, fill2, hexc('#120808'), 16, hexc('#ff2010', 0.9), 30, spacing=4)
    # slash underline
    sw = 1000 * ease_out(seg(T, 0.2, 0.6))
    c.drawPath(poly([(-sw / 2, 135), (sw / 2, 127), (sw / 2 - 30, 145), (-sw / 2 + 20, 150)]), P(hexc('#d01818')))
    c.restore()
    c.restore()

def shot_at(T):
    for i, sh in enumerate(SHOTLIST):
        if sh['start'] <= T < sh['end']:
            return i, sh
    return len(SHOTLIST) - 1, SHOTLIST[-1]

def render_scene(c, i, T):
    sh = SHOTLIST[i]
    fn, _ = SHOTS[sh['id']]
    c.save()
    t, d = T - sh['start'], sh['end'] - sh['start']
    if VERT:
        fxx = clamp_focus((getattr(_shm, 'focus', None) or focus)(sh['id'], t, d))
        c.scale(VS, VS)
        c.translate(-(fxx - CROP_W / 2), 0)
        fxmod.VIEW = (fxx, H / 2, H * 0.62)
    fn(c, t, d)
    c.restore()

TRANS = 0.3

def render_frame(surface, fi):
    T = fi / FPS
    c = surface.getCanvas()
    c.clear(hexc('#000000'))
    i, sh = shot_at(T)
    render_scene(c, i, T)
    _, mode = SHOTS[sh['id']]
    lt = T - sh['start']
    if i > 0 and lt < TRANS:
        k = lt / TRANS
        if mode == 'fade':
            prev = SHOTLIST[i - 1]
            c.saveLayer(None, P(alpha=1 - ease(k)))
            render_scene(c, i - 1, prev['end'] - 1e-3 + lt * 0.5)
            c.restore()
        elif mode == 'flash':
            flash(c, (1 - k) ** 2 * 0.95)
    if VERT:
        c.save(); c.scale(VS, VS); grain(c, T, 0.05); c.restore()
    else:
        grain(c, T, 0.05)
    draw_title(c, T)
    draw_subs(c, T)

def frame_bytes(surface):
    img = surface.makeImageSnapshot()
    return img.tobytes() if hasattr(img, 'tobytes') else bytes(img.toarray(colorType=skia.kRGBA_8888_ColorType))

def render_range(a, b, out):
    surface = skia.Surface(OW_, OH_)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{OW_}x{OH_}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-g', '60', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(a, b):
        render_frame(surface, fi)
        arr = surface.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
        p.stdin.write(arr.tobytes())
        if (fi - a) % 150 == 0:
            print(f'[{out}] frame {fi}/{b}', flush=True)
    p.stdin.close(); p.wait()

def main():
    mode = sys.argv[1]
    os.makedirs(ROOT + '/' + BUILD, exist_ok=True)
    if mode == 'stills':
        surface = skia.Surface(OW_, OH_)
        for ts in sys.argv[2:]:
            T = float(ts)
            render_frame(surface, int(round(T * FPS)))
            surface.makeImageSnapshot().save(ROOT + '/' + BUILD + f'/{"v" if VERT else ""}still_{ts}.png')
    elif mode == 'chunk':
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        render_range(a, b, out)
    elif mode == 'video':
        nw = int(sys.argv[2]) if len(sys.argv) > 2 else 4
        nchunks = nw * 3
        bounds = [round(NFRAMES * k / nchunks) for k in range(nchunks + 1)]
        jobs = []
        procs = []
        files = []
        for k in range(nchunks):
            out = ROOT + '/' + BUILD + f'/{"v" if VERT else ""}chunk_{k:02d}.mp4'
            files.append(out)
            jobs.append([sys.executable, __file__, 'chunk', str(bounds[k]), str(bounds[k + 1]), out])
        running = []
        while jobs or running:
            while jobs and len(running) < nw:
                running.append(subprocess.Popen(jobs.pop(0)))
            for pr in running[:]:
                if pr.poll() is not None:
                    if pr.returncode != 0:
                        raise SystemExit('chunk failed')
                    running.remove(pr)
            import time; time.sleep(0.5)
        with open(ROOT + '/' + BUILD + f'/{"v" if VERT else ""}chunks.txt', 'w') as fh:
            for f in files:
                fh.write(f"file '{f}'\n")
        subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', ROOT + '/' + BUILD + f'/{"v" if VERT else ""}chunks.txt', '-c', 'copy', ROOT + '/' + BUILD + ('/vert_video.mp4' if VERT else '/video.mp4')])
        print('done')

if __name__ == '__main__':
    main()
