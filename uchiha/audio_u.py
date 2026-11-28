"""Original score + SFX cue sheet for 'What If Naruto Was Born an Uchiha?'.
Reuses the synthesized instruments from src/audio.py. Run with BUILD=build_u."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import numpy as np
import audio as A
from audio import *

def build_music_u():
    mus = Bus()
    S = SHOT
    # hook: hit + choir + taiko pulse + riser into night
    mus.add(sfx_impact(1.0), 0.0, 0.6)
    mus.add(brass(DM['Dm'], 2.6, 0.01), 0.0, 0.35)
    mus.add(choir([62, 65, 69], S['night'] + 0.5, 0.2, 1.0), 0.0, 0.32)
    mus.add(pad([38, 50], S['night'] + 0.6, 400, 0.05, 1.0, 3), 0.0, 0.4)
    for k in range(int(S['night'] / B)):
        mus.add(taiko(1.0 if k % 2 == 0 else 1.3, 1.2, 0.9), k * B, 0.5)
    mus.add(brass(DM['Bb'], 2.0, 0.02), S['hook2'], 0.3)
    mus.add(sfx_riser(1.8), S['night'] - 1.8, 0.35)
    # night attack: dark tension with heavy drums
    a, b = S['night'], S['baby']
    section_pad(mus, a, b, ['Dm', 'Eb'], 0.16, 800, 4, choir_g=0.10)
    section_drums(mus, a, S['seal'], 'heavy', 0.9)
    section_ostinato(mus, a, b, ['Dm', 'Eb'], 0.08, (0, 1, 0, 3), 4)
    mus.add(sfx_impact(0.8), S['baby'], 0.4)
    # childhood: warm, gentle (baby .. coup)
    a, b = S['baby'], S['coup']
    section_pad(mus, a, b, ['F', 'C', 'Dm', 'Bb'], 0.13, 1400, 3)
    warm = [(65, 1), (67, 1), (69, 2), (72, 1), (70, 1), (69, 2), (67, 1), (65, 1), (67, 2), (64, 2),
            (65, 1), (67, 1), (69, 2), (72, 2), (74, 2), (72, 1), (70, 1), (69, 4)]
    melody(mus, S['child'] + 0.2, warm[:10], B, 0.26, 'piano', -0.1)
    melody(mus, S['compound'], warm, B, 0.2, 'flute')
    section_ostinato(mus, S['compound'], b, ['F', 'C', 'Dm', 'Bb'], 0.05, (0, 1, 2, 1), 2)
    mus.add(sfx_whoosh(1.2, True, 200, 2000), S['fireball'] + 1.5, 0.3)
    # coup & massacre: dread (coup .. rival)
    a, b = S['coup'], S['rival']
    mus.add(pad([38, 45], S['massacre'] - a + 0.6, 350, 1.0, 0.6, 3), a, 0.4)
    section_drums(mus, a + 0.5, S['massacre'], 'pulse', 0.8)
    section_pad(mus, S['massacre'], b, ['Dm', 'Bb', 'Gm', 'A'], 0.15, 900, 4, choir_g=0.12)
    section_ostinato(mus, S['massacre'], S['burst'], ['Dm', 'Bb', 'Gm', 'A'], 0.08, (0, 1, 0, 1), 4)
    mus.add(sfx_impact(1.0), S['awaken'] + 0.6, 0.55)
    mus.add(brass([50, 56, 62], 1.5, 0.01), S['awaken'] + 0.6, 0.3)
    section_drums(mus, S['burst'], S['spare'], 'epic', 1.0)
    sad = [(69, 1), (67, 0.5), (65, 0.5), (64, 1), (62, 1), (65, 1.5), (64, 0.5), (62, 2), (57, 1), (58, 1), (60, 1), (62, 3)]
    melody(mus, S['spare'] + 0.2, sad, B, 0.26, 'piano')
    # rivals / valley / mangekyo (rival .. war)
    a, b = S['rival'], S['war']
    section_pad(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.13, 1800, 4, choir_g=0.08)
    section_ostinato(mus, a, S['itachi_d'], ['Dm', 'Bb', 'F', 'C'], 0.11, (0, 1, 2, 3, 2, 1, 2, 3), 4)
    section_drums(mus, a, S['itachi_d'] - 0.2, 'epic', 1.0)
    theme = [(62, 1), (65, 1), (69, 2), (67, 1), (65, 0.5), (64, 0.5), (62, 2), (60, 1), (62, 1), (65, 1.5), (67, 0.5), (69, 4)]
    melody(mus, a + 0.1, theme, B, 0.22, 'flute')
    mus.add(sub_boom(3.0, 1.0), S['valley'] + 2.0, 0.5)
    melody(mus, S['itachi_d'] + 0.2, [(62, 2), (60, 1), (58, 1), (57, 4), (58, 2), (57, 1), (55, 1), (57, 4)], B, 0.25, 'piano')
    mus.add(sfx_impact(0.9), S['mangekyo'] + 1.0, 0.45)
    mus.add(choir([62, 65, 70], 3.5, 0.2, 1.5), S['mangekyo'] + 1.0, 0.3)
    section_drums(mus, S['truth'], S['memories'], 'pulse', 1.0)
    melody(mus, S['memories'] + 0.2, sad, B, 0.24, 'piano')
    mus.add(sfx_riser(2.0), b - 2.0, 0.4)
    # war (war .. madara)
    a, b = S['war'], S['madara']
    mus.add(sfx_impact(1.0), a, 0.55)
    section_pad(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.14, 2400, 4, choir_g=0.14)
    section_ostinato(mus, a, b, ['Dm', 'Bb', 'F', 'C'], 0.12, (0, 1, 2, 3, 2, 1, 2, 3), 4)
    section_drums(mus, a, b, 'epic', 1.05)
    for k, ch in enumerate(['Dm', 'Bb', 'F', 'C'] * 3):
        t0 = a + k * 4 * B
        if t0 < b - 0.5:
            mus.add(brass(DM[ch], 1.6), t0, 0.24)
    melody(mus, S['susanoo'], theme + theme, B, 0.24, 'flute')
    # madara / clash / losing (madara .. twist)
    a, b = S['madara'], S['twist']
    mus.add(sfx_impact(1.0), a, 0.6)
    section_pad(mus, a, b, ['Dm', 'Eb'], 0.18, 800, 4, choir_g=0.15)
    section_drums(mus, a, S['losing'], 'heavy', 1.0)
    mus.add(brass([38, 45, 50], 3.0, 0.3), a, 0.35)
    mus.add(brass([39, 46, 51], 3.0, 0.3), a + 4 * B, 0.35)
    mus.add(sub_boom(4.0, 1.0), S['clash'] + 1.4, 0.7)
    melody(mus, S['losing'] + 0.2, [(62, 2), (61, 2), (58, 2), (57, 4)], B, 0.22, 'piano')
    # twist & koto (twist .. ending): hushed, then a huge swell
    a, b = S['twist'], S['ending']
    mus.add(pad([50, 57, 62], S['koto'] - a + 0.5, 600, 0.5, 0.6, 3), a, 0.3)
    mus.add(choir([62, 65, 69], S['koto'] - a, 1.0, 0.8), a, 0.2)
    mus.add(sfx_riser(2.0), S['koto'] - 2.0, 0.45)
    mus.add(sfx_impact(1.0), S['koto'], 0.6)
    section_pad(mus, S['koto'], b, ['Bb', 'F', 'C', 'D'], 0.17, 2400, 4, choir_g=0.2)
    section_drums(mus, S['koto'], S['peace'], 'epic', 1.1)
    # ending (ending .. end): triumphant major
    a = S['ending']
    prog = ['Bb', 'F', 'C', 'Dm', 'Bb', 'F', 'C', 'D']
    section_pad(mus, a, TOTAL, prog, 0.15, 1800, 4, choir_g=0.14)
    section_ostinato(mus, a, TOTAL - 4, prog, 0.06, (0, 1, 2, 3), 2)
    end_theme = [(65, 1), (69, 1), (72, 2), (70, 1), (69, 1), (67, 2), (69, 1), (65, 1), (67, 2), (64, 2),
                 (65, 1), (69, 1), (72, 2), (74, 1), (72, 1), (70, 2), (69, 1), (67, 1), (69, 4), (66, 6)]
    melody(mus, a + 0.2, end_theme, B, 0.24, 'flute')
    for k in range(12):
        t0 = S['hat'] + k * 2 * B
        if t0 < TOTAL - 3:
            mus.add(taiko(1.0, 1.4, 0.7), t0, 0.33)
    mus.add(choir([62, 66, 69, 74], 7.0, 0.5, 4.0), TOTAL - 7.5, 0.3)
    mus.add(brass(DM['D'], 5.0, 0.2), TOTAL - 7.5, 0.22)
    mus.add(sfx_impact(0.7), TOTAL - 7.5, 0.35)
    return mus

def build_sfx_u():
    fx = Bus()
    S = SHOT
    T = lambda shot, off=0.0: S[shot] + off
    fx.add(sfx_whoosh(0.8, True, 200, 3000), 0.45, 0.4)
    fx.add(sfx_rasengan(4.0, True) * 0.5, 0.5, 0.25)
    for tt in (0.05, 1.7):
        fx.add(sfx_thunder(3.0), tt, 0.35)
    fx.add(sfx_growl(3.0), T('night', 0.3), 0.5)
    for k in range(3):
        fx.add(sfx_impact(0.6), T('night', 0.8 + k * 1.2), 0.25, -0.5 + k * 0.5)
    fx.add(sfx_rasengan(4.5), T('seal', 0.3), 0.3)
    fx.add(sfx_whoosh(1.5, True, 300, 4000), T('seal', 2.5), 0.3)
    fx.add(sfx_wind(4.0), T('child'), 0.12)
    fx.add(sfx_door(0.5), T('poke', 1.55), 0.35)
    fx.add(sfx_whoosh(0.6), T('fireball', 0.5), 0.3)
    fx.add(sfx_impact(0.6), T('fireball', 1.6), 0.4)
    fx.add(sfx_thunder(4.0) * 0.6, T('fireball', 1.6), 0.4)
    fx.add(sfx_growl(3.0), T('coup', 1.0), 0.35)
    fx.add(sfx_rain(T('rival') - T('massacre')), T('massacre'), 0.15)
    fx.add(sfx_scrape(0.6), T('blade', 0.25), 0.35)
    fx.add(sfx_heartbeat(), T('blade', 1.0), 0.6)
    fx.add(sfx_whoosh(0.4, True, 1000, 6000), T('awaken', 0.45), 0.4)
    fx.add(sfx_impact(1.0), T('burst', 0.1), 0.8)
    fx.add(sfx_thunder(3.5), T('burst', 0.1), 0.5)
    fx.add(sfx_whoosh(1.5, False, 200, 3000), T('burst', 0.1), 0.5)
    fx.add(sfx_scrape(0.5) * 0.5, T('spare', 0.3), 0.25)
    fx.add(sfx_whoosh(0.8, True, 2000, 6000) * 0.5, T('spare2'), 0.2)
    fx.add(sfx_chidori(3.0), T('rival'), 0.3, -0.6)
    fx.add(sfx_rasengan(3.0), T('rival'), 0.3, 0.6)
    fx.add(sfx_chidori(2.2), T('valley', 0.2), 0.35, 0.5)
    fx.add(sfx_rasengan(2.2), T('valley', 0.2), 0.35, -0.5)
    fx.add(sfx_impact(1.0), T('valley', 2.0), 0.8)
    fx.add(sfx_thunder(3.0), T('valley', 2.0), 0.4)
    fx.add(sfx_rain(T('mangekyo') - T('itachi_d')), T('itachi_d'), 0.2)
    fx.add(sfx_shatter(1.0) * 0.5, T('mangekyo', 1.0), 0.3)
    fx.add(sfx_chidori(2.5), T('truth', 2.1), 0.4)
    fx.add(sfx_whoosh(0.5), T('truth', 2.2), 0.4)
    fx.add(sfx_whoosh(1.0, True, 1500, 6000) * 0.5, T('memories'), 0.25)
    for k, tt in enumerate((0.3, 1.2, 2.0)):
        fx.add(sfx_impact(0.7), T('war', tt), 0.35, -0.5 + k * 0.5)
    fx.add(sfx_whoosh(2.0, True, 100, 1500), T('susanoo'), 0.5)
    fx.add(sfx_growl(3.0) * 0.6, T('susanoo', 0.5), 0.35)
    fx.add(sfx_whoosh(1.0, True, 200, 4000), T('sweep', 0.2), 0.55)
    fx.add(sfx_impact(1.0), T('sweep', 1.0), 0.8)
    fx.add(sfx_growl(2.5) * 0.6, T('madara', 0.3), 0.3)
    fx.add(sfx_whoosh(1.2, True, 300, 3000), T('clash', 0.2), 0.5)
    fx.add(sfx_impact(1.0), T('clash', 1.4), 0.9)
    fx.add(sfx_thunder(4.0), T('clash', 1.4), 0.6)
    fx.add(sfx_heartbeat(), T('losing', 0.4), 0.5)
    fx.add(sfx_heartbeat(), T('losing', 1.3), 0.5)
    fx.add(sfx_heartbeat(), T('losing', 2.2), 0.45)
    fx.add(sfx_whoosh(1.2, True, 800, 5000), T('crow', 0.3), 0.45)
    fx.add(sfx_impact(0.8), T('koto', 0.2), 0.5)
    fx.add(sfx_whoosh(2.0, False, 300, 3000), T('koto', 0.2), 0.45)
    fx.add(sfx_wind(T('outro') - T('peace')), T('peace'), 0.15)
    fx.add(sfx_whoosh(1.0, True, 200, 3000) * 0.5, T('outro', 0.5), 0.3)
    return fx

A.build_music = build_music_u
A.build_sfx = build_sfx_u
if __name__ == '__main__':
    A.main()
