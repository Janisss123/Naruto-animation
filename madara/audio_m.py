"""Original score + SFX for 'What If Madara Became Naruto's Sensei?'. Run with BUILD=build_m."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import numpy as np
import audio as A
from audio import *

def build_music_m():
    mus = Bus()
    S = SHOT
    # hook: instant hit, ominous choir, taiko pulse, clash at hook2
    mus.add(sfx_impact(1.0), 0.0, 0.6)
    mus.add(brass([38, 45, 50], 2.6, 0.01), 0.0, 0.35)
    mus.add(choir([62, 65, 69], S['cave'] + 0.4, 0.1, 0.8), 0.0, 0.3)
    for k in range(int(S['cave'] / B)):
        mus.add(taiko(1.0 if k % 2 == 0 else 1.3, 1.2, 0.9), k * B, 0.5)
    mus.add(sfx_riser(1.6), S['hook2'] + 0.2, 0.3)
    # cave / discovery: dark, sparse (cave .. train)
    a, b = S['cave'], S['train']
    section_pad(mus, a, b, ['Dm', 'Eb', 'Dm', 'Bb'], 0.15, 800, 4, choir_g=0.08)
    section_drums(mus, a + 0.4, S['find'], 'pulse', 0.8)
    melody(mus, S['find'] + 0.3, [(69, 1), (67, 0.5), (65, 0.5), (64, 1), (62, 1), (65, 1.5), (64, 0.5), (62, 2), (57, 1), (58, 1), (60, 1), (62, 3)], B, 0.26, 'piano')
    mus.add(sfx_impact(0.6), S['find3'], 0.35)
    # training: driving, hopeful (train .. kurama)
    a, b = S['train'], S['kurama']
    section_pad(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.13, 1800, 4, choir_g=0.06)
    section_ostinato(mus, a, S['laugh'], ['Dm', 'Bb', 'F', 'C'], 0.11, (0, 1, 2, 3, 2, 1, 2, 3), 4)
    section_drums(mus, a, S['laugh'] - 0.2, 'epic', 0.95)
    theme = [(62, 1), (65, 1), (69, 2), (67, 1), (65, 0.5), (64, 0.5), (62, 2), (60, 1), (62, 1), (65, 1.5), (67, 0.5), (69, 4)]
    melody(mus, a + 0.2, theme + theme, B, 0.22, 'flute')
    warm = [(65, 1), (67, 1), (69, 2), (72, 1), (70, 1), (69, 2), (67, 1), (65, 1), (67, 2), (64, 2), (65, 4)]
    melody(mus, S['laugh'] + 0.2, warm, B, 0.26, 'piano', -0.1)
    # Kurama: build to power (kurama .. academy)
    a, b = S['kurama'], S['academy']
    section_pad(mus, a, b, ['Dm', 'Bb', 'C', 'D'], 0.16, 1500, 4, choir_g=0.14)
    section_drums(mus, a, S['kurama2'], 'heavy', 0.9)
    mus.add(sfx_growl(2.5), a + 0.3, 0.4)
    mus.add(sfx_impact(1.0), S['kurama2'] + 0.2, 0.55)
    section_drums(mus, S['kurama2'] + 0.2, b - 0.2, 'epic', 1.0)
    melody(mus, S['kurama2'] + 0.2, theme, B, 0.24, 'flute')
    # notice: tension (academy .. reveal)
    a, b = S['academy'], S['reveal']
    section_pad(mus, a, b, ['Dm', 'Bb', 'Gm', 'A'], 0.14, 1200, 4, choir_g=0.08)
    section_ostinato(mus, a, b, ['Dm', 'Bb', 'Gm', 'A'], 0.09, (0, 1, 0, 3), 4)
    section_drums(mus, a, b - 0.2, 'pulse', 1.0)
    mus.add(sfx_impact(0.7), S['kakashi'] + 0.45 * (S['sasuke'] - S['kakashi']), 0.4)
    # the dream: eerie and beautiful (reveal .. young)
    a, b = S['reveal'], S['young']
    mus.add(sfx_impact(0.9), a, 0.45)
    mus.add(choir([62, 65, 69, 74], S['parents'] - a + 0.5, 0.5, 1.0), a, 0.3)
    section_pad(mus, a, S['parents'], ['Dm', 'Eb'], 0.15, 900, 4)
    section_pad(mus, S['parents'], S['choice'], ['F', 'C'], 0.15, 2000, 4, choir_g=0.12)
    melody(mus, S['parents'] + 0.1, [(72, 1), (74, 1), (76, 2), (74, 1), (72, 1), (69, 2)], B, 0.24, 'piano')
    section_pad(mus, S['choice'], b, ['Dm', 'Bb', 'Gm', 'A'], 0.15, 1000, 4)
    melody(mus, S['choice2'] + 0.3, [(69, 1), (67, 1), (65, 2), (64, 1), (65, 1), (62, 4)], B, 0.25, 'piano')
    mus.add(sfx_riser(1.8), b - 1.8, 0.4)
    # battle (young .. twist)
    a, b = S['young'], S['twist']
    mus.add(sfx_impact(1.0), a, 0.6)
    section_pad(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.15, 2500, 4, choir_g=0.16)
    section_ostinato(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.12, (0, 1, 2, 3, 2, 1, 2, 3), 4)
    section_drums(mus, a, b - 0.3, 'epic', 1.1)
    for k, ch in enumerate(['Dm', 'Bb', 'F', 'C'] * 4):
        t0 = a + k * 4 * B
        if t0 < b - 0.5:
            mus.add(brass(DM[ch], 1.8), t0, 0.25)
    melody(mus, S['battle2'], theme + theme, B, 0.24, 'flute')
    mus.add(sub_boom(4.0, 1.0), S['battle'] + 1.4, 0.6)
    # twist & ending: emotional resolution in major
    a = S['twist']
    prog = ['Bb', 'F', 'C', 'Dm', 'Bb', 'F', 'C', 'D']
    section_pad(mus, a, TOTAL, prog, 0.15, 1600, 4, choir_g=0.12)
    end_theme = [(65, 1), (69, 1), (72, 2), (70, 1), (69, 1), (67, 2), (69, 1), (65, 1), (67, 2), (64, 2),
                 (65, 1), (69, 1), (72, 2), (74, 1), (72, 1), (70, 2), (69, 1), (67, 1), (69, 4), (66, 6)]
    melody(mus, a + 0.3, end_theme, B, 0.22, 'piano', -0.1)
    melody(mus, S['ending'], end_theme, B, 0.2, 'flute')
    mus.add(choir([62, 66, 69, 74], 7.0, 0.5, 4.0), TOTAL - 7.5, 0.28)
    mus.add(brass(DM['D'], 5.0, 0.2), TOTAL - 7.5, 0.2)
    return mus

def build_sfx_m():
    fx = Bus()
    S = SHOT
    T = lambda shot, off=0.0: S[shot] + off
    fx.add(sfx_whoosh(0.5, True, 600, 5000), 0.0, 0.4)
    fx.add(sfx_whoosh(1.4, True, 200, 2000), T('hook2', 0.3), 0.45)
    fx.add(sfx_impact(1.0), T('hook2', 1.8), 0.8)
    fx.add(sfx_thunder(3.0), T('hook2', 1.8), 0.4)
    fx.add(sfx_growl(2.5) * 0.4, T('cave', 0.3), 0.25)
    fx.add(sfx_wind(T('train') - T('find')), T('find'), 0.18)
    for k in range(8):
        fx.add(sfx_door(0.5), T('find', 0.05 + k / 2.2), 0.25)
    fx.add(sfx_growl(2.0), T('find2', 0.1), 0.35)
    fx.add(sfx_wind(T('kurama') - T('train')) * 0.6, T('train'), 0.1)
    for k in range(6):
        fx.add(sfx_door(0.6), T('train2', 2.3 + k / 3), 0.3)
    for k in range(5):
        fx.add(sfx_whoosh(0.3, True, 800, 4000) * 0.6, T('train2', 4.4 + k * 0.3), 0.2)
    fx.add(sfx_growl(3.0), T('kurama', 0.3), 0.4)
    fx.add(sfx_whoosh(1.5, True, 100, 1500), T('kurama2', 0.2), 0.45)
    fx.add(sfx_whoosh(0.4, True, 500, 5000), T('academy', 0.5), 0.45)
    fx.add(sfx_impact(0.8), T('academy', 1.0), 0.6)
    fx.add(sfx_chidori(4.0), T('sasuke', 1.5), 0.25)
    fx.add(sfx_whoosh(0.8, True, 1000, 5000) * 0.6, T('akatsuki', 0.3), 0.2)
    fx.add(sfx_wind(T('young') - T('tsuki')) * 0.6, T('tsuki'), 0.12)
    fx.add(sfx_growl(3.0) * 0.6, T('young', 0.6), 0.35)
    fx.add(sfx_whoosh(2.0, True, 100, 3000), T('young', 0.6), 0.4)
    fx.add(sfx_whoosh(1.2, True, 300, 3000), T('battle', 0.2), 0.5)
    fx.add(sfx_impact(1.0), T('battle', 1.4), 0.9)
    for k in range(6):
        fx.add(sfx_impact(0.6), T('battle2', k * 1.05), 0.4, -0.4 + k * 0.15)
        fx.add(sfx_whoosh(0.4, k % 2 == 0, 600, 4000), T('battle2', k * 1.05 - 0.2), 0.3)
    fx.add(sfx_chidori(3.0), T('friends', 0.5), 0.35, -0.4)
    fx.add(sfx_chidori(3.0), T('friends', 1.0), 0.3, 0.4)
    fx.add(sfx_wind(T('outro') - T('twist') + 6), T('twist'), 0.12)
    return fx

A.build_music = build_music_m
A.build_sfx = build_sfx_m
if __name__ == '__main__':
    A.main()
