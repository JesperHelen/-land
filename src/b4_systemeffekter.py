# -*- coding: utf-8 -*-
"""B4 – Systemeffekter av de enskilda utredningsalternativen (täckningsgrad före/efter, omlopp, resenärer).

Utredningsalternativen redovisas var för sig. Omloppen följer normen att föraren byter linje i centrum Syd ↔ Norr
(S ↔ N) och Öst ↔ Väst (Ö ↔ V), se b4_omlopp.py. Linje V och Ö körs var för sig – sammanslagning är utesluten
(beställaren 2026-12-09). Scenarier (driftformerna kommer från b4_ua.omlopp_scenarier):
  idag      Dagens linjenät.
  1a        Möckelö Strand ny via dagens vägar (+4,5 min/tur), alla turer – kräver fler bussar (kostnadsunderlag).
  1a_ryms   1a med dagens tidtabell, bara de turer som ryms i omloppen (huvudalternativ).
  1b        Möckelö Strand ny via förlängd Norrgårdsvägen, slinga (+2,5 min/tur), de turer som ryms (huvudalternativ).
  2         N2 på linje Ö.
  3         Linje N via Bo-Bil.
  4         Linje V till flygplatsen, alla turer (kräver fler bussar).
  4_ryms    4 med dagens tidtabell, de turer som ryms.
  4_Y       'Y': bara V-turerna för flygen; Ö-turen som samma buss kör efter avgår några minuter senare (huvudalternativ).
  5         Linje V via Cedersvägen, linje N rakt på Västra utfarten, de V-turer som ryms (huvudalternativ).
För varje scenario: omlopp (fordon, omloppstid, körtid, km, robusthet), täckningsgrad i Mariehamn (400 m,
turtäthetsklasser, svag och otäckt befolkning), resenärseffekter (OD-utläggning) och tillkommande påstigande.
Utdata: data/processed/b4_systemeffekter.json, b4_systemeffekter_omlopp.csv, b4_systemeffekter_tackning.csv.gz,
        output/kartor/b4_10_ua4_karta.png, b4_13_systemeffekter.png, b4_14_tackning_fore_efter.png, b4_16_avgangar_forandring.png
"""
import json
import sys
from functools import lru_cache
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import to_rgba
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C  # noqa: E402
import data_las as D  # noqa: E402
import kartlib as K  # noqa: E402
import b4_omlopp as O  # noqa: E402
import b4_natverk as N  # noqa: E402
import b4_ua as F  # noqa: E402
from a2_tackning import KLASSER, avgangar_inom, hallplatser_med_avgangar, klass, sammanstall  # noqa: E402

P = C.PROCESSED
# id, UA, driftform (nyckel i b4_ua.omlopp_scenarier)
SCENARIER = [('idag', None, None), ('1a', '1a', 'alla'), ('1a_ryms', '1a', 'ryms'),
             ('1b', '1b', 'ryms'), ('2', '2', 'alla'), ('3', '3', 'alla'),
             ('4', '4', 'alla'), ('4_ryms', '4', 'ryms'), ('4_Y', '4', 'Y_skift'),
             ('5', '5', 'ryms'), ('5_N', '5', 'N')]
BATTRE, SAMRE = '#2f9e44', '#c0392b'


def atgarder():
    xy = F.stopp_xy()
    ut = {f['id']: f for f in F.alternativ()}
    bb = F.bobil_delta(xy)
    ut['3']['delta'], ut['3']['km_tur'] = bb['delta_min'], bb['delta_km']
    ut['sol'] = {'id': 'sol', 'typ': 'indrag', 'linje': 'Ö', 'bort': F.HPL['Solberget'], 'till': [], 'delta': None}
    return ut, xy


def berorda_turer(f, t):
    lt = t[t.linje == f['linje']]
    if f['typ'] == 'ny' and f['segment'][1] is None:
        lt = lt[lt.monster.map(lambda m: f['segment'][0] in m)]
    return list(lt.sort_values('avg').trip_id)


UTESLUTEN = ('1a', '4')        # driftformer som kräver fler bussar – uteslutna, redovisas bara i rapporten
HUVUD = {'1a_ryms': '1a', '1b': '1b', '2': '2', '3': '3', '4_Y': '4', '5': '5'}   # huvudalternativ per UA (kartan)


def namn(sid, v):
    n, tot, b = v.get('turer', 0), v.get('turer_tot', 0), v['omlopp']['fordon']
    return {'idag': 'I dag',
            '1a': f"UA 1a Möckelö Strand ny via dagens vägar – alla {tot} turer, dagens tidtabell ({b} bussar, utesluten)",
            '1a_ryms': f"UA 1a Möckelö Strand ny via dagens vägar – dagens tidtabell, {n} av {tot} turer (huvudalternativ)",
            '1b': f"UA 1b Möckelö Strand ny via förlängd Norrgårdsvägen – dagens tidtabell, {n} av {tot} turer (huvudalternativ)",
            '2': 'UA 2 N2 på linje Ö (huvudalternativ)', '3': 'UA 3 Linje N via Bo-Bil (huvudalternativ)',
            '4': f"UA 4 Linje V till flygplatsen – alla {tot} turer, dagens tidtabell ({b} bussar, utesluten)",
            '4_ryms': f"UA 4 – dagens tidtabell, {n} av {tot} turer",
            '4_Y': f"UA 4 Linje V via flygplatsen – flygturerna ({n} av {tot}), Ö-turen efter några minuter senare "
                   f"(huvudalternativ)",
            '5': f"UA 5 Linje V via Cedersvägen, linje N rakt på Västra utfarten – dagens tidtabell, {n} av {tot} "
                 f"V-turer via svängen (huvudalternativ)",
            '5_N': "UA 5 variant – bara linje N rakt på, svängen utan buss"}[sid]


def kort(sid, v):
    n, tot, b = v.get('turer', 0), v.get('turer_tot', 0), v['omlopp']['fordon']
    return {'idag': 'I dag', '1a': f"UA 1a alla turer\n({b} bussar – utesluten)",
            '1a_ryms': f"UA 1a ★ dagens tidtabell\n({n} av {tot} turer)",
            '1b': f"UA 1b ★ förlängd Norr-\ngårdsvägen ({n} av {tot})", '2': 'UA 2 ★ N2 linje Ö', '3': 'UA 3 ★ N via Bo-Bil',
            '4': f"UA 4 alla turer\n({b} bussar – utesluten)", '4_ryms': f"UA 4 dagens tidtabell\n({n} av {tot} turer)",
            '4_Y': f"UA 4 ★ flygturerna\n({n} av {tot})",
            '5': f"UA 5 ★ svängen till V\n({n} av {tot})",
            '5_N': "UA 5 variant: bara N\nrakt på (ingen i svängen)"}[sid]


# ====================================================================== täckning
def hallplatser_scenario(hpl0, atg, turer, xy):
    h = hpl0.copy()
    for a, valda in turer.items():
        f = atg[a]; tn = frozenset(valda)
        if f['typ'] == 'flytta':                         # UA 5: N rakt på (alla turer), V tar svängen (valda)
            h = F.flytta_hallplatser(h, f, valda, f['turer_n'], xy)
            continue
        if not tn:
            continue
        if f['typ'] == 'ny':
            h.loc[f'NY_{a}'] = {'turer': tn, 'linjer': f['linje'], 'avgangar': len(tn), 'x': f['xy'][0],
                                'y': f['xy'][1], 'namn': f['hpl_namn']}
        else:
            h.at[f['bort'], 'turer'] = h.at[f['bort'], 'turer'] - tn
            for s in f['till']:
                if s in h.index:
                    h.at[s, 'turer'] = h.at[s, 'turer'] | tn
                else:
                    h.loc[s] = {'turer': tn, 'linjer': f['linje'], 'avgangar': len(tn), 'x': xy.at[s, 'x'],
                                'y': xy.at[s, 'y'], 'namn': xy.at[s, 'namn']}
    h = h[h.turer.map(len) > 0].copy()
    h['avgangar'] = h.turer.map(len)
    return h


# ====================================================================== resenärer
def monster_scenario(mon0, atg, turer, t, gen=()):
    """Mönster med UA:ns körtider; andelen turer som trafikerar en åtgärd skalar tillägget."""
    mon = []
    for a, valda in turer.items():                     # UA 5: N rakt på, V via svängen (tillägget skalat med andelen)
        f = atg[a]
        if f['typ'] == 'flytta':
            mon0 = F.flytta_monster(mon0, f, med_v=bool(valda),
                                    andel_v=len(valda) / max(len(berorda_turer(f, t)), 1))
    for m in mon0:
        m = dict(m); m['akt'] = m['akt'].copy(); s = list(m['stopp'])
        for a, valda in turer.items():
            f = atg[a]
            if m['linje'] != f['linje'] or not valda or f['typ'] == 'flytta':
                continue
            andel = len(valda) / max(len(berorda_turer(f, t)), 1)
            if f['typ'] == 'ny':
                a0, b0 = f['segment']
                for k in range(len(s) - 1):
                    if s[k] == a0 and (b0 is None or s[k + 1] == b0):
                        m['akt'][k] += f['delta'] * andel
                        break
            elif f['typ'] == 'indrag' and f['bort'] in s:         # hållplatsen dras in: direkt mellan grannarna
                k = s.index(f['bort'])
                d = F.direkttider().get((s[k - 1], s[k + 1]))
                tot = m['akt'][k - 1] + m['akt'][k]
                if d is not None and tot > d:
                    m['akt'][k - 1] *= d / tot; m['akt'][k] *= d / tot
            elif f['bort'] in s:
                k = s.index(f['bort'])
                z = list(m['zoner']); z[k] = 'Bo-Bil'; m['zoner'] = tuple(z)
                m['akt'][k - 1] += f['delta'] / 2; m['akt'][k] += f['delta'] / 2
        mon.append(m)
    for x, y in gen:                                   # genomgående: resenären sitter kvar från x till y
        mon = N.genomgaende(mon, x, y, O.GENOMGANG_MIN)
    return mon


def resenarer(nat0, mon, zoner):
    j = N.jamfor(nat0, N.Nat(mon, zoner)); fak = N.dagsfaktor()
    medel = lambda k: float(np.mean([j[p][k] for p in ('FM', 'EM')]))
    return {'resenarsminuter_vardag': round(medel('resenarsminuter_h') * fak, 1),
            'resor_langre_vardag': round(medel('resor_langre_h') * fak, 1),
            'resor_kortare_vardag': round(medel('resor_kortare_h') * fak, 1)}


# ====================================================================== huvudflöde
def avgangar_forandring(d, bef, urval):
    """Fler och färre avgångar per vardag inom 400 m (d = efter − i dag per delpunkt), viktat med befolkningen:
    invånare som får fler/färre avgångar och summan invånare × avgångar."""
    d = np.round(np.asarray(d, float)); bef = np.asarray(bef, float); u = np.asarray(urval, bool)
    plus, minus = u & (d > 0), u & (d < 0)
    return {'inv_fler': int(round(bef[plus].sum())), 'inv_farre': int(round(bef[minus].sum())),
            'invavg_fler': int(round((bef * d)[plus].sum())), 'invavg_farre': int(round((bef * d)[minus].sum())),
            'invavg_netto': int(round((bef * d)[u].sum())),
            'max_fler': int(d[plus].max()) if plus.any() else 0, 'max_farre': int(d[minus].min()) if minus.any() else 0}


def berakna():
    t = O.turer(); plan0 = O.bygg_omlopp(t); r = O.ram(t); ref = O.kopplingar(plan0)
    atg, xy = atgarder()
    pkt = pd.read_csv(P / 'a2_delpunkter.csv.gz')
    mh = pkt.mariehamn.to_numpy()
    hpl0 = hallplatser_med_avgangar()
    rate = F.pastigande_per_inv(pkt)
    zoner = list(pd.read_csv(P / 'a1_restider_min.csv', index_col=0).index)
    mon0 = N.monster(); nat0 = N.Nat(mon0, zoner)
    res, planer, kl, scen_f, hpl_scen, av = {}, [], {}, {}, {}, {}
    for sid, fid, k in SCENARIER:
        if fid is None:
            plan, nt, ok, rob, turer, skift = O.verifiera(t, {}, r, referens=ref) + (True, {}, {})
        else:
            if fid not in scen_f:
                scen_f[fid] = F.omlopp_scenarier(atg[fid], t, r, ref)
            s_ = scen_f[fid][k]
            plan, nt, ok, rob, turer, skift = s_['plan'], s_['nt'], s_['ok'], s_['robust'], {fid: s_['turer']}, s_['skift']
            if s_.get('solberget'):
                turer['sol'] = list(t[t.linje == 'Ö'].trip_id)
        h = hallplatser_scenario(hpl0, atg, turer, xy)
        hpl_scen[sid] = h
        avg, _ = avgangar_inom(pkt, h)
        av[sid] = np.asarray(avg, float)
        k_ = np.array([klass(v) for v in avg]); kl[sid] = k_
        p = pkt.assign(k=k_)
        tack_mh = sammanstall(p, 'k', mh); tack_alla = sammanstall(p, 'k')
        nya = {}
        for a, valda in turer.items():
            f = atg[a]
            if f['typ'] == 'ny' and valda:
                d_ = np.hypot(pkt.x - f['xy'][0], pkt.y - f['xy'][1]) <= C.TACKNING_M
                ny_inv = float(pkt.loc[d_ & (kl['idag'] == 0) & (k_ > 0), 'bef'].sum())
                nya[a] = {'avgangar': len(valda), 'ny_tackning_inv': round(ny_inv),
                          'pastigande_vardag': round(ny_inv * rate.get(f['linje'], rate['alla']), 2)}
        gen = [('V', 'Ö')] if k and 'VO' in k else []
        rs = resenarer(nat0, monster_scenario(mon0, atg, turer, t, gen), zoner) if turer else \
            {'resenarsminuter_vardag': 0.0, 'resor_langre_vardag': 0.0, 'resor_kortare_vardag': 0.0}
        v = {'ua': fid, 'driftform': k, 'ryms': bool(ok), 'robust': bool(rob),
             'fler_bussar': bool(nt['fordon'] > r['fordon']), 'omlopp': nt,
             'turer': len(turer.get(fid, [])),
             'turer_tot': (len(F.flygturer(t)) if k.startswith('Y') else len(berorda_turer(atg[fid], t))) if fid else 0,
             'solberget_indragen': 'sol' in turer,
             'skiftade_turer': len(skift), 'tackning_mariehamn': tack_mh, 'tackning_hela_omradet': tack_alla,
             'nya_hallplatser': nya, 'resenarer': rs}
        v['namn'] = namn(sid, v); v['kort'] = kort(sid, v)
        res[sid] = v
        pl = plan.drop(columns=['monster']).copy(); pl['scenario'] = sid
        planer.append(pl)
        print(f"{sid:8s} ryms={ok} robust={rob} varv={nt['varv_utan_reglering']} fordon={nt['fordon']} "
              f"omloppstid={nt['omloppstid_h']} km={nt['km']} turer={v['turer']}/{v['turer_tot']} skift={len(skift)} "
              f"inom400={tack_mh['inom_400m_andel']} ≥30={tack_mh['minst_30_avg_andel']} svag={tack_mh['svag_invanare']} res={rs}")
    # förändring mot i dag
    bas = res['idag']
    k0 = kl['idag']; bef = pkt.bef.to_numpy()
    for sid, v in res.items():
        k1 = kl[sid]; sm = lambda m: int(round(float(bef[mh & m].sum())))
        v['forandring_invanare_mariehamn'] = {
            'ny_tackning': sm((k0 == 0) & (k1 > 0)), 'lyft_till_minst_30': sm((k0 > 0) & (k0 < 3) & (k1 >= 3)),
            'battre_klass': sm(k1 > k0), 'samre_klass': sm(k1 < k0), 'forlorad_tackning': sm((k0 > 0) & (k1 == 0)),
            'samre_klass_kvar_tackning': sm((k1 < k0) & (k1 > 0))}
        a, b = v['tackning_mariehamn'], bas['tackning_mariehamn']
        inv = lambda d, i: d[KLASSER[i][2]]['invanare']
        v['forandring_mariehamn'] = {
            'inom_400m_inv': -(inv(a, 0) - inv(b, 0)),
            'minst_15_inv': sum(inv(a, i) for i in range(2, 5)) - sum(inv(b, i) for i in range(2, 5)),
            'minst_30_inv': sum(inv(a, i) for i in range(3, 5)) - sum(inv(b, i) for i in range(3, 5)),
            'svag_inv': a['svag_invanare'] - b['svag_invanare'],
            'otackt_inv': inv(a, 0) - inv(b, 0)}
        v['forandring_avgangar_mariehamn'] = avgangar_forandring(av[sid] - av['idag'], bef, mh)
        v['forandring_avgangar_hela_omradet'] = avgangar_forandring(av[sid] - av['idag'], bef, np.ones_like(mh, bool))
        v['forandring_omlopp'] = {k: round(v['omlopp'][k] - bas['omlopp'][k], 2)
                                  for k in ('fordon', 'omloppstid_h', 'korttid_h', 'km')}
    pd.concat(planer).to_csv(P / 'b4_systemeffekter_omlopp.csv', index=False)
    import tackningsytor as T                       # täckningsytor som vektorer (exakta 400 m-cirklar) för kartor/GIS
    f = P / 'b4_systemeffekter_ytor.gpkg'
    f.unlink(missing_ok=True)
    T.ytor(hpl_scen).to_file(f, layer='ytor', driver='GPKG')
    tk = pkt[['x', 'y', 'bef', 'ruta_id', 'mariehamn']].copy()
    for sid, k_ in kl.items():
        tk[f'klass_{sid}'] = k_
        tk[f'avg_{sid}'] = av[sid].round(0).astype(int)
    tk.round({'bef': 5}).to_csv(P / 'b4_systemeffekter_tackning.csv.gz', index=False)
    # avgångar per hållplats och scenario (för hållplatsernas förändring i procent)
    ids = sorted(set().union(*[set(h.index) for h in hpl_scen.values()]))
    hp = pd.DataFrame(index=pd.Index(ids, name='stop_id'))
    for sid, h in hpl_scen.items():
        hp[f'avg_{sid}'] = h.avgangar.reindex(ids).fillna(0).astype(int)
        for k in ('x', 'y', 'namn', 'linjer'):
            if k not in hp:
                hp[k] = h[k].reindex(ids)
            else:
                hp[k] = hp[k].fillna(h[k].reindex(ids))
    hp.to_csv(P / 'b4_systemeffekter_hallplatser.csv')
    with open(P / 'b4_systemeffekter.json', 'w', encoding='utf-8') as fh:
        json.dump(res, fh, ensure_ascii=False, indent=1, default=float)
    return res


# ====================================================================== figurer
def sv(x, d=1):
    return f'{x:.{d}f}'.replace('.', ',').replace('-', '−')


IDS = ['1a', '1a_ryms', '1b', '2', '3', '4', '4_ryms', '4_Y', '5']


def fig_systemeffekter(res):
    mat = [('ny_tackning', 'Får hållplats inom 400 m', BATTRE, 1),
           ('lyft_till_minst_30', 'Får minst 30 avgångar per vardag', '#1c5cab', 1),
           ('forlorad_tackning', 'Förlorar hållplats inom 400 m', SAMRE, -1),
           ('samre_klass_kvar_tackning', 'Färre avgångar, har kvar hållplats', '#f28e2b', -1)]
    fig, ax = plt.subplots(figsize=(11.0, 6.6))
    y = np.arange(len(IDS)); hgt = 0.19
    for j, (k, lbl, f, tecken) in enumerate(mat):
        v = [tecken * res[i]['forandring_invanare_mariehamn'][k] for i in IDS]
        ax.barh(y + (j - 1.5) * hgt, v, height=hgt, color=f, label=lbl)
        for yy, vv in zip(y, v):
            if vv:
                ax.text(vv + (3 if vv > 0 else -3), yy + (j - 1.5) * hgt, f'{vv:+d}'.replace('-', '−'), va='center',
                        ha='left' if vv > 0 else 'right', fontsize=6.6, color=K.TEXT)
    ax.axvline(0, color='#52514e', lw=0.8)
    ax.set_yticks(y); ax.set_yticklabels([res[i]['kort'] for i in IDS], fontsize=7.6); ax.invert_yaxis()
    ax.set_xlabel('Invånare i Mariehamn', fontsize=8)
    ax.set_xlim(-80, 230); ax.tick_params(labelsize=7.5); ax.grid(axis='x', color='#e6e4de', lw=0.6); ax.set_axisbelow(True)
    for s_ in ['top', 'right']:
        ax.spines[s_].set_visible(False)
    ax.legend(loc='lower right', ncol=2, fontsize=7.3, frameon=True, facecolor='white', edgecolor='#e0ded7')
    ax.set_title('Invånare med bättre och sämre tillgänglighet än i dag')
    ut = C.KARTOR / 'b4_13_systemeffekter.png'
    K.fullnamn_fig(fig); fig.savefig(ut, dpi=200, bbox_inches='tight', pad_inches=0.08); plt.close(fig)
    return ut


def rita_ua(ax, fid):
    """UA:ts nya/ändrade körvägar och hållplatser (b4_ua.gpkg) ovanpå kartan."""
    import geopandas as gpd
    g = gpd.read_file(P / 'b4_ua.gpkg', layer='ua')
    g = g[g.ua == fid]
    for r in g[g.geom_type.isin(['LineString', 'MultiLineString'])].itertuples():
        f = C.FARG_LINJE.get(r.linje, '#1f1f1e')
        stil = dict(color='#3d3d3a', lw=2.4, ls=(0, (1, 1.4))) if r.objekt == 'körväg utgår' else \
            dict(color=f, lw=2.4, ls=(0, (3, 2)) if 'planerad' in r.objekt else '-')
        for d in K.sammanfoga([np.asarray(g_.coords) for g_ in getattr(r.geometry, 'geoms', [r.geometry])]):
            ax.plot(d[:, 0], d[:, 1], zorder=6, solid_capstyle='round', solid_joinstyle='round',
                    path_effects=[K.pe.Stroke(linewidth=4.2, foreground='white'), K.pe.Normal()], **stil)
    for r in g[g.geom_type == 'Point'].itertuples():
        utgar = 'utgår' in r.objekt or 'dras in' in r.objekt
        if 'byter linje' in r.objekt:                  # UA 5: hållplatsen trafikeras av en annan linje
            ax.scatter([r.geometry.x], [r.geometry.y], s=110, marker='o', color=C.FARG_LINJE.get(r.linje, '#1c5cab'),
                       edgecolor='white', lw=1.0, zorder=8)
            continue
        ax.scatter([r.geometry.x], [r.geometry.y], s=90 if utgar else 190, marker='X' if utgar else '*',
                   color=SAMRE if utgar else '#1c5cab', edgecolor='white', lw=0.8, zorder=8)


FARG_VO = C.FARG_LINJE['V']
KLASSFARG = ['#cfcbc2', '#c6dbf5', '#7fb0ec', '#2a78d6', '#0d366b']


@lru_cache(maxsize=1)
def ytor_alla():
    import geopandas as gpd
    return gpd.read_file(P / 'b4_systemeffekter_ytor.gpkg', layer='ytor')


def rita_klasser(ax, sid, skala=1.0):
    """Turtäthetsklass inom 400 m för ett scenario – exakta 400 m-cirklar (tackningsytor.py)."""
    import tackningsytor as T
    y = ytor_alla().dissolve(by=['ruta_id', f'klass_{sid}'], as_index=False)
    rgba = np.array([to_rgba(KLASSFARG[int(k)]) for k in y[f'klass_{sid}']])
    rgba[:, 3] = T.tathet_alfa(y.ruta_id, 0.35, 0.65) * skala
    y.plot(ax=ax, color=rgba, linewidth=0, zorder=1)


def rita_forandring(ax, sid, fyll=0.75, kant=0.0, zorder=2):
    """Ytor där klassen är bättre (grön) respektive sämre (röd) än i dag."""
    import tackningsytor as T
    f = T.forandring(ytor_alla(), sid)
    for r in f.itertuples():
        c = BATTRE if r.forandring == 'Bättre' else SAMRE
        gpd_ = f[f.forandring == r.forandring]
        gpd_.plot(ax=ax, facecolor=to_rgba(c, fyll), edgecolor=c if kant else 'none', linewidth=kant, zorder=zorder)


def v_flyg():
    """Linje V med omvägen via flygplatsen: [(N,2)-arrayer]."""
    import s01_vagdragning as V
    sg = V.segmentgeometri(); fg = V.uageometri(); hxy = V.alla_xy()[0]; mon = V.monster_per_linje()
    seg = lambda a, b: sg.get((a, b), np.array([hxy[a], hxy[b]]))
    kedja = lambda stopp: [seg(a, b) for a, b in zip(stopp[:-1], stopp[1:])]
    vm = list(mon['V'][0][0])
    po, ka = F.HPL['Posten'], F.HPL['Källarvägen']
    ip = vm.index(po)
    return kedja(vm[:ip + 1]) + [fg[(po, 'FLYGPLATSEN')]['xy'], fg[('FLYGPLATSEN', ka)]['xy']] + kedja(vm[ip + 1:])


def fig_ua4_karta(res):
    """UA 4 – huvudalternativet: linje V via flygplatsen på flygturerna."""
    import geopandas as gpd
    uts = (104900, 111700, 6682000, 6689300)
    fig, ax = plt.subplots(figsize=(10.2, 10.6))
    K.ny_karta(uts, ax=ax, titel='UA 4 – Linje Västra via flygplatsen')
    rita_forandring(ax, '4_Y', fyll=0.6, kant=1.0)
    D.befolkning().boundary.plot(ax=ax, color='#b9b4a8', linewidth=0.35, alpha=0.8, zorder=1.5)
    K.rita_linjer(ax, lw=1.3, alpha=0.35, zorder=3, etikett=False)
    for xy_ in K.sammanfoga(v_flyg()):
        ax.plot(xy_[:, 0], xy_[:, 1], color=FARG_VO, lw=3.0, zorder=5, solid_capstyle='round', solid_joinstyle='round',
                path_effects=[K.pe.Stroke(linewidth=4.8, foreground='white'), K.pe.Normal()])
    g = gpd.read_file(P / 'b4_ua.gpkg', layer='ua'); g = g[g.ua == '4']
    fl = g[g.objekt == 'ny hållplats'].geometry.iloc[0]
    ax.scatter([fl.x], [fl.y], s=260, marker='*', color='#1c5cab', edgecolor='white', lw=0.8, zorder=8)
    hinder = K.punkt_hinder(ax, [fl.x], [fl.y], px=12)
    K.placera_etiketter(ax, [('Flygplatsen', (fl.x, fl.y), 90)], fontsize=7, fet=True, undvik=hinder)
    hnd = [Line2D([], [], color=FARG_VO, lw=3, label='Västra (flygturerna)'),
           Line2D([], [], color='#9a978f', lw=1.5, label='Övriga stadslinjer'),
           Line2D([], [], marker='*', ls='', color='#1c5cab', markersize=12, label='Ny hållplats'),
           Patch(facecolor=to_rgba(BATTRE, 0.75), label='Bättre turtäthetsklass än i dag')]
    lg = K.teckenforklaring(ax, hnd, loc='lower left')
    lg.set_bbox_to_anchor((1.02, 0.0), transform=ax.transAxes)
    K.ram(ax)
    return K.spara(fig, 'b4_10_ua4_karta.png')


def fig_tackning_fore_efter(res):
    """Turtäthet inom 400 m före och efter, inzoomat per UA (rader) – förbättrade/försämrade celler markerade."""
    farg = KLASSFARG
    n1, ny = res['1b']['turer'], res['4_Y']['turer']
    kl = lambda n: next(nm for lo, hi, nm in KLASSER if lo <= n <= hi)
    rader = [('1b', 'UA 1a och 1b', (104650, 107050, 6682750, 6685150),
              f"UA 1b: {n1} avgångar ({kl(n1).lower()});\nUA 1a: {res['1a_ryms']['turer']}."),
             ('2', 'UA 2', (109250, 111650, 6682050, 6684450), ''),
             ('3', 'UA 3', (106950, 109350, 6685150, 6687550), ''),
             ('4_Y', 'UA 4', (105500, 107900, 6685100, 6687500),
              f"Flygturerna: {ny} avgångar vid flygplatsen."),
             ('5', 'UA 5', (106350, 108750, 6683300, 6685700),
              f"Cedersvägen och Klintvägen: {res['5']['turer']} V-turer i\nstället för 22 N-turer; N stannar vid "
              f"Västra macken.")]
    fig, axs = plt.subplots(len(rader), 2, figsize=(11.6, 5.4 * len(rader)))
    for (sid, rub, uts, fot), (a0, a1) in zip(rader, axs):
        for ax, s_, t_ in [(a0, 'idag', f'{rub} – i dag'), (a1, sid, f'{rub} – efter')]:
            K.ny_karta(uts, ax=ax, titel=t_)
            rita_klasser(ax, s_)
            if s_ != 'idag':
                rita_forandring(ax, s_, fyll=0.25, kant=1.4, zorder=3)
            D.befolkning().boundary.plot(ax=ax, color='white', linewidth=0.35, alpha=0.8, zorder=2)
            ax.set_xlim(uts[0], uts[1]); ax.set_ylim(uts[2], uts[3]); ax.set_xlabel(''); ax.set_ylabel('')
            K.rita_linjer(ax, lw=1.6, alpha=0.9, zorder=4, etikett=False)
            if s_ != 'idag':
                rita_ua(ax, sid.split('_')[0])
            K.ram(ax)
    hnd = [Patch(facecolor=f, label=n) for f, (_, _, n) in zip(farg, KLASSER)]
    hnd += [Patch(facecolor='none', edgecolor=BATTRE, lw=1.2, label='Bättre klass än i dag'),
            Patch(facecolor='none', edgecolor=SAMRE, lw=1.2, label='Sämre klass än i dag'),
            Line2D([], [], marker='*', ls='', color='#1c5cab', markersize=11, label='Ny hållplats'),
            Line2D([], [], marker='X', ls='', color=SAMRE, markersize=8, label='Hållplats utgår för linjen'),
            Line2D([], [], marker='o', ls='', color=C.FARG_LINJE['V'], markersize=8, label='Hållplats byter linje N → V'),
            Line2D([], [], color='#7a776f', lw=2, label='Ny körväg (linjens färg)'),
            Line2D([], [], color='#7a776f', lw=2, ls=(0, (3, 2)), label='Planerad väg'),
            Line2D([], [], color='#3d3d3a', lw=2, ls=(0, (1, 1.4)), label='Körväg som utgår')]
    hnd += [Line2D([], [], color=C.FARG_LINJE[l], lw=2, label=C.NAMN_LINJE[l]) for l in C.STADSLINJER]
    fig.legend(handles=hnd, loc='lower center', ncol=6, fontsize=7.2, frameon=False, bbox_to_anchor=(0.5, -0.012))
    fig.suptitle('Avgångar per vardag inom 400 m – före och efter', x=0.01, ha='left')
    fig.tight_layout(rect=(0, 0.035, 1, 0.985))
    ut = C.KARTOR / 'b4_14_tackning_fore_efter.png'
    K.fullnamn_fig(fig); fig.savefig(ut, dpi=200, bbox_inches='tight', pad_inches=0.08); plt.close(fig)
    return ut


DELTA_KLASSER = [(-999, -19.5, '20 eller fler färre', '#a50f15'), (-19.5, -9.5, '10–19 färre', '#de2d26'),
                 (-9.5, -0.5, '1–9 färre', '#fc9272'), (0.5, 9.5, '1–9 fler', '#a1d99b'),
                 (9.5, 19.5, '10–19 fler', '#41ab5d'), (19.5, 999, '20 eller fler fler', '#006d2c')]


def delta_farg(d):
    return next(f for lo, hi, _, f in DELTA_KLASSER if lo < d <= hi or (lo == -999 and d <= hi))


def rita_delta(ax, sid, zorder=2):
    """Ytor där antalet avgångar per vardag inom 400 m ändras (grönt fler, rött färre); opaciteten följer
    befolkningstätheten i rutan."""
    import tackningsytor as T
    y = ytor_alla()
    d = (y[f'avg_{sid}'] - y.avg_idag).round().astype(int)
    y = y.loc[d != 0].assign(delta=d[d != 0].to_numpy())
    if y.empty:
        return
    y = y.dissolve(by=['ruta_id', 'delta'], as_index=False)
    rgba = np.array([to_rgba(delta_farg(v)) for v in y.delta])
    rgba[:, 3] = T.tathet_alfa(y.ruta_id, 0.55, 0.45)
    y.plot(ax=ax, color=rgba, edgecolor=[delta_farg(v) for v in y.delta], linewidth=0.8, zorder=zorder)


HPL_KLASSER = [('Utgår (−100 %)', '#d7191c'), ('−99 till −50 %', '#f46d43'), ('−49 till −1 %', '#fdae61'),
               ('0 %', '#ffffbf'), ('1 till 49 %', '#d9ef8b'), ('50 till 99 %', '#91cf60'),
               ('+100 % eller mer / ny hållplats', '#1a9850')]


def hpl_klass(a0, a1):
    if a0 == 0:
        return 6
    p_ = 100.0 * (a1 - a0) / a0
    return 0 if a1 == 0 else 1 if p_ <= -50 else 2 if p_ < 0 else 3 if p_ == 0 else 4 if p_ < 50 else 5 if p_ < 100 else 6


@lru_cache(maxsize=1)
def tackning_punkter():
    return pd.read_csv(P / 'b4_systemeffekter_tackning.csv.gz')


def rita_effekt(ax, sid, L=30.0, zorder=2):
    """Effekt = förändrat antal avgångar inom 400 m × befolkning, utjämnad yta (grönt vinnare, rött förlorare);
    opaciteten ökar med effektens storlek."""
    import tackningsytor as T
    from matplotlib import cm
    gx, gy, E = T.effektyta(tackning_punkter(), sid)
    c = plt.get_cmap('RdYlGn')(np.clip(0.5 + E / (2 * L), 0, 1))
    c[..., 3] = np.clip(np.abs(E) / 6.0, 0, 1) * 0.85
    h = T.EFFEKT_CELL / 2
    ax.imshow(c, origin='lower', extent=(gx[0] - h, gx[-1] + h, gy[0] - h, gy[-1] + h), interpolation='bilinear',
              zorder=zorder)


def rita_hpl_frekvens(ax, sid, zorder=7):
    """Hållplatser färgade efter förändrat antal avgångar per vardag (%)."""
    hp = pd.read_csv(P / 'b4_systemeffekter_hallplatser.csv')
    d = hp[(hp[f'avg_{sid}'] > 0) | (hp.avg_idag > 0)]
    k = np.array([hpl_klass(a0, a1) for a0, a1 in zip(d.avg_idag, d[f'avg_{sid}'])])
    for kk in sorted(set(k), key=lambda v: v == 3, reverse=True):
        m = k == kk
        ax.scatter(d.x[m], d.y[m], s=34 if kk != 3 else 22, color=HPL_KLASSER[kk][1], edgecolor='white' if kk != 3 else '#8a877e',
                   linewidth=0.8, zorder=zorder + (kk != 3))


def fig_avgangar_forandring(res):
    """Fler och färre avgångar per vardag inom 400 m per UA (huvudalternativen och Solberget indraget),
    viktat med befolkningen, och en sammanställning av invånare som får fler respektive färre avgångar."""
    rader = [('1a_ryms', 'UA 1a', '1a', (104650, 107050, 6682750, 6685150)),
             ('1b', 'UA 1b', '1b', (104650, 107050, 6682750, 6685150)),
             ('2', 'UA 2', '2', (109250, 111650, 6682050, 6684450)),
             ('3', 'UA 3', '3', (106950, 109350, 6685150, 6687550)),
             ('4_Y', 'UA 4', '4', (105500, 107900, 6685100, 6687500)),
             ('5', 'UA 5', '5', (106350, 108750, 6683300, 6685700))]
    import s01_vagdragning as V
    hxy = V.alla_xy()[0]
    yt = ytor_alla()

    def utsnitt(sid, halv=1200, farre=False):
        """2,4 × 2,4 km centrerat på ytorna där antalet avgångar ändras (farre: bara där de blir färre)."""
        d = (yt[f'avg_{sid}'] - yt.avg_idag).round()
        d = d < 0 if farre else d != 0
        x0, y0, x1, y1 = yt.loc[d].total_bounds
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        return (cx - halv, cx + halv, cy - halv, cy + halv)
    fig = plt.figure(figsize=(13.2, 13.6))
    gs = fig.add_gridspec(3, 3, wspace=0.06, hspace=0.14, left=0.01, right=0.99, top=0.94, bottom=0.08,
                          height_ratios=[1, 1, 0.62])
    for n_, (sid, rub, fid, uts) in enumerate(rader):
        uts = uts or utsnitt(sid, farre=(fid == 'sol'))
        ax = fig.add_subplot(gs[n_ // 3, n_ % 3])
        K.ny_karta(uts, ax=ax, titel=rub)
        D.befolkning().boundary.plot(ax=ax, color='#b9b4a8', linewidth=0.4, alpha=0.8, zorder=1)
        rita_effekt(ax, sid)
        ax.set_xlim(uts[0], uts[1]); ax.set_ylim(uts[2], uts[3]); ax.set_xlabel(''); ax.set_ylabel('')
        K.rita_linjer(ax, lw=1.4, alpha=0.85, zorder=4, etikett=False)
        rita_hpl_frekvens(ax, sid)
        if fid == 'sol':
            rita_ua(ax, '4')
            xs, ys = hxy[F.HPL['Solberget']]
            ax.plot([xs], [ys], marker='X', ls='', color=SAMRE, markersize=10, markeredgecolor='white', zorder=8)
            ax.annotate('Solberget', (xs, ys), xytext=(7, 6), textcoords='offset points', fontsize=7.2, color=K.TEXT,
                        path_effects=K.HALO, zorder=9)
        else:
            rita_ua(ax, fid)
        K.skalstock(ax, loc=(0.05, 0.04))
    # sammanställning: invånare som får fler (grönt) respektive färre (rött) avgångar
    ax = fig.add_subplot(gs[2, 1:])
    sc = [('1a_ryms', 'UA 1a ★'), ('1b', 'UA 1b ★'), ('2', 'UA 2 ★'), ('3', 'UA 3 ★'), ('4_Y', 'UA 4 ★'),
          ('5', 'UA 5 ★'), ('5_N', 'UA 5 bara N rakt på')]
    y_ = np.arange(len(sc))[::-1]
    for yy, (sid, lab) in zip(y_, sc):
        f = res[sid]['forandring_avgangar_mariehamn']
        ax.barh(yy, f['inv_fler'], color=BATTRE, height=0.6)
        ax.barh(yy, -f['inv_farre'], color=SAMRE, height=0.6)
        if f['inv_fler']:
            ax.text(f['inv_fler'] + 4, yy, f"{f['inv_fler']}", va='center', fontsize=7.0, color=K.TEXT)
        if f['inv_farre']:
            ax.text(-f['inv_farre'] - 4, yy, f"{f['inv_farre']}", va='center', ha='right', fontsize=7.0, color=K.TEXT)
    ax.set_yticks(y_); ax.set_yticklabels([l for _, l in sc], fontsize=7.6)
    ax.axvline(0, color='#52514e', lw=0.8)
    m = max(max(res[s_]['forandring_avgangar_mariehamn']['inv_fler'] for s_, _ in sc), 1)
    ax.set_xlim(-0.75 * m, 1.35 * m)
    ax.set_xlabel('Invånare i Mariehamn', fontsize=7.4)
    ax.tick_params(axis='x', labelsize=7)
    for s_ in ['top', 'right']:
        ax.spines[s_].set_visible(False)
    ax.set_title('Invånare med färre och fler avgångar')
    from matplotlib import cm
    rg = plt.get_cmap('RdYlGn')
    hnd = [Patch(facecolor=rg(v), alpha=0.85, label=l) for v, l in
           [(0.0, 'Färre avgångar'), (1.0, 'Fler avgångar')]]
    hnd += [Line2D([], [], marker='o', ls='', color=f, markeredgecolor='white' if i != 3 else '#8a877e',
                   markersize=7, label=f'Hållplats: {l}') for i, (l, f) in enumerate(HPL_KLASSER)]
    hnd += [Line2D([], [], marker='*', ls='', color='#1c5cab', markersize=11, label='Ny hållplats'),
            Line2D([], [], marker='X', ls='', color=SAMRE, markersize=8, label='Hållplats utgår för linjen'),
            Line2D([], [], marker='o', ls='', color=C.FARG_LINJE['V'], markersize=8, label='Hållplats byter linje N → V')]
    fig.legend(handles=hnd, loc='lower center', ncol=4, fontsize=7.2, frameon=False, bbox_to_anchor=(0.5, -0.01))
    fig.suptitle('Fler och färre avgångar inom 400 m', x=0.01, ha='left')
    ut = C.KARTOR / 'b4_16_avgangar_forandring.png'
    K.fullnamn_fig(fig); fig.savefig(ut, dpi=200, bbox_inches='tight', pad_inches=0.08); plt.close(fig)
    return ut


def main():
    for f in ['b4_10_systemeffekter.png', 'b4_11_tackning_fore_efter.png', 'b4_13_flygplatsen_vo.png',   # utgångna
              'b4_10_flygplatsen_karta.png', 'b4_9_sammanslagning_vo.png', 'b4_11_flygplatsen_vo.png',
              'b4_15_ua4_kanslighet.png']:
        (C.KARTOR / f).unlink(missing_ok=True)
    res = berakna()
    for f in (fig_ua4_karta, fig_systemeffekter, fig_tackning_fore_efter, fig_avgangar_forandring):
        print(f(res))


if __name__ == '__main__':
    main()
