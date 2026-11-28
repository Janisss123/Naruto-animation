"""Original score + SFX cue sheet for the 'Reborn' film. Run with BUILD=build_r."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import numpy as np
import audio as A
from audio import *

def build_music_r():
    mus = Bus()
    S = SHOT
    # hook: ethereal swell -> hit on the child's gasp -> theme
    mus.add(choir([62, 65, 69], S['hook2'] + 0.3, 0.05, 0.4), 0.0, 0.35)
    mus.add(pad([50, 57, 62], S['hook2'] + 0.3, 900, 0.05, 0.3, 3), 0.0, 0.3)
    mus.add(sfx_riser(S['hook2']), 0.0, 0.35)
    mus.add(sfx_impact(1.0), S['hook2'], 0.6)
    mus.add(brass(DM['Dm'], 2.2, 0.01), S['hook3'], 0.3)
    section_drums(mus, S['hook3'], S['wake_n'] - 0.2, 'epic', 0.9)
    section_pad(mus, S['hook3'], S['wake_n'], ['Dm', 'Bb'], 0.15, 2000, 4, choir_g=0.12)
    # waking up: tender (wake_n .. meet)
    a, b = S['wake_n'], S['meet']
    section_pad(mus, a, b, ['F', 'C', 'Dm', 'Bb'], 0.13, 1300, 3)
    warm = [(69, 1), (72, 1), (74, 2), (72, 1), (70, 1), (69, 2), (67, 1), (65, 1), (67, 2), (69, 4),
            (65, 1), (67, 1), (69, 2), (72, 2), (70, 2), (69, 2), (67, 4)]
    melody(mus, a + 0.3, warm, B, 0.26, 'piano', -0.1)
    # reunion + training: hopeful driving (meet .. itachi)
    a, b = S['meet'], S['itachi']
    section_pad(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.13, 1800, 4, choir_g=0.06)
    section_ostinato(mus, S['meet2'], b, ['Dm', 'Bb', 'F', 'C'], 0.10, (0, 1, 2, 3, 2, 1, 2, 3), 4)
    section_drums(mus, S['train'], b - 0.2, 'epic', 0.95)
    theme = [(62, 1), (65, 1), (69, 2), (67, 1), (65, 0.5), (64, 0.5), (62, 2), (60, 1), (62, 1), (65, 1.5), (67, 0.5), (69, 4)]
    melody(mus, S['meet'] + 0.2, theme, B, 0.2, 'flute')
    melody(mus, S['train'], theme + theme, B, 0.22, 'flute')
    mus.add(sfx_impact(0.8), S['sharingan'] + 1.0, 0.4)
    # Itachi / Shisui: tense then relief (itachi .. list)
    a, b = S['itachi'], S['list']
    section_pad(mus, a, S['family'], ['Dm', 'Bb', 'Gm', 'A'], 0.15, 900, 4, choir_g=0.1)
    section_drums(mus, a + 0.4, S['itachi3'], 'pulse', 0.9)
    sad = [(69, 1), (67, 0.5), (65, 0.5), (64, 1), (62, 1), (65, 1.5), (64, 0.5), (62, 2), (57, 1), (58, 1), (60, 1), (62, 3)]
    melody(mus, S['itachi3'] + 0.2, sad, B, 0.26, 'piano')
    section_drums(mus, S['shisui'], S['family'], 'epic', 0.9)
    section_pad(mus, S['family'], b, ['Bb', 'F', 'C', 'D'], 0.15, 2000, 4, choir_g=0.15)
    # list / Kurama / Nagato (list .. notice)
    a, b = S['list'], S['notice']
    section_pad(mus, a, b, ['Bb', 'F', 'Gm', 'A', 'F', 'C', 'Dm', 'Bb'], 0.13, 1200, 3)
    melody(mus, a + 0.2, [(65, 1), (64, 1), (62, 2), (60, 1), (62, 1), (57, 2), (58, 1), (60, 1), (62, 1), (64, 1), (65, 2), (64, 2)], B, 0.24, 'piano')
    mus.add(sfx_growl(2.4), S['kurama'] + 0.2, 0.4)
    melody(mus, S['rain'] + 0.2, warm, B, 0.18, 'flute')
    # enemies notice (notice .. fight)
    a, b = S['notice'], S['fight']
    mus.add(sfx_impact(1.0), a, 0.55)
    section_pad(mus, a, b, ['Dm', 'Eb'], 0.18, 800, 4, choir_g=0.14)
    section_drums(mus, S['madara'], b, 'heavy', 1.0)
    mus.add(brass([38, 45, 50], 3.0, 0.3), S['madara'] + 1.6, 0.35)
    section_ostinato(mus, S['obito2'], b, ['Dm', 'Eb'], 0.1, (0, 3, 2, 3), 4)
    mus.add(sfx_riser(2.0), b - 2.0, 0.4)
    # battle (fight .. kaguya)
    a, b = S['fight'], S['kaguya']
    mus.add(sfx_impact(1.0), a, 0.55)
    section_pad(mus, a, S['twist'], ['Dm', 'Bb', 'F', 'C'], 0.15, 2400, 4, choir_g=0.14)
    section_ostinato(mus, a, S['twist'], ['Dm', 'Bb', 'F', 'C'], 0.12, (0, 1, 2, 3, 2, 1, 2, 3), 4)
    section_drums(mus, a, S['twist'] - 0.2, 'epic', 1.1)
    for k, ch in enumerate(['Dm', 'Bb', 'F', 'C'] * 2):
        t0 = a + k * 4 * B
        if t0 < S['twist'] - 0.5:
            mus.add(brass(DM[ch], 1.8), t0, 0.25)
    mus.add(choir([62, 65, 69, 74], S['twist'] - S['fight3'], 0.2, 0.6), S['fight3'], 0.3)
    mus.add(pad([50, 57, 62], S['final'] - S['twist'], 700, 0.2, 0.6, 3), S['twist'], 0.3)
    melody(mus, S['twist'] + 0.3, sad, B, 0.24, 'piano')
    section_pad(mus, S['final'], b, ['Bb', 'F', 'C', 'D'], 0.17, 2400, 4, choir_g=0.2)
    section_drums(mus, S['final'], b - 0.3, 'epic', 1.1)
    mus.add(sub_boom(4.0, 1.0), S['final2'], 0.6)
    # Kaguya cliffhanger + outro
    a = S['kaguya']
    mus.add(pad([38, 45, 51], S['outro'] - a + 0.5, 500, 0.1, 0.5, 3), a, 0.4)
    mus.add(choir([62, 63, 69], S['outro'] - a, 0.5, 0.6), a, 0.25)
    mus.add(sfx_impact(1.0), S['outro'] - 0.15, 0.6)
    mus.add(brass([38, 44, 50], 1.6, 0.01), S['outro'] - 0.15, 0.3)
    prog = ['Bb', 'F', 'C', 'Dm']
    section_pad(mus, S['outro'], TOTAL, prog, 0.14, 1600, 4, choir_g=0.1)
    melody(mus, S['outro'] + 0.2, theme, B, 0.2, 'flute')
    return mus

def build_sfx_r():
    fx = Bus()
    S = SHOT
    T = lambda shot, off=0.0: S[shot] + off
    fx.add(sfx_wind(2.4), 0.0, 0.25)
    fx.add(sfx_shatter(1.5) * 0.6, 1.8, 0.35)
    fx.add(sfx_whoosh(0.6, True, 400, 6000), T('hook2') - 0.3, 0.45)
    fx.add(sfx_heartbeat(), T('hook2', 0.1), 0.6)
    fx.add(sfx_whoosh(1.0, True, 300, 3000), T('hook3'), 0.3)
    fx.add(sfx_wind(4.0) * 0.5, T('wake_n2'), 0.12)
    fx.add(sfx_door(0.4), T('wake_s2', 0.5), 0.2)
    fx.add(sfx_wind(5.0), T('meet'), 0.15)
    fx.add(sfx_impact(0.4), T('meet2', 2.2), 0.3)
    fx.add(sfx_rasengan(2.5) * 0.6, T('weak'), 0.3)
    fx.add(sfx_whoosh(1.0, False, 200, 2000), T('weak2', 0.4), 0.3)
    fx.add(sfx_door(0.8), T('weak2', 1.95), 0.45)
    for k in range(6):
        fx.add(sfx_whoosh(0.3, True, 800, 4000) * 0.6, T('train', 0.3 + k * 0.3), 0.2, -0.5 + k * 0.2)
    fx.add(sfx_chidori(2.2), T('train2'), 0.3)
    fx.add(sfx_whoosh(0.5), T('sharingan', 0.9), 0.35)
    fx.add(sfx_whoosh(0.4), T('sharingan', 2.1), 0.35)
    fx.add(sfx_heartbeat(), T('itachi2', 0.6), 0.45)
    fx.add(sfx_chidori(2.5), T('shisui', 0.5), 0.25)
    fx.add(sfx_whoosh(1.5, True, 500, 4000), T('shisui', 2.0), 0.35)
    fx.add(sfx_growl(3.0), T('kurama', 0.3), 0.4)
    fx.add(sfx_rain(T('notice') - T('rain')), T('rain'), 0.18)
    fx.add(sfx_shatter(1.0), T('notice', 0.4), 0.45)
    fx.add(sfx_growl(2.5) * 0.6, T('madara', 1.6), 0.35)
    fx.add(sfx_whoosh(1.2, False, 300, 2000), T('obito'), 0.35)
    fx.add(sfx_wind(4.5), T('fight'), 0.2)
    fx.add(sfx_chidori(1.2), T('fight2', 0.1), 0.4)
    fx.add(sfx_whoosh(0.8, True, 200, 1500), T('fight2', 0.6), 0.4)
    fx.add(sfx_rasengan(1.2), T('fight2', 1.3), 0.35)
    fx.add(sfx_impact(1.0), T('fight3', 0.2), 0.7)
    fx.add(sfx_growl(3.0), T('fight3', 0.2), 0.5)
    fx.add(sfx_crack(0.6), T('twist', 0.3), 0.6)
    fx.add(sfx_shatter(1.2), T('twist', 1.0), 0.4)
    fx.add(sfx_whoosh(3.0, False, 200, 2000), T('twist2', 0.5), 0.35)
    fx.add(sfx_impact(1.0), T('final2', 0.1), 0.85)
    fx.add(sfx_thunder(3.0), T('final2', 0.1), 0.45)
    fx.add(sfx_whoosh(1.5, True, 300, 4000) * 0.6, T('kaguya', 2.4), 0.3)
    fx.add(sfx_wind(T('outro') - T('kaguya')), T('kaguya'), 0.12)
    fx.add(sfx_wind(6.0) * 0.6, T('outro'), 0.12)
    return fx

A.build_music = build_music_r
A.build_sfx = build_sfx_r
if __name__ == '__main__':
    A.main()
