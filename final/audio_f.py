"""Original score + SFX for 'What If Sasuke Killed Naruto at the Final Valley?'. Run with BUILD=build_f."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import numpy as np
import audio as A
from audio import *

def build_music_f():
    mus = Bus()
    S = SHOT
    theme = [(62, 1), (65, 1), (69, 2), (67, 1), (65, 0.5), (64, 0.5), (62, 2), (60, 1), (62, 1), (65, 1.5), (67, 0.5), (69, 4)]
    sad = [(69, 1), (67, 0.5), (65, 0.5), (64, 1), (62, 1), (65, 1.5), (64, 0.5), (62, 2), (57, 1), (58, 1), (60, 1), (62, 3)]
    # final battle: full epic from frame 1
    a, b = 0.0, S['words']
    mus.add(sfx_impact(1.0), 0.0, 0.6)
    section_pad(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.15, 2400, 4, choir_g=0.15)
    section_ostinato(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.12, (0, 1, 2, 3, 2, 1, 2, 3), 4)
    section_drums(mus, a, S['fall'] + 2.3, 'epic', 1.1)
    for k, ch in enumerate(['Dm', 'Bb', 'F', 'C'] * 2):
        t0 = a + k * 4 * B
        if t0 < S['fall']:
            mus.add(brass(DM[ch], 1.8), t0, 0.25)
    melody(mus, S['hook2'], theme, B, 0.22, 'flute')
    mus.add(sub_boom(4.0, 1.0), S['fall'] + 2.4, 0.6)
    # death & grief (words .. revolution)
    a, b = S['words'], S['revolution']
    section_pad(mus, a, b, ['Dm', 'Bb', 'Gm', 'A'], 0.15, 900, 4, choir_g=0.1)
    melody(mus, a + 0.3, sad, B, 0.28, 'piano')
    melody(mus, S['kakashi'] + 0.2, sad, B, 0.26, 'piano')
    melody(mus, S['hinata'] + 0.4, [(65, 1), (64, 1), (62, 2), (60, 1), (62, 1), (57, 2), (58, 1), (60, 1), (62, 1), (64, 1), (65, 2), (64, 2)], B, 0.24, 'flute')
    # revolution & war: cold, menacing (revolution .. sky)
    a, b = S['revolution'], S['sky']
    mus.add(sfx_impact(0.9), a, 0.5)
    section_pad(mus, a, b, ['Dm', 'Eb'], 0.17, 900, 4, choir_g=0.14)
    section_drums(mus, a, S['nations'], 'heavy', 1.0)
    mus.add(brass([38, 45, 50], 3.0, 0.3), a, 0.35)
    section_drums(mus, S['nations'], b - 0.2, 'epic', 1.0)
    section_ostinato(mus, S['nations'], b, ['Dm', 'Bb', 'Gm', 'A'], 0.1, (0, 1, 2, 3), 4)
    melody(mus, S['leaders'], theme, B, 0.22, 'flute')
    # Otsutsuki invasion: dread (sky .. twist)
    a, b = S['sky'], S['twist']
    mus.add(sfx_impact(1.0), a, 0.6)
    mus.add(pad([38, 39, 45], b - a, 500, 0.3, 0.6, 3), a, 0.4)
    mus.add(choir([62, 63, 69], b - a, 0.5, 0.6), a, 0.22)
    section_drums(mus, S['otsutsuki'], S['realize'], 'heavy', 1.0)
    melody(mus, S['realize'] + 0.2, [(62, 2), (61, 2), (58, 2), (57, 4)], B, 0.24, 'piano')
    mus.add(sfx_impact(0.9), S['alone'] + 0.6, 0.5)
    # twist & combined strike: rising hope (twist .. rinne)
    a, b = S['twist'], S['rinne']
    section_pad(mus, a, S['together'], ['Bb', 'F', 'C', 'Dm'], 0.15, 1600, 4, choir_g=0.12)
    melody(mus, a + 0.2, [(69, 1), (72, 1), (74, 2), (72, 1), (70, 1), (69, 2), (67, 1), (65, 1), (67, 2), (69, 4)], B, 0.24, 'flute')
    mus.add(sfx_riser(2.0), S['together'] - 2.0, 0.4)
    section_pad(mus, S['together'], b, ['Dm', 'Bb', 'F', 'C'], 0.16, 2600, 4, choir_g=0.18)
    section_drums(mus, S['together'], S['fade'] - 0.2, 'epic', 1.15)
    mus.add(sub_boom(4.0, 1.0), S['win'], 0.6)
    melody(mus, S['fade'] + 0.2, sad[:8], B, 0.24, 'piano')
    # rinne rebirth & ending (rinne .. end): emotional major
    a = S['rinne']
    mus.add(choir([62, 66, 69, 74], S['wake'] - a + 0.5, 1.0, 1.0), a, 0.28)
    prog = ['Bb', 'F', 'C', 'Dm', 'Bb', 'F', 'C', 'D']
    section_pad(mus, a, TOTAL, prog, 0.15, 1600, 4, choir_g=0.1)
    end_theme = [(65, 1), (69, 1), (72, 2), (70, 1), (69, 1), (67, 2), (69, 1), (65, 1), (67, 2), (64, 2),
                 (65, 1), (69, 1), (72, 2), (74, 1), (72, 1), (70, 2), (69, 1), (67, 1), (69, 4), (66, 6)]
    melody(mus, S['wake'], end_theme, B, 0.24, 'flute')
    melody(mus, a + 0.3, [(62, 2), (66, 2), (69, 4)], B, 0.2, 'piano')
    mus.add(brass(DM['D'], 5.0, 0.2), TOTAL - 7.5, 0.2)
    return mus

def build_sfx_f():
    fx = Bus()
    S = SHOT
    T = lambda shot, off=0.0: S[shot] + off
    fx.add(sfx_chidori(3.0), 0.0, 0.35, 0.3)
    fx.add(sfx_rasengan(3.0), 0.0, 0.3, -0.3)
    fx.add(sfx_whoosh(1.4, True, 200, 2000), T('hook2', 0.3), 0.45)
    fx.add(sfx_impact(1.0), T('hook2', 1.8), 0.85)
    fx.add(sfx_thunder(3.0), T('hook2', 1.8), 0.45)
    for k in range(6):
        fx.add(sfx_impact(0.6), T('clash', k * 0.9), 0.4, -0.4 + k * 0.15)
        fx.add(sfx_whoosh(0.4, k % 2 == 0, 600, 4000), T('clash', k * 0.9 - 0.2), 0.3)
    fx.add(sfx_chidori(2.4), T('fall'), 0.4, 0.3)
    fx.add(sfx_impact(1.0), T('fall', 2.4), 0.8)
    fx.add(sfx_heartbeat(), T('fall', 3.0), 0.7)
    fx.add(sfx_heartbeat(), T('fall', 4.2), 0.5)
    fx.add(sfx_rain(T('haunt') - T('words', 2.0)), T('words', 2.0), 0.25)
    fx.add(sfx_thunder(4.0), T('rain', 0.5), 0.4)
    fx.add(sfx_rain(T('revolution') - T('kakashi')), T('kakashi'), 0.2)
    fx.add(sfx_whoosh(1.0, True, 1000, 5000) * 0.5, T('hinata', 0.5), 0.25)
    fx.add(sfx_wind(T('nations') - T('revolution')), T('revolution'), 0.15)
    fx.add(sfx_growl(2.0) * 0.5, T('feared', 0.3), 0.25)
    for k, tt in enumerate((1.0, 1.8, 2.6)):
        fx.add(sfx_impact(0.7), T('war', tt), 0.35, -0.5 + k * 0.5)
    fx.add(sfx_thunder(3.0), T('sky', 0.1), 0.6)
    fx.add(sfx_shatter(1.5), T('sky', 0.1), 0.4)
    fx.add(sfx_whoosh(2.0, False, 200, 2000), T('otsutsuki'), 0.35)
    fx.add(sfx_rasengan(3.5, True) * 0.6, T('momo'), 0.3)
    fx.add(sfx_rain(T('falls') - T('nonaruto')), T('nonaruto'), 0.2)
    for k in range(3):
        fx.add(sfx_impact(0.6), T('falls', 0.3 + k * 1.0), 0.35)
    fx.add(sfx_shatter(1.5), T('alone', 0.6), 0.5)
    fx.add(sfx_impact(1.0), T('alone', 0.6), 0.6)
    fx.add(sfx_whoosh(1.5, True, 300, 4000) * 0.6, T('twist', 0.5), 0.3)
    fx.add(sfx_heartbeat(), T('twist2', 4.0), 0.5)
    fx.add(sfx_chidori(4.0), T('together'), 0.4, 0.3)
    fx.add(sfx_rasengan(4.0), T('together'), 0.35, -0.3)
    fx.add(sfx_impact(1.0), T('win'), 0.9)
    fx.add(sfx_thunder(3.0), T('win'), 0.5)
    fx.add(sfx_wind(T('rinne') - T('fade')), T('fade'), 0.15)
    fx.add(sfx_whoosh(2.0, True, 500, 6000) * 0.6, T('rinne', 2.2), 0.35)
    fx.add(sfx_wind(TOTAL - T('wake')), T('wake'), 0.12)
    return fx

A.build_music = build_music_f
A.build_sfx = build_sfx_f
if __name__ == '__main__':
    A.main()
