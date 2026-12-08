# -*- coding: utf-8 -*-
"""Principskisser per utredningsalternativ (UA 1–8) i samma stil som a0_principskiss (grova drag, ej skalenlig).

Hela nätet ritas i linjernas färger med körriktning (som dagens principskiss); det som UA:t ändrar ritas ovanpå. Ny hållplats = stjärna,
hållplats som utgår = kryss.
Utdata: output/kartor/skiss_ua1.png … skiss_ua8.png
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.lines import Line2D

sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C  # noqa: E402
import kartlib as K  # noqa: E402
from a0_principskiss import andpunkt, etikett, hpl, linje  # noqa: E402

F = C.FARG_LINJE
V, O, N, S, J = F['V'], F['Ö'], F['N'], F['S'], F['J']
FARG_P = '#d62828'                  # Jomalapendeln
BLA = '#1c5cab'

# Dagens nät (samma koordinater som a0_principskiss): nyckel -> (linje, punkter, pilar, z)
BAS = {
    'V_centrum': ('V', [(5.05, 5.75), (4.45, 6.9), (4.45, 8.45)], 'bada', 4),
    'V_sviby': ('V', [(4.45, 8.45), (2.6, 8.45)], 'en', 4),
    'V_mockelo': ('V', [(2.6, 8.45), (0.8, 6.2)], 'bada', 4),
    'V_slinga': ('V', [(2.6, 8.45), (2.6, 12.4), (4.3, 12.4), (4.3, 8.75)], 'en', 4),
    'O_ut': ('Ö', [(5.95, 5.75), (6.25, 8.45), (10.2, 8.45)], 'en', 4),
    'O_kalm': ('Ö', [(10.2, 9.0), (10.2, 6.2)], 'bada', 4),
    'O_knut': ('Ö', [(10.2, 8.45), (10.2, 9.0)], None, 4),
    'O_hem': ('Ö', [(10.2, 8.75), (4.6, 8.75)], 'en', 3.8),
    'O_hem2': ('Ö', [(4.6, 8.75), (4.6, 6.9), (5.2, 5.75)], 'en', 3.6),
    'N_upp': ('N', [(5.65, 5.75), (5.65, 10.6)], 'en', 4),
    'N_max': ('N', [(5.65, 10.6), (5.65, 12.6)], 'bada', 4),
    'N_slinga': ('N', [(5.65, 10.6), (7.0, 10.6), (7.3, 9.9), (7.6, 9.4), (7.6, 9.05), (4.75, 9.05)], 'en', 4.2),
    'N_hem': ('N', [(4.75, 9.05), (4.85, 7.9), (4.1, 7.3), (4.3, 6.4), (4.6, 5.65), (5.2, 5.5)], 'en', 4),
    'S': ('S', [(5.3, 5.35), (4.3, 5.0), (4.3, 3.6), (5.25, 3.3), (5.25, 0.55), (6.5, 0.55), (6.5, 3.9),
                (6.1, 4.9), (5.85, 5.3)], 'en', 4),
    'J': ('J', [(5.55, 5.3), (5.55, 4.6), (5.55, 0.4), (5.55, -0.6)], 'bada', 4),
    'J_hem': ('J', [(5.55, 4.6), (4.75, 4.6), (4.75, 5.3), (5.25, 5.45)], 'en', 3.9),
}
HPL = {'Sjukhuset': ((4.45, 8.6), -0.25, 0.45, 'right'), 'Strandnäs': ((7.6, 8.75), 0.0, -0.55, 'center'),
       'Hindersböle': ((7.3, 9.9), 0.15, 0.35, 'left'), 'Solberget': ((10.2, 9.0), 0.0, 0.5, 'center'),
       'Yrkesgymnasiet': ((4.3, 6.4), -0.3, 0.0, 'right'), 'Hamnterminalen': ((4.3, 3.6), -0.3, 0.0, 'right'),
       'Ytternäs': ((5.25, 1.8), -0.3, 0.0, 'right'), 'Östernäs': ((6.5, 2.4), 0.3, 0.0, 'left')}


def ljus(farg, k=0.62):
    r, g, b = to_rgb(farg)
    return (r + (1 - r) * k, g + (1 - g) * k, b + (1 - b) * k)


def ny_skiss(titel, ylim=(-1.4, 13.6), figsize=(8.2, 10.6)):
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_xlim(-0.6, 11.6); ax.set_ylim(*ylim); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(titel, loc='left')
    return fig, ax


ANDPUNKT = {'V': ((0.8, 6.2), 'Möckelö', 0.45, 'left'), 'N': ((5.65, 12.6), 'Maxinge', 0.45, 'left'),
            'Ö': ((10.2, 6.2), 'Kalmarnäs', -0.45, 'right'), 'S': ((6.5, 3.9), None, 0, 'left'),
            'J': ((5.55, -0.6), 'Järsö', 0.45, 'left')}


def bas(ax, utan=(), etiketter=True, maxinge=True, sviby=(4.3, 12.95), andpunkter='VNÖSJ', skolturer=True):
    """Dagens nät i linjernas färger och med körriktning (som a0_principskiss), utom nycklarna i utan."""
    for k, (l, pts, p, z) in BAS.items():
        if k not in utan:
            linje(ax, pts, F[l], pilar=p, z=z)
    if skolturer and 'O_ut' not in utan:
        ax.plot([6.55, 6.55, 7.0, 7.0], [8.45, 9.15, 9.15, 8.45], color=F['Ö'], lw=2.0, ls=(0, (2, 1.6)), zorder=3.5)
    for l in andpunkter:
        xy, namn, dx, ha = ANDPUNKT[l]
        andpunkt(ax, xy, l, F[l])
    if not etiketter:
        return
    hpl(ax, (5.6, 5.5), stor=True); etikett(ax, (5.6, 5.5), 'Centrum', dx=0.55)
    for n, (xy, dx, dy, ha) in HPL.items():
        hpl(ax, xy); etikett(ax, xy, n, dx=dx, dy=dy, ha=ha)
    etikett(ax, sviby, 'Sviby', ha='center')
    for l, (xy, namn, dx, ha) in ANDPUNKT.items():
        if namn and (l in andpunkter or namn == 'Möckelö') and (namn != 'Maxinge' or maxinge):
            etikett(ax, xy, namn, dx=dx, ha=ha)
    if maxinge and 'N' not in andpunkter:
        etikett(ax, (5.65, 12.6), 'Maxinge', dx=0.45)


def full(ax, nycklar, pilar=None):
    """Delar av dagens nät i full färg (berörda linjer)."""
    for k in nycklar:
        l, pts, p, z = BAS[k]
        linje(ax, pts, F[l], pilar=pilar or p, z=z)


def stjarna(ax, xy, text, dx=0.45, dy=0.0, ha='left'):
    ax.scatter([xy[0]], [xy[1]], s=330, marker='*', color=BLA, edgecolor='white', lw=1.0, zorder=14)
    etikett(ax, xy, text, dx=dx, dy=dy, ha=ha)


def kryss(ax, xy, text, dx=0.4, dy=0.0, ha='left'):
    ax.scatter([xy[0]], [xy[1]], s=120, marker='X', color='#55534e', edgecolor='white', lw=0.8, zorder=14)
    etikett(ax, xy, text, dx=dx, dy=dy, ha=ha)


def spara(fig, ax, hnd, namn, loc='lower left', ny_hpl=True, borttagna=False):
    """Teckenförklaring: alla linjer i sina färger (som dagens principskiss) plus UA:ts egna poster."""
    from config import NAMN_LINJE
    bas_h = [Line2D([], [], color=F[l], lw=4, label=NAMN_LINJE[l]) for l in ('V', 'Ö', 'N', 'S', 'J')]
    namn_bas = {h.get_label() for h in bas_h}
    extra = [h for h in hnd if h.get_label() not in namn_bas]
    alla = bas_h + extra
    if ny_hpl:
        alla.append(Line2D([], [], marker='*', ls='', color=BLA, markeredgecolor='white', markersize=13,
                           label='Ny hållplats'))
    if borttagna:
        alla.append(Line2D([], [], marker='X', ls='', color='#55534e', markeredgecolor='white', markersize=9,
                           label='Borttagna hållplatser'))
    K.teckenforklaring(ax, alla, loc=loc)
    return K.spara(fig, namn)


L = lambda farg, text, ls='-', lw=4: Line2D([], [], color=farg, lw=lw, ls=ls, label=text)


# ---------------------------------------------------------------- UA
def ua1():
    fig, ax = ny_skiss('UA 1 – Möckelö Strand ny (principskiss)')
    bas(ax)
    full(ax, ['V_centrum', 'V_sviby', 'V_mockelo', 'V_slinga', 'O_ut', 'O_kalm', 'O_knut', 'O_hem', 'O_hem2'])
    ny = (0.9, 5.0); nog = (1.6, 7.15)
    linje(ax, [nog, (1.6, 5.0), ny], V, 'bada', z=4.6)                          # 1a: dagens vägar, fram och tillbaka
    linje(ax, [(0.8, 6.2), ny], V, 'en', ls=(0, (2, 1.4)), lw=3.2, z=4.4)       # 1b: förlängd Norrgårdsvägen
    stjarna(ax, ny, 'Möckelö Strand ny', dy=-0.6, ha='center')
    etikett(ax, (1.6, 5.45), 'UA 1a', dx=0.35)
    etikett(ax, (0.85, 5.6), 'UA 1b', dx=-0.25, ha='right')
    ax.annotate('', xy=(5.95, 6.15), xytext=(5.05, 6.15), zorder=12,
                arrowprops=dict(arrowstyle='<->', color='#1f1f1e', lw=1.4, connectionstyle='arc3,rad=-0.5'))
    etikett(ax, (6.9, 4.6), 'Västra och Östra sammanslagna', dx=0.3)
    hnd = [L(V, 'Västra'), L(O, 'Östra'), L(V, 'Förlängd Norrgårdsvägen (UA 1b)', (0, (2, 1.4)), 3.2)]
    return spara(fig, ax, hnd, 'skiss_ua1.png')


def ua2():
    fig, ax = ny_skiss('UA 2 – N2 på linje Östra (principskiss)')
    bas(ax)
    full(ax, ['O_ut', 'O_kalm', 'O_knut', 'O_hem', 'O_hem2'])
    stjarna(ax, (10.2, 7.2), 'N2', dx=-0.45, ha='right')
    return spara(fig, ax, [L(O, 'Östra')], 'skiss_ua2.png')


def ua3():
    fig, ax = ny_skiss('UA 3 – Norra via Bo-Bil, norra slingan baklänges (principskiss)')
    bas(ax, utan=['N_upp', 'N_max', 'N_slinga'], andpunkter='VÖSJ')
    bobil = (6.55, 11.7)
    linje(ax, [(5.65, 5.75), (5.65, 8.0), (7.6, 8.95)], N, 'en', z=4.3)                 # Polishuset – Vedhuggsvägen
    linje(ax, [(7.6, 8.95), (7.6, 9.4), (7.3, 9.9), (7.0, 10.6), bobil, (5.65, 12.6)], N, 'en', z=4.3)
    linje(ax, [(5.65, 12.6), (5.65, 9.05), (4.75, 9.05)], N, 'en', z=4.2)              # Maxinge – Doktorsvägen
    full(ax, ['N_hem'])
    stjarna(ax, bobil, 'Bo-Bil', dx=0.45)
    kryss(ax, (6.3, 10.6), 'Vikingagränd', dx=-0.8, dy=-0.55, ha='right')
    return spara(fig, ax, [L(N, 'Norra')], 'skiss_ua3.png', borttagna=True)


def ua4():
    fig, ax = ny_skiss('UA 4 – Västra–Östra via flygplatsen (principskiss)')
    bas(ax, utan=['V_slinga'])
    full(ax, ['V_centrum', 'V_sviby', 'V_mockelo', 'O_ut', 'O_kalm', 'O_knut', 'O_hem', 'O_hem2'])
    flyg = (1.2, 11.4)
    linje(ax, [(2.6, 8.45), (2.6, 10.3), flyg, (2.6, 12.4), (4.3, 12.4), (4.3, 8.75)], V, 'en', z=4.3)
    stjarna(ax, flyg, 'Flygplatsen', dx=-0.45, ha='right')
    ax.annotate('', xy=(5.95, 6.15), xytext=(5.05, 6.15), zorder=12,
                arrowprops=dict(arrowstyle='<->', color='#1f1f1e', lw=1.4, connectionstyle='arc3,rad=-0.5'))
    etikett(ax, (6.9, 4.6), 'Västra och Östra sammanslagna', dx=0.3)
    return spara(fig, ax, [L(V, 'Västra'), L(O, 'Östra')], 'skiss_ua4.png')


def ua5():
    fig, ax = ny_skiss('UA 5 – Västra via Cedersvägen, Norra rakt på (principskiss)')
    bas(ax, utan=['N_hem', 'V_centrum'])
    linje(ax, [(4.75, 9.05), (4.95, 7.9), (4.95, 6.6), (4.6, 5.65), (5.2, 5.5)], N, 'en', z=4.3)   # Norra rakt på
    linje(ax, [(4.45, 8.45), (4.1, 7.3), (4.3, 6.4), (4.6, 6.0), (5.05, 5.75)], V, 'en', z=4.3)   # Västra via svängen
    linje(ax, [(5.05, 5.75), (4.45, 6.9), (4.45, 8.45)], V, 'en', z=4.2)                        # Västra ut som i dag
    full(ax, ['V_sviby', 'V_mockelo', 'V_slinga', 'N_upp', 'N_max', 'N_slinga'])
    etikett(ax, (4.1, 7.3), 'Cedersvägen', dx=-0.3, ha='right')
    return spara(fig, ax, [L(V, 'Västra'), L(N, 'Norra')], 'skiss_ua5.png')


def ua6(titel='UA 6 – Norra i båda riktningarna (principskiss)', namn='skiss_ua6.png', kvall=False):
    fig, ax = ny_skiss(titel)
    utan = ['N_upp', 'N_max', 'N_slinga', 'N_hem'] + (['V_centrum', 'V_sviby', 'V_mockelo', 'V_slinga'] if kvall else [])
    bas(ax, utan=utan, andpunkter='NÖSJ' if kvall else 'VNÖSJ')
    full(ax, ['N_upp', 'N_max', 'N_slinga', 'N_hem'], pilar='bada')
    hnd = [L(N, 'Norra, åt båda hållen')]
    if kvall:
        for k in ('V_centrum', 'V_sviby', 'V_mockelo', 'V_slinga'):
            ax.plot(*np.array(BAS[k][1]).T, color=ljus(V, 0.35), lw=2.0, ls=(0, (1.5, 1.8)), zorder=3)
        hnd.append(L(ljus(V, 0.35), 'Västra efter kl. 18: anropsstyrd', (0, (1.5, 1.8)), 2.0))
    return spara(fig, ax, hnd, namn)


def ua7():
    return ua6('UA 7 – Kvällstrafik efter kl. 18 (principskiss)', 'skiss_ua7.png', kvall=True)


def ua8():
    fig, ax = ny_skiss('UA 8 – Jomalapendeln (principskiss)', ylim=(-1.4, 16.2), figsize=(8.2, 12.6))
    bas(ax)
    kyrka = (6.6, 15.4)
    linje(ax, [(6.05, 5.75), (6.05, 12.0), (6.6, 13.3), kyrka], FARG_P, 'bada', z=4.6)   # Nya Godbyvägen
    linje(ax, [(6.05, 12.0), (5.75, 12.45)], FARG_P, None, lw=3.0, z=4.5)               # Maxinge söderut
    vk = (9.0, 11.6)
    linje(ax, [(6.6, 14.3), (8.4, 13.8), vk, (8.4, 9.4), (7.75, 8.6)], ljus(FARG_P, 0.25), 'en',
          ls=(0, (2.2, 1.5)), lw=3.0, z=4.4)
    hpl(ax, (6.6, 13.3)); etikett(ax, (6.6, 13.3), 'Dalkarby', dx=-0.35, ha='right')
    hpl(ax, (6.6, 14.3)); etikett(ax, (6.6, 14.3), 'Vikingahallen', dx=-0.35, ha='right')
    andpunkt(ax, kyrka, 'P', FARG_P); etikett(ax, kyrka, 'Jomala kyrka', dx=0.5)
    stjarna(ax, vk, 'Vesterkalmare', dx=0.45)
    hnd = [L(FARG_P, 'Jomalapendeln, varje halvtimme (A)'),
           L(ljus(FARG_P, 0.25), 'Varannan tur via Vesterkalmare (B)', (0, (2.2, 1.5)), 3.0)]
    return spara(fig, ax, hnd, 'skiss_ua8.png')


if __name__ == '__main__':
    for f in (ua1, ua2, ua3, ua4, ua5, ua6, ua7, ua8):
        print(f())
