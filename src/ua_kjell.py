# -*- coding: utf-8 -*-
"""UA Kjell 1 och 2 – beställarens förslag för Jomala (Excelfilen "Förslag Jomala", 2026-12-08).

Gemensamt för båda: linje Norra kör Godbyvägen norrut via Bo-Bil till Jomala kyrkby och kommer tillbaka på Nya
Godbyvägen söderut, förbi Maxinge (hållplatsen på västra sidan nås i rätt riktning) – Hjortronstigen – Doktorsvägen –
Sjukhuset – Yrkesgymnasiet – Centrum. Norras slinga via Hindersböle tas över av linje Östra, som på väg ut kör
Nabben – Bolstavägen – Lillåkersvägen – Högbackagatan – Backebergs sportfält – Hindersbölevägen – Örtvägen –
Lemlandsvägen – Kalmsta. Vikingagränd utgår.

  Kjell 1 (förslag A): Norra kör som i dag ut via Polishuset – Strandgränd – Musikinstitutet – Vedhuggsvägen och därifrån
                       Godbyvägen norrut.
  Kjell 2 (förslag B): Norra kör ut den östra vägen (som Östra) till Nabben och direkt upp på Godbyvägen. Linje Västra
                       tar över stråket Doktorsvägen – Vedhuggsvägen – Musikinstitutet – Strandgränd – Polishuset på väg
                       in till Centrum (i stället för Tekniska verken – Ålandsplan – Savoy, som Östra fortsatt trafikerar).

  * Väglängd och körtid: oförändrade delsträckor enligt tidtabellen och dagens segment (OSRM); nya delsträckor med OSRM
    per delsträcka (bearings vid hållplatserna), busstid = OSRM-tid × 1,05 + 0,3 min per uppehåll (som b4_ua8_jomala).
  * Omlopp: b4_omlopp.bygg_omlopp med de nya körtiderna; byte mellan linjegrupper straffas så att förarna växlar inom
    paren. Först med dagens avgångstider (pulsen), sedan med justerade avgångstider (beställaren 2026-12-08: tiderna
    får ändras för att minimera antalet bussar, se tidsoptimera): bussarna följer dagens omlopp (Norra ↔ Södra,
    Västra ↔ Östra) och nästa tur avgår när bussen kommit in plus minst VAND_OPT min. Västra/Östra förskjuts lika
    mycket på båda bussarna (kumulativt maximum), så att intervallen förblir jämna. Räcker inte det (Kjell 2) får
    Västra/Östra-turer avgå högst MAX_SKIFT_VO min senare och omloppen byggs om med minsta antal fordon.
  * Restid för dagens resenärer: OD-matrisen på restidsnätet (b4_natverk) med de ändrade mönstren. Resor till och från
    Jomala kyrkby finns inte i stadstrafikens data och ingår inte.
  * Turtäthet: unika turer inom 400 m (a2-metoden) före och efter; invånare (50 m-punkter) med bättre/sämre klass.
Utdata: data/processed/ua_kjell.json, output/kartor/skiss_kjell1.png, skiss_kjell2.png, kjell_omlopp.png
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
SJ2 = '9025302000039602'                                    # Sjukhuset (andra sidan)
JOMALA = [STRH, BBN, DKN, VHN, FHN, JKN, JKS, FHS, VHS, MX]
BEAR = {STRH: '0,60', BBN: '0,60', DKN: '0,60', VHN: '0,60', FHN: '0,60', JKN: '0,60', JKS: '180,60',
        FHS: '180,60', VHS: '180,60', MX: '180,45'}
OSRM_FAKTOR, UPPEHALL = 1.05, 0.3
BYTE_GRUPP_STRAFF = 30.0
VAND_OPT = 2.0                      # min vändtid vid justerade avgångstider
MAX_SKIFT_VO = 15.0                 # min – största förskjutning för Västra/Östra när kedjan inte räcker


def _osrm(a, b, ba='', bb=''):
    import requests
    import s01_vagdragning as V
    from pyproj import Transformer
    till = Transformer.from_crs(C.CRS_METRISK, C.CRS_WGS84, always_xy=True)
    fran = Transformer.from_crs(C.CRS_WGS84, C.CRS_METRISK, always_xy=True)
    u = f'{V.OSRM_URL}/route/v1/driving/' + ';'.join('%.6f,%.6f' % till.transform(*p) for p in (a, b))
    r = requests.get(u, params={'overview': 'full', 'geometries': 'geojson', 'continue_straight': 'true',
                                'bearings': f'{ba};{bb}'}, timeout=30).json()
    rt = r['routes'][0]; c = np.array(rt['geometry']['coordinates']); time.sleep(0.3)
    X, Y = fran.transform(c[:, 0], c[:, 1])
    return np.column_stack([X, Y]), rt['distance'] / 1000, rt['duration'] / 60 * OSRM_FAKTOR + UPPEHALL


class Nat:
    """Hjälp: delsträckor med väglängd och körtid – dagens (tidtabell + segment) eller nya (OSRM)."""

    def __init__(self):
        import b4_natverk as N
        import s01_vagdragning as V
        self.H = pd.read_csv(P / 'a2_hallplatser_avgangar.csv', index_col=0, dtype={'stop_id': str})
        self.sg = V.segmentgeometri(); self.L = V.langd
        self.akt = {}
        for m in N.monster():
            for k, (a, b) in enumerate(zip(m['stopp'][:-1], m['stopp'][1:])):
                self.akt.setdefault((a, b), float(m['akt'][k]))
        self.cache = {}

    def xy(self, s):
        return tuple(self.H.loc[s, ['x', 'y']])

    def del_(self, a, b, ny=False):
        if not ny and (a, b) in self.sg and (a, b) in self.akt:
            return self.sg[(a, b)], self.L(self.sg[(a, b)]) / 1000, self.akt[(a, b)]
        if (a, b) not in self.cache:
            self.cache[(a, b)] = _osrm(self.xy(a), self.xy(b), BEAR.get(a, ''), BEAR.get(b, ''))
        return self.cache[(a, b)]

    def rutt(self, seq, ny=()):
        return [self.del_(a, b, ny=(i in ny)) for i, (a, b) in enumerate(zip(seq[:-1], seq[1:]))]


def berakna():
    import b4_natverk as N
    import b4_omlopp as O
    import b4_ua as F
    import data_las as D
    import s01_vagdragning as V
    import tackningsytor as T
    nat = Nat(); H = nat.H
    lm = V.monster_per_linje()
    n0 = list(lm['N'][0][0]); o0 = list(lm['Ö'][0][0]); v0 = list(lm['V'][0][0])
    u3 = json.load(open(P / 'b4_ua3_slinga.json', encoding='utf-8')); k3 = u3['stopp_ny'].index(MX)
    svans = u3['stopp_ny'][k3:]                                     # Maxinge – Hjortronstigen – … – Sjukhuset – … – Centrum
    svans_del = [(np.array(g), nat.L(np.array(g)) / 1000, a) for g, a in zip(u3['geometri_ny'][k3:], u3['akt_ny'][k3:])]

    # --- Norra
    iv = n0.index('9025302000062001')                               # Vedhuggsvägen
    nA = n0[:iv + 1] + JOMALA
    rA = nat.rutt(n0[:iv + 1]) + nat.rutt([n0[iv]] + JOMALA, ny=range(99))
    nB = [o0[0], NAB_UT] + JOMALA
    rB = nat.rutt([o0[0], NAB_UT]) + nat.rutt([NAB_UT] + JOMALA, ny=range(99))
    norra = {k: (st + svans[1:], r + svans_del) for k, (st, r) in {'1': (nA, rA), '2': (nB, rB)}.items()}
    # --- Östra: slingan via Hindersböle på väg ut (Nabben – Bolstavägen … Lemlandsvägen – Kalmsta)
    i12, i18 = n0.index('9025302000063301'), n0.index('9025302000061701')
    slinga = n0[i12:i18 + 1]
    o_ny = [o0[0], NAB_UT] + slinga + o0[2:]
    r_o = (nat.rutt([o0[0], NAB_UT]) + nat.rutt([NAB_UT, slinga[0]], ny=[0]) + nat.rutt(slinga)
           + nat.rutt([slinga[-1], KAL_UT], ny=[0]) + nat.rutt(o0[2:]))
    # --- Västra (Kjell 2): in via Sjukhuset – Doktorsvägen – Polishuset i stället för Tekniska verken – Ålandsplan
    i18v = v0.index('9025302000055901')
    upp = n0[:n0.index('9025302000061601') + 1][::-1]               # Doktorsvägen 1A … Polishuset – Centrum
    v_ny = v0[:i18v + 1] + [SJ2] + upp
    r_v = nat.rutt(v0[:i18v + 1]) + nat.rutt([v0[i18v], SJ2] + upp, ny=range(99))

    langd = lambda r: sum(x[1] for x in r); tid = lambda r: sum(x[2] for x in r)
    r_n0, r_o0, r_v0 = nat.rutt(n0), nat.rutt(o0), nat.rutt(v0)
    d = {'N1': (tid(norra['1'][1]) - tid(r_n0), langd(norra['1'][1]) - langd(r_n0)),
         'N2': (tid(norra['2'][1]) - tid(r_n0), langd(norra['2'][1]) - langd(r_n0)),
         'Ö': (tid(r_o) - tid(r_o0), langd(r_o) - langd(r_o0)),
         'V': (tid(r_v) - tid(r_v0), langd(r_v) - langd(r_v0))}

    # --- omlopp
    O.ANNAT_BYTE_STRAFF = BYTE_GRUPP_STRAFF
    t = O.turer(); pl0 = O.omlopp_operator(t); nt0 = O.nyckeltal(pl0)
    def omlopp(andr):
        tt = t.copy(); tt['delta'] = 0.0
        for lin, (dt, dk) in andr.items():
            m = tt.linje == lin
            tt.loc[m, 'kortid'] += dt; tt.loc[m, 'ank'] += dt; tt.loc[m, 'km'] += dk; tt.loc[m, 'delta'] = dt
        pl = O.bygg_omlopp(tt); return pl, O.nyckeltal(pl), tt
    pl1, nt1, t1 = omlopp({'N': d['N1'], 'Ö': d['Ö']})
    pl2, nt2, t2 = omlopp({'N': d['N2'], 'Ö': d['Ö'], 'V': d['V']})

    # --- restid
    zoner = list(pd.read_csv(P / 'a1_restider_min.csv', index_col=0).index)
    mon0 = N.monster(); nat0 = N.Nat(mon0, zoner); fak = N.dagsfaktor()
    om = D.hallplatsomraden()['omrade']
    def byt(mon, lin, stopp, r):
        huvud = max([m for m in mon if m['linje'] == lin], key=lambda m: len(m['turer']))
        ut = []
        for m in mon:
            if m['linje'] != lin:
                ut.append(m)
            elif m is huvud or (lin == 'Ö' and tuple(m['stopp'][:3]) == tuple(o0[:3])):
                st = stopp if m is huvud else [o0[0], NAB_UT] + slinga + list(m['stopp'][2:])
                rr = r if m is huvud else (r_o[:1 + len(slinga) + 1] + [(None, 0, a) for a in m['akt'][2:]])
                ut.append({**m, 'stopp': tuple(st), 'zoner': tuple(om.reindex(st).fillna('?')),
                           'akt': np.array([x[2] for x in rr])})
            else:
                ut.append(m)
        return ut
    def effekt(mon1):
        j = N.jamfor(nat0, N.Nat(mon1, zoner))
        v = lambda k: round(float((j['FM'][k] + j['EM'][k]) / 2 * fak), 0)
        return {'resenarsminuter_vardag': v('resenarsminuter_h'), 'resor_kortare_vardag': v('resor_kortare_h'),
                'resor_langre_vardag': v('resor_langre_h')}
    m1 = byt(byt(mon0, 'N', *norra['1']), 'Ö', o_ny, r_o)
    m2 = byt(byt(byt(mon0, 'N', *norra['2']), 'Ö', o_ny, r_o), 'V', v_ny, r_v)

    # --- turtäthet (unika turer inom 400 m)
    hpl0 = F.hallplatser_med_avgangar()
    pkt = pd.read_csv(P / 'a2_delpunkter.csv.gz')
    tur = {l: frozenset(t.loc[t.linje == l, 'trip_id']) for l in 'NÖV'}
    typ = type(next(iter(hpl0.turer.iloc[0]))) if len(hpl0.turer.iloc[0]) else str
    tur = {l: frozenset(typ(x) for x in v) for l, v in tur.items()}
    def hpl_med(andr):
        h = hpl0.copy(); h['turer'] = h.turer.astype(object)
        for lin, gamla, nya in andr:
            for s in set(gamla) - set(nya):
                if s in h.index:
                    h.at[s, 'turer'] = frozenset(h.at[s, 'turer'] - tur[lin])
            for s in set(nya) - set(gamla):
                if s in h.index:
                    h.at[s, 'turer'] = frozenset(h.at[s, 'turer'] | tur[lin])
        return h
    a0, _ = T.avgangar_inom(pkt, hpl0)
    kl = lambda a: np.array([T.klass(x) for x in a])
    k0 = kl(a0)
    def tack(h):
        a1, _ = T.avgangar_inom(pkt, h); k1 = kl(a1); b = pkt.bef.to_numpy()
        return {'battre_klass_inv': round(float(b[k1 > k0].sum())), 'samre_klass_inv': round(float(b[k1 < k0].sum())),
                'ny_tackning_inv': round(float(b[(a0 == 0) & (a1 > 0)].sum())),
                'forlorad_tackning_inv': round(float(b[(a0 > 0) & (a1 == 0)].sum())),
                'fler_avg_inv': round(float(b[a1 > a0].sum())), 'farre_avg_inv': round(float(b[a1 < a0].sum()))}
    h1 = hpl_med([('N', n0, norra['1'][0]), ('Ö', o0, o_ny)])
    h2 = hpl_med([('N', n0, norra['2'][0]), ('Ö', o0, o_ny), ('V', v0, v_ny)])
    nm = lambda seq: [H.loc[s, 'namn'] for s in seq]

    def rad(nt, tt, mon1, h, extra):
        return {'fordon': nt['fordon'], 'fler_fordon': nt['fordon'] - nt0['fordon'],
                'fordonskm_vardag': round(nt['km'] - nt0['km'], 1),
                'fordonskm_ar': int(round((nt['km'] - nt0['km']) * 250 + 5 * 52 * extra, -2)),
                'omloppstid_h': nt['omloppstid_h'], 'vandningar_under_rek': nt['vandningar_under_rek'],
                'min_vandtid': nt['min_vandtid'], **effekt(mon1), 'tackning': tack(h)}
    res = {'idag': {'fordon': nt0['fordon'], 'km': nt0['km']},
           'norra_idag_min': round(tid(r_n0), 1), 'ostra_idag_min': round(tid(r_o0), 1),
           'vastra_idag_min': round(tid(r_v0), 1),
           'delta': {k: {'min_per_tur': round(v[0], 1), 'km_per_tur': round(v[1], 2)} for k, v in d.items()},
           'kjell1': {'norra': nm(norra['1'][0]), 'norra_min': round(tid(norra['1'][1]), 1),
                      'norra_km': round(langd(norra['1'][1]), 1), 'ostra': nm(o_ny),
                      **rad(nt1, t1, m1, h1, d['N1'][1] + d['Ö'][1])},
           'kjell2': {'norra': nm(norra['2'][0]), 'norra_min': round(tid(norra['2'][1]), 1),
                      'norra_km': round(langd(norra['2'][1]), 1), 'vastra': nm(v_ny),
                      **rad(nt2, t2, m2, h2, d['N2'][1] + d['Ö'][1] + d['V'][1])}}
    i_jk = norra['1'][0].index(JKN)
    res['kjell1']['centrum_jomala_kyrka_min'] = round(tid(norra['1'][1][:i_jk]), 1)
    res['kjell2']['centrum_jomala_kyrka_min'] = round(tid(norra['2'][1][:norra['2'][0].index(JKN)]), 1)
    res['kjell1']['centrum_maxinge_min'] = round(tid(norra['1'][1][:norra['1'][0].index(MX)]), 1)
    res['kjell2']['centrum_maxinge_min'] = round(tid(norra['2'][1][:norra['2'][0].index(MX)]), 1)
    res['norra_centrum_maxinge_idag_min'] = round(tid(r_n0[:n0.index(MX)]), 1)
    po1, no1, u1, s1 = tidsoptimera(t1, pl0, kedja_vo=True)
    po2, no2, u2, s2 = tidsoptimera(t2, pl0, kedja_vo=False)
    for k, (no, st) in (('kjell1', (no1, s1)), ('kjell2', (no2, s2))):
        res[k]['tider_justerade'] = {'fordon': no['fordon'], 'fler_fordon': no['fordon'] - nt0['fordon'],
                                     'fordonskm_vardag': round(no['km'] - nt0['km'], 1),
                                     'omloppstid_h': no['omloppstid_h'], 'min_vandtid': no['min_vandtid'],
                                     'vandningar_under_rek': no['vandningar_under_rek'], 'forskjutning': st}
    json.dump(res, open(P / 'ua_kjell.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=float)
    return res, pl0, po1, po2, u1, u2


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
    from ua_principskisser import F, bas, full, linje, ny_skiss, spara, stjarna, L
    from a0_principskiss import andpunkt, etikett, hpl
    N_, O_, V_ = F['N'], F['Ö'], F['V']
    kyrka = (6.6, 15.4)

    def jomala(ax, ut):
        """Norra: ut-sträcka → Godbyvägen norrut → Jomala kyrka → Nya Godbyvägen söderut → Maxinge → Sjukhuset."""
        linje(ax, ut + [(6.6, 9.4), (6.6, 15.0), kyrka], N_, 'en', z=4.4)
        linje(ax, [kyrka, (5.65, 15.4), (5.65, 9.05), (4.75, 9.05)], N_, 'en', z=4.4)
        full(ax, ['N_hem'])
        andpunkt(ax, kyrka, 'N', N_); etikett(ax, kyrka, 'Jomala kyrkby', dx=0.5)
        stjarna(ax, (6.6, 11.6), 'Bo-Bil', dx=0.45)
        hpl(ax, (6.6, 13.8)); etikett(ax, (6.6, 13.8), 'Vikingahallen', dx=0.35)
        etikett(ax, (6.6, 12.7), 'Godbyvägen', dx=0.35)
        hpl(ax, (5.65, 12.6)); etikett(ax, (5.65, 12.6), 'Maxinge', dx=-0.35, ha='right')
        etikett(ax, (5.65, 14.0), 'Nya Godbyvägen', dx=-0.35, ha='right')

    def ostra(ax):
        linje(ax, [(5.95, 5.75), (6.25, 8.45), (7.05, 8.45), (7.05, 10.6), (7.45, 10.6), (7.6, 9.9), (7.7, 9.3),
                   (7.7, 8.45), (10.2, 8.45)], O_, 'en', z=4.3)
        full(ax, ['O_kalm', 'O_knut', 'O_hem', 'O_hem2'])

    ut = []
    for nr, titel in (('1', 'UA Kjell 1 – Norra till Jomala kyrkby via Polishuset (principskiss)'),
                      ('2', 'UA Kjell 2 – Norra till Jomala kyrkby via Nabben, Västra via Polishuset (principskiss)')):
        fig, ax = ny_skiss(titel, ylim=(-1.4, 16.2), figsize=(8.2, 12.6))
        bas(ax, utan=['N_upp', 'N_max', 'N_slinga', 'O_ut'] + (['V_centrum'] if nr == '2' else []), maxinge=False, andpunkter='VÖSJ',
            sviby=(3.1, 12.95))
        ostra(ax)
        if nr == '1':
            jomala(ax, [(5.65, 5.75), (5.65, 8.1), (6.6, 8.6)])
            hnd = [L(N_, 'Norra'), L(O_, 'Östra')]
        else:
            jomala(ax, [(6.15, 5.75), (6.45, 8.3), (6.6, 8.6)])
            linje(ax, [(5.05, 5.75), (4.45, 6.9), (4.45, 8.45)], V_, 'en', z=4.2)              # Västra ut som i dag
            linje(ax, [(4.45, 8.45), (5.25, 8.45), (5.25, 6.2), (5.45, 5.75)], V_, 'en', z=4.25)  # in via Polishuset
            full(ax, ['V_sviby', 'V_mockelo', 'V_slinga'])
            etikett(ax, (5.25, 7.3), 'Polishuset', dx=0.3)
            hnd = [L(N_, 'Norra'), L(O_, 'Östra'), L(V_, 'Västra')]
        ax.scatter([6.15], [10.2], s=120, marker='X', color='#55534e', edgecolor='white', lw=0.8, zorder=14)
        hnd.append(Line2D([], [], marker='X', ls='', color='#55534e', markeredgecolor='white', markersize=9,
                          label='Vikingagränd utgår'))
        ut.append(spara(fig, ax, hnd, f'skiss_kjell{nr}.png'))
    return ut


def omloppsfigur(pl0, pl1, pl2, t1, t2):
    import b4_omlopp as O
    fig, axs = plt.subplots(3, 1, figsize=(11.4, 9.0), gridspec_kw={'height_ratios': [5, 5, 6]})
    O.rita_omlopp(axs[0], pl0, titel='I dag – 5 bussar', t0=6 * 60 + 10)
    andr = lambda tt: set(tt.loc[tt.delta > 0, 'trip_id'])
    O.rita_omlopp(axs[1], pl1.assign(omlopp=np.nan),
                  titel=f'UA Kjell 1, justerade avgångstider: {pl1.buss.nunique()} bussar', andrade=andr(t1),
                  t0=6 * 60 + 10)
    O.rita_omlopp(axs[2], pl2.assign(omlopp=np.nan),
                  titel=f'UA Kjell 2, justerade avgångstider: {pl2.buss.nunique()} bussar', andrade=andr(t2),
                  t0=6 * 60 + 10)
    O.omlopp_forklaring(fig, extra=[Patch(facecolor='none', edgecolor='#1f1f1e', ls=(0, (1, 1)),
                                          label='Avgår senare än i dag')])
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    ut = C.KARTOR / 'kjell_omlopp.png'
    K.fullnamn_fig(fig); fig.savefig(ut, dpi=200, bbox_inches='tight'); plt.close(fig)
    return ut


if __name__ == '__main__':
    r, pl0, pl1, pl2, t1, t2 = berakna()
    print(json.dumps(r, ensure_ascii=False, indent=1, default=float))
    print(skisser()); print(omloppsfigur(pl0, pl1, pl2, t1, t2))
