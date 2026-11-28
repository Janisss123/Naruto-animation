"""Low level drawing helpers on top of skia."""
import math, random
import numpy as np
import skia

W, H = 1920, 1080
FPS = 30
ROOT = __file__.rsplit('/', 2)[0]

def hexc(h, a=1.0):
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(ch * 2 for ch in h)
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return skia.Color(r, g, b, int(max(0, min(1, a)) * 255))

def rgba(r, g, b, a=1.0):
    return skia.Color(int(r), int(g), int(b), int(max(0, min(1, a)) * 255))

def mix(c1, c2, t):
    t = max(0.0, min(1.0, t))
    f = lambda g: int(g(c1) * (1 - t) + g(c2) * t)
    return skia.ColorSetARGB(f(skia.ColorGetA), f(skia.ColorGetR), f(skia.ColorGetG), f(skia.ColorGetB))

def with_alpha(c, a):
    return skia.ColorSetA(c, int(max(0, min(1, a)) * 255))

def P(color=None, stroke=None, blur=None, shader=None, blend=None, cap='round', alpha=None, join='round'):
    p = skia.Paint(AntiAlias=True)
    if color is not None:
        p.setColor(color)
    if alpha is not None:
        p.setAlphaf(max(0.0, min(1.0, alpha)))
    if stroke is not None:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        p.setStrokeCap({'round': skia.Paint.kRound_Cap, 'butt': skia.Paint.kButt_Cap, 'square': skia.Paint.kSquare_Cap}[cap])
        p.setStrokeJoin({'round': skia.Paint.kRound_Join, 'miter': skia.Paint.kMiter_Join}[join])
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if shader is not None:
        p.setShader(shader)
    if blend:
        p.setBlendMode({'add': skia.BlendMode.kPlus, 'screen': skia.BlendMode.kScreen,
                        'multiply': skia.BlendMode.kMultiply, 'overlay': skia.BlendMode.kOverlay,
                        'srcatop': skia.BlendMode.kSrcATop, 'dstout': skia.BlendMode.kDstOut,
                        'color_dodge': skia.BlendMode.kColorDodge}[blend])
    return p

def lin(x0, y0, x1, y1, colors, pos=None):
    return skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], colors, pos)

def rad(x, y, r, colors, pos=None):
    return skia.GradientShader.MakeRadial(skia.Point(x, y), max(r, 0.01), colors, pos)

def poly(pts, close=True):
    path = skia.Path()
    path.moveTo(*pts[0])
    for q in pts[1:]:
        path.lineTo(*q)
    if close:
        path.close()
    return path

def smooth(pts, close=True, tension=0.5):
    """Catmull-Rom through points -> cubic path."""
    n = len(pts)
    path = skia.Path()
    path.moveTo(*pts[0])
    rng = range(n if close else n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if (close or i > 0) else pts[i]
        p1 = pts[i]
        p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (close or i + 2 < n) else pts[(i + 1) % n]
        k = tension / 3 * 2
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 2, p1[1] + (p2[1] - p0[1]) * k / 2)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 2, p2[1] - (p3[1] - p1[1]) * k / 2)
        path.cubicTo(*c1, *c2, *p2)
    if close:
        path.close()
    return path

def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

def ease_out(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3

def ease_in(t):
    t = max(0.0, min(1.0, t))
    return t ** 3

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def seg(t, a, b):
    """0..1 progress of t across [a,b]"""
    return clamp((t - a) / (b - a)) if b > a else float(t >= b)

def lerp(a, b, t):
    return a + (b - a) * t

# ------------------------------------------------------------------ noise textures
_noise_cache = {}

def _fbm(size, octaves, seed, base=4):
    rng = np.random.default_rng(seed)
    acc = np.zeros((size, size), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        n = base * (2 ** o)
        g = rng.random((n, n)).astype(np.float32)
        # tileable bicubic-ish upsample via repeat + smooth interpolation
        xs = np.linspace(0, n, size, endpoint=False)
        i0 = np.floor(xs).astype(int); f = xs - i0; f = f * f * (3 - 2 * f)
        i1 = (i0 + 1) % n
        rows = g[i0][:, i0] * (1 - f)[None, :] + g[i0][:, i1] * f[None, :]
        rows1 = g[i1][:, i0] * (1 - f)[None, :] + g[i1][:, i1] * f[None, :]
        layer = rows * (1 - f)[:, None] + rows1 * f[:, None]
        acc += layer * amp
        tot += amp
        amp *= 0.5
    acc /= tot
    acc = (acc - acc.min()) / (acc.max() - acc.min())
    return acc

def noise_image(name, size=512, octaves=6, seed=1, color=(255, 255, 255), contrast=1.6, bias=0.0, base=4):
    key = (name, size, octaves, seed, color, contrast, bias)
    if key in _noise_cache:
        return _noise_cache[key]
    n = _fbm(size, octaves, seed, base)
    a = np.clip((n - 0.5) * contrast + 0.5 + bias, 0, 1)
    img = np.zeros((size, size, 4), np.uint8)
    # premultiplied
    img[..., 0] = (color[0] * a).astype(np.uint8)
    img[..., 1] = (color[1] * a).astype(np.uint8)
    img[..., 2] = (color[2] * a).astype(np.uint8)
    img[..., 3] = (255 * a).astype(np.uint8)
    im = skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    _noise_cache[key] = im
    return im

def draw_noise_layer(c, img, x, y, w, h, alpha=1.0, blend=None, tile_off=(0, 0)):
    """Draw tileable noise image tiled across rect with offset."""
    sh = img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat,
                        skia.SamplingOptions(skia.FilterMode.kLinear),
                        skia.Matrix.Translate(tile_off[0], tile_off[1]).preScale(w / img.width(), h / img.height()))
    p = P(shader=sh, alpha=alpha, blend=blend)
    c.drawRect(skia.Rect(x, y, x + w * 3, y + h * 3), p)

# ------------------------------------------------------------------ fonts
_fonts = {}
def font(name, size):
    paths = {
        'bangers': ROOT + '/assets/fonts/bangers.ttf',
        'anton': ROOT + '/assets/fonts/anton.ttf',
        'inter_black': '/usr/share/fonts/opentype/inter/Inter-Black.otf',
        'inter_xb': '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',
    }
    if name not in _fonts:
        _fonts[name] = skia.Typeface.MakeFromFile(paths[name])
    f = skia.Font(_fonts[name], size)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f

def text_center(c, s, x, y, f, fill, outline=None, ow=0, glow=None, glow_r=0, spacing=0):
    if spacing:
        widths = [f.measureText(ch) + spacing for ch in s]
        tw = sum(widths) - spacing
        cx = x - tw / 2
        items = []
        for ch, wd in zip(s, widths):
            items.append((ch, cx)); cx += wd
    else:
        tw = f.measureText(s)
        items = [(s, x - tw / 2)]
    for ch, xx in items:
        blob = skia.TextBlob.MakeFromString(ch, f)
        if glow is not None:
            c.drawTextBlob(blob, xx, y, P(glow, blur=glow_r))
        if outline is not None:
            c.drawTextBlob(blob, xx, y, P(outline, stroke=ow))
        c.drawTextBlob(blob, xx, y, P(fill) if not isinstance(fill, skia.Shader) else P(shader=fill))
    return tw
