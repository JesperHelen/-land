# -*- coding: utf-8 -*-
"""UA Kjell 1–3 – beställarens förslag för Jomala (Excelfilen "Förslag Jomala" och PM:et "Att nå Jomala kyrkby",
2026-12-08).

Gemensamt (PM:ets åtgärd 1): linje Norra kör Godbyvägen norrut via Bo-Bil till Jomala kyrkby och tillbaka på Nya
Godbyvägen söderut till Maxinge – Hjortronstigen – Doktorsvägen – Sjukhuset – Yrkesgymnasiet – Centrum. Norras slinga
via Hindersböle tas över av linje Östra, som på väg ut kör Nabben – Godbyvägen norrut – Vikingavägen – Bolstavägen …
Örtvägen – Lemlandsvägen – Kalmsta. Vikingagränd (söder om Maxinge, mellan Nya Godbyvägen och Godbyvägen) trafikeras
inte längre och utgår.

  Beställarens åtgärder bygger på varandra (PM:ets tabeller):
  Kjell 1 – Östra linjen tar Hindersböleslingan (åtgärd 1): Norra kör som i dag ut via Polishuset – Vedhuggsvägen
            och därifrån Godbyvägen. Alla 20 Östraturer kör via Hindersböle; de fem skolturerna kör från Strandnäs
            skola direkt upp på Godbyvägen.
  Kjell 2 – Skolturerna görs separata (åtgärd 1 + 2): som Kjell 1, men Östras fem skolturer via Strandnäs skola går
            som i dag (Nabben – Kalmsta); bara övriga 15 Östraturer kör via Hindersböle.
  Kjell 3 – Västra linjen kör ut via Strandgatan (åtgärd 1 + 2 + 3): som Kjell 2, och Norra kör Österleden direkt upp
            på Godbyvägen. Västra kör ut via Polishuset – Strandgränd – Musikinstitutet – Vedhuggsvägen – Sjukhuset
            till Sviby bro och hem som i dag; Västra utfarten trafikeras då bara söderut.

  * Körtid: beställarens bedömning (PM:et) läggs på dagens tidtabelltid – Norra +4 min (Kjell 1, 2) / +2 min (Kjell 3),
    Östra +5 min (skolturer +3 i Kjell 1 och oförändrade i Kjell 2, 3), Västra +1 min (Kjell 3) (beställaren
    2026-12-08).
    Väglängden räknas med OSRM per hållplatspar.
  * Omlopp: b4_omlopp.bygg_omlopp med de nya körtiderna, först med dagens avgångstider (pulsen), sedan med
    justerade avgångstider (beställaren 2026-12-08, se tidsoptimera).
  * Restid för dagens resenärer: OD-matrisen på restidsnätet (b4_natverk) med de ändrade mönstren. Resor till och från
    Jomala kyrkby finns inte i stadstrafikens data och ingår inte.
  * Turtäthet: unika turer inom 400 m (a2-metoden) före och efter; invånare (50 m-punkter) med bättre/sämre klass.
Utdata: data/processed/ua_kjell.json, output/kartor/skiss_kjell1–3.png, kjell_omlopp.png
"""
import json
import sys
import time
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C  # noqa: E402
import kartlib as K  # noqa: E402

P = C.PROCESSED
STRH = '9025302000044102'                                   # Strandnäs hotell (Godbyvägen, norrut)
BBN = '9025302000003502'                                    # Bo-Bil (norrut)
DKN, VHN, FHN, JKN = '9025302000006401', '9025302000054302', '9025302000018502', '9025302000018702'
JKS, FHS, VHS = '9025302000018701', '9025302000018501', '9025302000054301'
MX, NAB_UT, KAL_UT = '9025302000031201', '9025302000032402', '9025302000019502'
SJ, SVIBY, VEDH = '9025302000039601', '9025302000046102', '9025302000062001'
VIK, SKOLA = '9025302000063201', '9025302000044501'          # Vikingagränd, Strandnäs skola södra
JOMALA = [STRH, BBN, DKN, VHN, FHN, JKN, JKS, FHS, VHS, MX]
BEAR = {STRH: '0,60', BBN: '0,60', DKN: '0,60', VHN: '0,60', FHN: '0,60', JKN: '0,60', JKS: '180,60',
        FHS: '180,60', VHS: '180,60', MX: '180,45'}
OSRM_FAKTOR, UPPEHALL = 1.05, 0.3
BYTE_GRUPP_STRAFF = 30.0
VAND_OPT = 2.0                      # min vändtid vid justerade avgångstider
MAX_SKIFT_VO = 15.0                 # min – största förskjutning för Västra/Östra när kedjan inte räcker
CACHE = C.ROT / 'data' / 'interim' / 'ua_kjell_osrm.json'
# Kjells egna bedömningar (PM "Att nå Jomala kyrkby"): tidtabelltid (min) och längd (km)
KJELL_PM = {'idag': {'N': (26, 12.1), 'S': (23, 9.9), 'V': (27, 13.1), 'Ö': (23, 12.9)},
            'kjell1': {'N': (30, 15.1), 'Ö': (28, 14.8)},
            'kjell2': {'N': (30, 15.1), 'Ö': (28, 14.8)},
            'kjell3': {'N': (28, 14.9), 'V': (28, 13.2), 'Ö': (28, 14.8)}}
# Kjells tillägg (min) per linje; 'Ö skola' = Östras skolturer via Strandnäs skola (genväg: 3 i stället för 5 min)
KJELL_TILLAGG = {'kjell1': {'N': 4, 'Ö': 5, 'Ö skola': 3}, 'kjell2': {'N': 4, 'Ö': 5, 'Ö skola': 0},
                 'kjell3': {'N': 2, 'Ö': 5, 'Ö skola': 0, 'V': 1}}


class Nat:
    """Dagens hållplatser, segmentgeometri och tidtabellens tid per delsträcka."""

    def __init__(self):
        import b4_natverk as N
        import s01_vagdragning as V
        self.H = pd.read_csv(P / 'a2_hallplatser_avgangar.csv', index_col=0, dtype={'stop_id': str})
        self.sg = V.segmentgeometri(); self.L = V.langd
        self.akt = {}
        for m in N.monster():
            for k, (a, b) in enumerate(zip(m['stopp'][:-1], m['stopp'][1:])):
                self.akt.setdefault((a, b), float(m['akt'][k]))

    def xy(self, s):
        return tuple(self.H.loc[s, ['x', 'y']])


class Modell:
    """OSRM per hållplatspar med körriktning (ur segmentgeometrin eller BEAR), busstid = OSRM × 1,05 + 0,3 min.
    Där körriktningen ger en omväg prövas utan riktning i ena/båda ändar och kortaste väg väljs (utom BEAR-hållplatser)."""

    def __init__(self, nat, extra_geo=()):
        self.nat = nat
        self.geo = {k: np.asarray(g) for k, g in nat.sg.items()}
        for a, b, g in extra_geo:
            self.geo.setdefault((a, b), np.asarray(g))
        self.cache = json.load(open(CACHE)) if CACHE.exists() else {}

    def _riktning(self, seq, i):
        s = seq[i]
        if s in BEAR:
            return BEAR[s]
        def head(g, start):
            p, q = (g[0], g[min(len(g) - 1, 3)]) if start else (g[max(0, len(g) - 4)], g[-1])
            return int(round(np.degrees(np.arctan2(q[0] - p[0], q[1] - p[1])) % 360))
        if i + 1 < len(seq) and (s, seq[i + 1]) in self.geo:
            return '%d,50' % head(self.geo[(s, seq[i + 1])], True)
        if i > 0 and (seq[i - 1], s) in self.geo:
            return '%d,50' % head(self.geo[(seq[i - 1], s)], False)
        return ''

    def _leg(self, a, b, ba, bb):
        k = '|'.join((a, b, ba, bb))
        if k not in self.cache:
            import requests
            import s01_vagdragning as V
            from pyproj import Transformer
            till = Transformer.from_crs(C.CRS_METRISK, C.CRS_WGS84, always_xy=True)
            u = f'{V.OSRM_URL}/route/v1/driving/' + ';'.join('%.6f,%.6f' % till.transform(*self.nat.xy(s)) for s in (a, b))
            fast = a in BEAR or b in BEAR
            best = None
            for x, y in ((ba, bb),) if fast else ((ba, bb), (ba, ''), ('', bb), ('', '')):
                r = requests.get(u, params={'overview': 'false', 'continue_straight': 'true', 'bearings': f'{x};{y}'},
                                 timeout=30).json()
                time.sleep(0.15)
                if r.get('code') != 'Ok':
                    continue
                c = (r['routes'][0]['distance'] / 1000, r['routes'][0]['duration'] / 60 * OSRM_FAKTOR + UPPEHALL)
                if best is None or c[0] < best[0] - 0.02:
                    best = c
            self.cache[k] = best
        return self.cache[k]

    def rutt(self, seq):
        """[(a, b, km, min)] per delsträcka."""
        return [(a, b, *self._leg(a, b, self._riktning(seq, i), self._riktning(seq, i + 1)))
                for i, (a, b) in enumerate(zip(seq[:-1], seq[1:]))]

    def spara(self):
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        json.dump(self.cache, open(CACHE, 'w'))


def scenarier(n0, o_mon, v0, svans):
    """Nya mönster per scenario: {linje: {gammalt mönster (tuple): nytt mönster (list)}}."""
    iv = n0.index(VEDH)
    slinga = n0[n0.index('9025302000063301'):n0.index('9025302000061701') + 1]           # Bolstavägen … Lemlandsv.
    nA = n0[:iv + 1] + JOMALA + svans[1:]
    nB = [n0[0], STRH] + JOMALA[1:] + svans[1:]                                       # Österleden direkt
    vB = n0[:iv + 1] + [SJ] + v0[v0.index(SVIBY):]

    def ostra(m, skol_kvar):
        m = list(m)
        if skol_kvar and SKOLA in m:
            return m
        ik = m.index(KAL_UT)
        return [m[0], SKOLA if m[1] == SKOLA else NAB_UT] + slinga + m[ik:]
    ut = {}
    for nr, (nn, vv, skol) in {'1': (nA, None, False), '2': (nA, None, True), '3': (nB, vB, True)}.items():
        d = {'N': {tuple(n0): nn}, 'Ö': {m: ostra(m, skol) for m in o_mon}}
        if vv:
            d['V'] = {tuple(v0): vv}
        ut['kjell' + nr] = d
    return ut


def berakna():
    import b4_natverk as N
    import b4_omlopp as O
    import b4_ua as F
    import data_las as D
    import s01_vagdragning as V
    import tackningsytor as T
    nat = Nat(); H = nat.H
    lm = V.monster_per_linje()
    n0 = list(lm['N'][0][0]); v0 = list(lm['V'][0][0])
    u3 = json.load(open(P / 'b4_ua3_slinga.json', encoding='utf-8')); k3 = u3['stopp_ny'].index(MX)
    svans = u3['stopp_ny'][k3:]                                     # Maxinge – Hjortronstigen – … – Sjukhuset – … – Centrum
    mod = Modell(nat, zip(u3['stopp_ny'][:-1], u3['stopp_ny'][1:], u3['geometri_ny']))
    O.ANNAT_BYTE_STRAFF = BYTE_GRUPP_STRAFF
    t = O.turer(); pl0 = O.omlopp_operator(t); nt0 = O.nyckeltal(pl0)
    o_mon = list(dict.fromkeys(t.loc[t.linje == 'Ö', 'monster']))
    sc = scenarier(n0, o_mon, v0, svans)

    # --- körtid: beställarens tillägg per linje (beställaren 2026-12-08); väglängd från OSRM
    huvud = {l: t[t.linje == l].monster.value_counts().index[0] for l in 'NÖV'}
    tt_tid = {l: float(t[(t.linje == l) & (t.monster == huvud[l])].kortid.median()) for l in 'NÖV'}
    tt_km = {l: float(t[(t.linje == l) & (t.monster == huvud[l])].km.median()) for l in 'NÖV'}
    kj = lambda k, l, m: float(KJELL_TILLAGG[k]['Ö skola'] if (l == 'Ö' and SKOLA in m) else KJELL_TILLAGG[k].get(l, 0))

    def delta(k, lin, gammal, ny):
        rg, rn = mod.rutt(list(gammal)), mod.rutt(list(ny))
        return kj(k, lin, gammal), sum(x[2] for x in rn) - sum(x[2] for x in rg), rn
    D_ = {k: {l: {m: delta(k, l, m, ny) for m, ny in d.items()} for l, d in s.items()} for k, s in sc.items()}
    mod.spara()

    # --- omlopp med dagens avgångstider
    def tt_for(k):
        tt = t.copy(); tt['delta'] = 0.0
        for l, d in D_[k].items():
            for m, (dt, dk, _) in d.items():
                x = (tt.linje == l) & (tt.monster == m)
                tt.loc[x, 'kortid'] += dt; tt.loc[x, 'ank'] += dt; tt.loc[x, 'km'] += dk; tt.loc[x, 'delta'] = dt
        return tt

    # --- restid
    zoner = list(pd.read_csv(P / 'a1_restider_min.csv', index_col=0).index)
    mon0 = N.monster(); nat0 = N.Nat(mon0, zoner); fak = N.dagsfaktor()
    om = D.hallplatsomraden()['omrade']

    def nya_monster(k):
        ut = []
        for m in mon0:
            d = D_[k].get(m['linje'], {})
            if tuple(m['stopp']) not in d:
                ut.append(m); continue
            ny = sc[k][m['linje']][tuple(m['stopp'])]
            dt, _, rn = d[tuple(m['stopp'])]
            gam = {(a, b): float(x) for a, b, x in zip(m['stopp'][:-1], m['stopp'][1:], m['akt'])}
            fast = [gam.get((x[0], x[1])) for x in rn]
            mal = float(np.sum(m['akt'])) + dt                       # dagens tid + tillägget
            rest = mal - sum(f for f in fast if f is not None)
            nya = [x[3] for x, f in zip(rn, fast) if f is None]
            s = max(rest, 0.3 * len(nya)) / max(sum(nya), 1e-6)
            akt = np.array([f if f is not None else x[3] * s for x, f in zip(rn, fast)])
            ut.append({**m, 'stopp': tuple(ny), 'zoner': tuple(om.reindex(ny).fillna('?')), 'akt': akt})
        return ut

    def effekt(mon1):
        j = N.jamfor(nat0, N.Nat(mon1, zoner))
        v = lambda x: round(float((j['FM'][x] + j['EM'][x]) / 2 * fak), 0)
        return {'resenarsminuter_vardag': v('resenarsminuter_h'), 'resor_kortare_vardag': v('resor_kortare_h'),
                'resor_langre_vardag': v('resor_langre_h')}

    # --- turtäthet (unika turer inom 400 m)
    hpl0 = F.hallplatser_med_avgangar()
    pkt = pd.read_csv(P / 'a2_delpunkter.csv.gz')
    typ = type(next(iter(hpl0.turer.iloc[0]))) if len(hpl0.turer.iloc[0]) else str
    a0, _ = T.avgangar_inom(pkt, hpl0)
    kl = lambda a: np.array([T.klass(x) for x in a])
    k0 = kl(a0)

    def tack(k):
        h = hpl0.copy(); h['turer'] = h.turer.astype(object)
        for l, d in sc[k].items():
            for m, ny in d.items():
                tur = frozenset(typ(x) for x in t.loc[(t.linje == l) & (t.monster == m), 'trip_id'])
                for s in set(m) - set(ny):
                    if s in h.index:
                        h.at[s, 'turer'] = frozenset(h.at[s, 'turer'] - tur)
                for s in set(ny) - set(m):
                    if s in h.index:
                        h.at[s, 'turer'] = frozenset(h.at[s, 'turer'] | tur)
        a1, _ = T.avgangar_inom(pkt, h); k1 = kl(a1); b = pkt.bef.to_numpy()
        return {'battre_klass_inv': round(float(b[k1 > k0].sum())), 'samre_klass_inv': round(float(b[k1 < k0].sum())),
                'ny_tackning_inv': round(float(b[(a0 == 0) & (a1 > 0)].sum())),
                'forlorad_tackning_inv': round(float(b[(a0 > 0) & (a1 == 0)].sum())),
                'fler_avg_inv': round(float(b[a1 > a0].sum())), 'farre_avg_inv': round(float(b[a1 < a0].sum()))}

    nm = lambda seq: [H.loc[s, 'namn'] for s in seq]
    res = {'idag': {'fordon': nt0['fordon'], 'km': nt0['km']},
           'tidtabell_idag': {l: {'min': tt_tid[l], 'km': round(tt_km[l], 2)} for l in 'NÖV'},
           'kjell_pm': KJELL_PM}
    planer, turer_ = {}, {}
    for k in sc:
        tt = tt_for(k)
        pl = O.bygg_omlopp(tt); nt = O.nyckeltal(pl)
        linjer = {}
        for l, d in D_[k].items():
            for m, (dt, dk, rn) in d.items():
                n_tur = int(((t.linje == l) & (t.monster == m)).sum())
                namn = l if m == huvud[l] else f'{l} {nm(m)[1]}{" (skoltur)" if SKOLA in m else ""} ×{n_tur}'
                if m == huvud[l] or (l == 'Ö' and SKOLA in m and m[1] == SKOLA and abs(dt) > 0.05 and
                                     'Ö skola' not in linjer):
                    key = l if m == huvud[l] else 'Ö skola'
                    base = float(t[(t.linje == l) & (t.monster == m)].kortid.median())
                    linjer[key] = {'tillagg_min': round(dt, 1),
                                   'tillagg_km': round(dk, 2),
                                   'tidtabell_min': round(base + dt, 1),
                                   'km': round(float(t[(t.linje == l) & (t.monster == m)].km.median()) + dk, 1),
                                   'turer_andrade': int(((tt.linje == l) & (tt.delta.abs() > 0.05)).sum())}
        dkm = nt['km'] - nt0['km']
        sat = sum(d[huvud[l]][1] for l, d in D_[k].items() if huvud[l] in d)
        r = {'linjer': linjer, 'norra': nm(sc[k]['N'][tuple(n0)]),
             'fordon': nt['fordon'], 'fler_fordon': nt['fordon'] - nt0['fordon'],
             'fordonskm_vardag': round(dkm, 1), 'fordonskm_ar': int(round(dkm * 250 + 5 * 52 * sat, -2)),
             'omloppstid_h': nt['omloppstid_h'], 'vandningar_under_rek': nt['vandningar_under_rek'],
             'min_vandtid': nt['min_vandtid'], **effekt(nya_monster(k)), 'tackning': tack(k)}
        if 'V' in sc[k]:
            r['vastra'] = nm(sc[k]['V'][tuple(v0)])
        ny = sc[k]['N'][tuple(n0)]
        # restid i den nya tidtabellen (som nya_monster): dagens tid där sträckan finns, kalibrerad modell annars
        mm = [m for m in nya_monster(k) if m['linje'] == 'N'][0]
        cum = np.r_[0, np.cumsum(mm['akt'])]
        r['centrum_jomala_kyrka_min'] = round(float(cum[ny.index(JKN)]), 1)
        r['centrum_maxinge_min'] = round(float(cum[ny.index(MX)]), 1)
        # justerade avgångstider: pröva kedjade Västra/Östra och begränsad förskjutning, välj färst fordon
        alt = []
        for kedja in (True, False):
            po, no, u, st = tidsoptimera(tt, pl0, kedja_vo=kedja)
            alt.append((no['fordon'], max(st['V']['max_min'], st['Ö']['max_min']), kedja, po, no, u, st))
        # en kedja vars förskjutning växer under dagen (Västra + Östra längre än en timme) godtas inte
        alt.sort(key=lambda x: (x[1] > MAX_SKIFT_VO + 0.05, x[0], x[1]))
        r['tider_alternativ'] = [{'kedjade_vo': a[2], 'fordon': a[0], 'max_forskjutning_vo': a[1]} for a in alt]
        _, _, kedja, po, no, u, st = alt[0]
        r['tider_justerade'] = {'fordon': no['fordon'], 'fler_fordon': no['fordon'] - nt0['fordon'],
                                'fordonskm_vardag': round(no['km'] - nt0['km'], 1), 'kedjade_vo': kedja,
                                'omloppstid_h': no['omloppstid_h'], 'min_vandtid': no['min_vandtid'],
                                'vandningar_under_rek': no['vandningar_under_rek'], 'forskjutning': st}
        res[k] = r; planer[k] = po; turer_[k] = u
    res['norra_centrum_maxinge_idag_min'] = round(sum(nat.akt[p] for p in zip(n0[:n0.index(MX)], n0[1:n0.index(MX) + 1])), 1)
    res['tackning_grupper'] = tackning_grupper(t, sc, H)
    json.dump(res, open(P / 'ua_kjell.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=float)
    return res, pl0, planer, turer_


GRUPPER = {'Ald_0_14': '0–14 år', 'Ald_15_64': '15–64 år', 'Ald_65_x': '65 år och äldre', 'Man': 'Män',
           'Kvinnor': 'Kvinnor', 'Tot_bef': 'Totalt'}


def tackning_grupper(t, sc, H):
    """Andel av befolkningen i hela utredningsområdet (befolkningsrutorna) med stadstrafikens hållplats inom 400 m,
    per ålder och kön – i dag och per scenario. Ålder och kön fördelas jämnt inom varje 1 km-ruta (som befolkningen)."""
    import data_las as D
    from scipy.spatial import cKDTree
    b = D.befolkning().drop(columns='geometry').set_index('ruta_id')
    p = pd.read_csv(P / 'a2_delpunkter.csv.gz')
    andel = b[list(GRUPPER)].div(b.Tot_bef.replace(0, np.nan), axis=0).fillna(0)
    for g in GRUPPER:
        p[g] = p.bef * p.ruta_id.map(andel[g])
    xy = np.column_stack([p.x, p.y])

    def tackt(stopp):
        s_ = [x for x in stopp if x in H.index]
        d, _ = cKDTree(H.loc[s_, ['x', 'y']].to_numpy(float)).query(xy)
        return d <= C.TACKNING_M
    stopp0 = set().union(*[set(m) for m in t.monster])
    ut = {}
    for k, st in [('idag', stopp0)] + [(k, set().union(*[set(sc[k].get(l, {}).get(m, list(m)))
                                                          for m, l in zip(t.monster, t.linje)])) for k in sc]:
        m = tackt(st)
        ut[k] = {GRUPPER[g]: round(float(100 * p.loc[m, g].sum() / p[g].sum()), 1) for g in GRUPPER}
        ut[k]['invanare'] = int(round(p.loc[m, 'Tot_bef'].sum()))
    ut['befolkning'] = {GRUPPER[g]: int(round(p[g].sum())) for g in GRUPPER}
    return ut


def kedjeplan(ut):
    """Omloppsplan i b4_omlopp-format (buss, nasta, vand_efter, genomgang) för en given tilldelning av turer till bussar."""
    import b4_omlopp as O
    gen = set(map(tuple, O.NORMPAR))
    d = ut.sort_values(['buss', 'avg']).reset_index(drop=True)
    forsta = d.groupby('buss').avg.min().sort_values()
    d['buss'] = d.buss.map({b: i + 1 for i, b in enumerate(forsta.index)})
    d = d.sort_values(['buss', 'avg']).reset_index(drop=True)
    nasta = np.full(len(d), -1)
    for _, g in d.groupby('buss'):
        ix = g.index.to_numpy(); nasta[ix[:-1]] = ix[1:]
    d['nasta'] = nasta
    d['vand_efter'] = [d.avg[j] - d.ank[i] if j >= 0 else np.nan for i, j in enumerate(nasta)]
    d['genomgang'] = [bool(j >= 0 and (d.linje[i], d.linje[j]) in gen and d.avg[j] - d.ank[i] <= O.DEPA_GRANS)
                      for i, j in enumerate(nasta)]
    return d


def tidsoptimera(tt, pl0, kedja_vo=True):
    """Justerade avgångstider: kedjor enligt dagens omlopp med minst VAND_OPT min vändtid (se modulens docstring)."""
    import b4_omlopp as O
    kt = tt.set_index('trip_id')
    skift = pd.Series(0.0, index=kt.index)
    grupper = [{'N', 'S'}] + ([{'V', 'Ö'}] if kedja_vo else [])
    kedjor = [d for _, d in pl0.sort_values(['buss', 'avg']).groupby('buss')
              if any(set(d.linje) <= gr for gr in grupper)]
    for _ in range(30):                                             # kedjorna + lika förskjutning per linje, tills stabilt
        fore = skift.copy()
        for d in kedjor:
            klar = -1e9
            for x in d.itertuples():
                dep = max(x.avg + skift[x.trip_id], klar + VAND_OPT)
                skift[x.trip_id] = dep - x.avg; klar = dep + kt.at[x.trip_id, 'kortid']
        for lin in set().union(*grupper):
            ids = tt.loc[tt.linje == lin].sort_values('avg').trip_id
            skift[ids] = skift[ids].cummax().to_numpy()
        if (skift - fore).abs().max() < 1e-6:
            break
    if not kedja_vo:                                                # Västra/Östra: högst MAX_SKIFT_VO min senare
        bussar = []
        for x in tt[tt.linje.isin(['V', 'Ö'])].sort_values('avg').itertuples():
            kand = [(i, k) for i, k in enumerate(bussar) if k + VAND_OPT <= x.avg + MAX_SKIFT_VO]
            if kand:
                i, k = min(kand, key=lambda c: max(c[1] + VAND_OPT, x.avg))
                dep = max(x.avg, k + VAND_OPT); bussar[i] = dep + x.kortid
            else:
                dep = x.avg; bussar.append(dep + x.kortid)
            skift[x.trip_id] = dep - x.avg
    ut = tt.copy(); ut['skift'] = ut.trip_id.map(skift).fillna(0.0)
    ut['avg'] = ut.avg + ut.skift; ut['ank'] = ut.avg + ut.kortid
    # omloppen: dagens block behålls (Norra/Södra mitt på dagen samlat på ett omlopp, långt uppehåll för det andra,
    # beställaren 2026-12-08); bara grupper som inte ryms i dagens kedjor (Västra/Östra i Kjell 2) byggs om
    buss = pl0.set_index('trip_id').buss.astype(int)
    fast = ut.linje.isin(set().union(*grupper) | {'J'})
    tilldel = ut.loc[fast, 'trip_id'].map(buss)
    rest = ut[~fast]
    if len(rest):
        pr = O.bygg_omlopp(rest, min_vand=VAND_OPT, genomgang_min=VAND_OPT)
        for tid_, b in zip(pr.trip_id, pr.buss):
            tilldel[ut.index[ut.trip_id == tid_][0]] = 100 + b
    pl = kedjeplan(ut.assign(buss=tilldel.reindex(ut.index).to_numpy()))
    nt = O.nyckeltal(pl)
    stat = {l: {'turer_flyttade': int((ut[ut.linje == l].skift > 0.05).sum()),
                'medel_min': round(float(ut[(ut.linje == l) & (ut.skift > 0.05)].skift.mean()), 1)
                if (ut[ut.linje == l].skift > 0.05).any() else 0.0,
                'max_min': round(float(ut[ut.linje == l].skift.max()), 1)} for l in 'NSVÖJ'}
    return pl, nt, ut, stat


# ---------------------------------------------------------------- principskisser (samma format som a0_principskiss)
def skisser():
    from ua_principskisser import F, bas, full, linje, ny_skiss, spara, L
    from a0_principskiss import andpunkt, etikett, hpl
    N_, O_, V_ = F['N'], F['Ö'], F['V']
    kyrka = (6.6, 15.4)

    def jomala(ax, ut):
        """Norra: ut-sträcka → Godbyvägen norrut → Jomala kyrka → Nya Godbyvägen söderut → Maxinge → Sjukhuset."""
        linje(ax, ut + [(6.6, 9.4), (6.6, 15.0), kyrka], N_, 'en', z=4.4)
        linje(ax, [kyrka, (5.65, 15.4), (5.65, 9.05), (4.75, 9.05)], N_, 'en', z=4.4)
        full(ax, ['N_hem'])
        andpunkt(ax, kyrka, 'N', N_); etikett(ax, kyrka, 'Jomala kyrkby', dx=0.5)
        hpl(ax, (6.6, 13.8)); etikett(ax, (6.6, 13.8), 'Vikingahallen', dx=0.35)
        etikett(ax, (6.6, 12.7), 'Godbyvägen', dx=0.35)
        hpl(ax, (5.65, 12.6)); etikett(ax, (5.65, 12.6), 'Maxinge', dx=-0.35, ha='right')
        etikett(ax, (5.65, 14.0), 'Nya Godbyvägen', dx=-0.35, ha='right')

    def ostra(ax, skol):
        """Östra ut via Godbyvägen – Bolstavägen – Hindersböle – Lemlandsvägen; skol: 'genvag' eller 'idag'."""
        linje(ax, [(5.95, 5.75), (6.25, 8.45), (7.05, 8.45), (7.05, 10.6), (7.45, 10.6), (7.6, 9.9), (7.7, 9.3),
                   (7.7, 8.45), (10.2, 8.45)], O_, 'en', z=4.3)
        full(ax, ['O_kalm', 'O_knut', 'O_hem', 'O_hem2'])
        streck = dict(color=O_, lw=2.0, ls=(0, (2, 1.6)), zorder=4.35)
        if skol == 'genvag':                     # Strandnäs skola och direkt upp på Godbyvägen
            ax.plot([6.8, 6.8, 7.05], [8.45, 9.05, 9.05], **streck)
        else:                                    # skolturerna som i dag: via skolan och Nabben direkt mot Kalmsta
            ax.plot([6.8, 6.8, 7.0, 7.0], [8.45, 9.05, 9.05, 8.45], **streck)
            ax.plot([7.05, 7.7], [8.45, 8.45], **streck)
        return L(O_, 'Östra skolturer' + (' (som i dag)' if skol == 'idag' else ''), ls=(0, (2, 1.6)), lw=2)

    ut = []
    titlar = {'1': 'UA Kjell 1 – Östra linjen tar Hindersböleslingan (principskiss)',
              '2': 'UA Kjell 2 – Skolturerna görs separata (principskiss)',
              '3': 'UA Kjell 3 – Västra linjen kör ut via Strandgatan (principskiss)'}
    for nr, titel in titlar.items():
        fig, ax = ny_skiss(titel, ylim=(-1.4, 16.2), figsize=(8.2, 12.6))
        bas(ax, utan=['N_upp', 'N_max', 'N_slinga', 'O_ut'] + (['V_centrum'] if nr == '3' else []), maxinge=False,
            andpunkter='VÖSJ', sviby=(3.1, 12.95))
        h_skol = ostra(ax, 'genvag' if nr == '1' else 'idag')
        if nr in '12':
            jomala(ax, [(5.65, 5.75), (5.65, 8.1), (6.6, 8.6)])
        else:
            jomala(ax, [(6.15, 5.75), (6.45, 8.3), (6.6, 8.6)])
            etikett(ax, (6.35, 7.2), 'Österleden', dx=0.3)
            linje(ax, [(5.6, 5.75), (5.6, 8.0), (5.1, 8.45), (4.45, 8.45)], V_, 'en', z=4.25)   # ut via Polishuset
            linje(ax, [(4.45, 8.45), (4.45, 6.9), (5.05, 5.75)], V_, 'en', z=4.2)               # hem som i dag
            full(ax, ['V_sviby', 'V_mockelo', 'V_slinga'])
            hpl(ax, (5.6, 7.0)); etikett(ax, (5.6, 7.0), 'Polishuset', dx=-0.3, ha='right', dy=0.0)
        # Vikingagränd: söder om Maxinge, mellan Nya Godbyvägen och Godbyvägen – ingen linje passerar längre
        ax.scatter([6.12], [11.0], s=120, marker='X', color='#55534e', edgecolor='white', lw=0.8, zorder=14)
        ax.plot([6.12, 7.05], [11.0, 11.75], color='#55534e', lw=0.8, zorder=13.5)          # hänvisningslinje
        etikett(ax, (7.05, 11.75), 'Vikingagränd', dx=0.0)
        ut.append(spara(fig, ax, [h_skol], f'skiss_kjell{nr}.png', ny_hpl=False, borttagna=True))
    return ut


def omloppsfigur(pl0, planer, turer_):
    import b4_omlopp as O
    fig, axs = plt.subplots(4, 1, figsize=(11.4, 12.0), gridspec_kw={'height_ratios': [5, 6, 6, 5]})
    O.rita_omlopp(axs[0], pl0, titel='I dag – 5 bussar', t0=6 * 60 + 10)
    andr = lambda tt: set(tt.loc[tt.delta.abs() > 0.05, 'trip_id'])
    for ax, nr in zip(axs[1:], '123'):
        pl = planer['kjell' + nr]
        O.rita_omlopp(ax, pl.assign(omlopp=np.nan),
                      titel=f'UA Kjell {nr}, justerade avgångstider: {pl.buss.nunique()} bussar',
                      andrade=andr(turer_['kjell' + nr]), t0=6 * 60 + 10)
    O.omlopp_forklaring(fig, extra=[Patch(facecolor='none', edgecolor='#1f1f1e', ls=(0, (1, 1)),
                                          label='Avgår senare än i dag')])
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    ut = C.KARTOR / 'kjell_omlopp.png'
    K.fullnamn_fig(fig); fig.savefig(ut, dpi=200, bbox_inches='tight'); plt.close(fig)
    return ut


if __name__ == '__main__':
    r, pl0, planer, turer_ = berakna()
    print(json.dumps({k: v for k, v in r.items()}, ensure_ascii=False, indent=1, default=float))
    print(skisser()); print(omloppsfigur(pl0, planer, turer_))
