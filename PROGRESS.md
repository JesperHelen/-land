# Linjenätsutredning Mariehamn – arbetslogg

Bocka av varje steg när det är klart och committat. Nästa körning fortsätter vid första obockade steget.

## Fas A – analys och datagranskning
- [x] **A0 Förberedelser** – mappstruktur (`src/`, `data/processed/`, `output/kartor/`, `rapport/`), gemensam
      konfiguration (`src/config.py`), kustlinje/landmask ur GSHHG (`src/s00_kustlinje.py` → `data/processed/kontext_land.gpkg`).
- [x] **A1 Granskning och korrigering av OD-matrisen** (grund för B4–B5)
      `src/a1_od_granskning.py`, `src/a1_kartor.py` → `data/processed/a1_*`, `output/kartor/a1_*.png`,
      `rapport/A1_datagranskning_od.md`. Resultat: felregistrering vid ändhållplatsen (stadslinjer registrerar
      centrum-påstigning på föregående turs sista hpl); 21 % FM / 15 % EM av centrums påstigning felregistrerad
      (intervall 10–21 %); linje Ö saknades (filter 'E'); gångpar 2 %. Andel resor till/från centrum 79 % → 63 %.
      **Korrigerad matris: `data/processed/a1_od_{FM,EM}_korrigerad.csv` – använd i B4–B5.**
- [x] **A2 Täckningsgrad med turtäthet**
      `src/a2_tackning.py`, `src/a2_kartor.py` → `data/processed/a2_*`, `output/kartor/a2_*.png`,
      `rapport/A2_tackning_turtathet.md`. Mariehamn: 84 % inom 400 m men bara 56 % med ≥ 30 avg/vardag;
      svag faktisk tillgänglighet (hpl nära, ≤ 29 avg) 28 % ≈ 4 150 inv.; otäckt 16 % ≈ 2 430 inv.
      Delpunkter 50 m med klass i `a2_delpunkter.csv.gz` – används i A3.
- [x] **A3 Förslag på nya hållplatslägen och överflödiga hållplatser**
      `src/a3_hallplatser.py`, `src/a3_kartor.py` → `data/processed/a3_*`, `output/kartor/a3_*.png`,
      `rapport/A3_hallplatslagen.md`. 5 nya lägen längs dagens linjer (N1–N5: +136 inv. täckning, 95 lyfts ur svag);
      9 områden (≈ 1 130 inv.) kräver ändrad linjesträckning → indata B4 (`a3_behov_ny_linjestrackning.csv`);
      6 kandidater för indragning (5 på S, 1 på V), 13 bör prövas.
- [x] ⏸ **STOPP – Fas A klar. Invänta beställarens granskning innan Fas B påbörjas** (Fas A klar 2026-10-13)

## Fas B – utredningsalternativ (UA), kalkyl och rapport (efter godkännande)
Beställarens granskning 2026-10-14: börja med individuella effekter av (1) linje till ny hållplats i Möckelö
Strand – dagens gatunät (restid 3 min) och med Norrgårdsvägen förlängd till Hamnskärsvägen (1 min), (2) N2 på
linje Ö, (3) linje N via Bo-Bil i stället för Vikingagränd. Analysera sammanslagning av linjer (längre linjer
utan fler bussar) och lägg till i todo. Visualisera omloppen före och efter.

- [ ] **B4 Justering av linjenätet** – `rapport/B4_linjenat.md`
  - [x] **B4.1 Dagens omlopp** – `src/b4_omlopp.py` → `data/processed/b4_omlopp_idag.csv`, `b4_omlopp_nyckeltal.json`,
        `output/kartor/b4_1_omlopp_idag.png`. Härledda ur GTFS (min antal fordon, kortast omloppstid): 5 bussar,
        93 turer, körtid 42,5 h, omloppstid 61,4 h. Minsta vändtid 1 min (med 2 min krävs 6 bussar). Vändtid i
        centrum: N 4, S 7, V 3, Ö 7 (1–2 efter skolturer), J 1–19 min. Verifieringsregel: samma antal fordon,
        omloppstid +≤ 10 min/dag, avgångstider (pulsen) oförändrade, vändtid ≥ 1 min (genomgående ≥ 0,5 min).
  - [x] **B4.2 Enskilda UA** – `src/b4_natverk.py` (restidsnät + OD-utläggning, = A1), `src/b4_ua.py`,
        `src/b4_kartor.py` → `b4_ua.json`, `b4_omlopp_scenarier.csv`, `b4_tackning_ua.csv.gz`,
        `b4_ua.gpkg`, figurer `b4_2`–`b4_7`. Resultat: 1a +6,5 min/tur ryms ej (6 bussar; 8/20 turer ryms);
        1b +2,5 min/tur ryms med genomgående V/Ö (alla 20 turer, 5 bussar), +179 inv.; 2 N2 +0,5 min ryms på 19/20
        (08:20-skolturen), +55 inv.; 3 Bo-Bil −0,4 min ryms, 44 inv. lyfts ur svag, 23 inv. förlorar (Vikingagränd).
  - [x] **B4.3 Sammanslagning av linjer (screening)** – `src/b4_sammanslagning.py` → `b4_sammanslagning_*.csv/json`,
        `output/kartor/b4_8_sammanslagning.png`. Genomgående linje ger +2,5 min/tur (reglering en gång per varv):
        utrymme N 3,5 / S 6,5 / V 2,5 / Ö 6,5 min (pulsen kvar). Räcker för Möckelö Strand (V), Solberget och
        Solberget södra (Ö); inte för Lillåkersvägen, Örtvägen, Österkalmare (N) → kräver större omläggning.
  - [x] **B4.4 Utredningsalternativ (UA) var för sig** (beställaren 2026-10-14: utred individuella UA, kalla dem
        "UA – titel"; 1b tar den befintliga vägen upp, 2 min, + förlängningen 1 min). `src/b4_systemeffekter.py` → `b4_systemeffekter.json`, `_omlopp.csv`, `_tackning.csv.gz`, figurer `b4_9`, `b4_11`,
        `b4_13`, `b4_14`. **1a** = Norrgårdsvägen → befintlig väg → ny hpl och tillbaka: +4,5 min/tur (2+0,5+2),
        2,7 km; dagens tidtabell 9/20 turer, alla turer 6 bussar. **1b** = slinga Möckelö Strand → förlängning (1) →
        ny hpl (0,5) → befintlig väg (2) → Norrgårdsvägen, minus tidtabellens 1 min: +2,5 min/tur, 1,6 km; 20/20
        (8 varv), robust 15/20; känslighet +3,5: 10/20 (V/Ö 19/20).
  - [x] **B4.4b Sammanslagning V/Ö – Möckelö "redan nu"** – `b4_omlopp.genomgaende_ryms` (bussen fortsätter V → Ö
        efter 0,5 min, Ö får avgå ≤ 2 min efter pulsen, MAX_SKIFT_PARTNER): **1a ryms på 17/20 turer med 5 bussar**
        (robust 16/20), 14 Ö-turer +2 min. Ej 07:50, 08:20, 14:40 (Ö-skolturer). Figur b4_9 (tidsbudget per varv).
        Fig 4.8 har nivån "partnern ≤ 2 min efter pulsen" (Möckelö 4,5, Örtvägen 4,4, Dalkullavägen 4,4 ryms).
  - [x] **B4.4c UA 4 – linje V till flygplatsen** (beställaren 2026-10-14, med skiss och Finavias avgångar
        07:15, 11:00, 17:10). Körväg Posten → terminal (slinga) → Norra Svibyvägen digitaliserad ur skissen
        (`s01_vagdragning.SKISS_*`, FLYGPLATSEN), +1,38 km → +4,0 min/tur (25 km/h + 0,5). Dagens tidtabell 10/20,
        alla turer 6 bussar; V/Ö sammanslagna 19/20 (robust 17); + **Solberget indragen** (Ö 1,6–2,5 min kortare,
        `b4_ua.solberget_delta`) 20/20 (robust 18); **Y** = 8 flygturer (till flyget 2 h–30 min före avgång,
        från flyget 10–40 min efter antagen ankomst 10:25/16:35): 8/8 med V/Ö, lika robust med Solberget indragen.
        Känslighet 5 min → 8/20. Solberget indragen: 42 inv. förlorar hpl inom 400 m, ≈ 1,9 påstigande/vardag.
        Figurer b4_10–b4_12. **Ankomsttider antagna – hämta verkliga.**
  - [ ] **B4.5 Todo – sammanslagning:** pröva genomgående **N/S** + Bo-Bil; använd N:s 3,5 min (ev. + indragna
        hållplatser på S) mot Örtvägen/Lillåkersvägen. Pröva även varianter utan puls (N/S 7,5 min, S/Ö 10,5 min).
  - [ ] **B4.6 Todo – nordost:** omläggning av N och Ö norr/nordost (Lillåkersvägen, Örtvägen, Solberget, Österkalmare).
  - [ ] **B4.7 Tre samlade utredningsalternativ** verifierade mot omloppen med körtidspåverkan per UA.
  - [x] Stäm av härledda omlopp mot operatörens omloppsplaner – operatörens omlopp används sedan 2026-11-02.
  - [ ] Körtider för nya delsträckor (OSRM eller provkörning).
- [x] **B5 Grov ekonomisk kalkyl (överslag)** – `src/b5_kalkyl.py` → `b5_kalkyl.json/csv`, `output/kartor/b5_1_kalkyl.png`,
      `rapport/B5_kalkyl.md`. Enhetskostnader (Trivector 2023, omräknade): 60 k€/fordon·år, 50 €/fordonstimme,
      0,9 €/km (låg/hög ±), 250 vardagar/år. Per UA: 1a alla turer +216 k€/år; 1a dagens tidtabell +8 k€;
      1a V/Ö +12 k€; 1b +8 k€; 2 ±0; 3 −2 k€; 4 alla +209 k€; 4 V/Ö +7 k€; 4Y +2 k€. Break-even Norrgårdsvägen
      mot 1a med extra buss 2,4–3,5 M€; mot 1a med V/Ö bara ≈ 4 k€/år (0,06 M€).
- [x] **PM utredningsalternativ (delleverans)** – `rapport/PM_utredningsalternativ.md` + `.docx` (`src/pm_export.py`, kräver
      pypandoc_binary). QGIS: `oppna_i_qgis.py` bygger grupper per UA (filter) och sparar `linjenatsutredning.qgz`;
      nya lager `b4_ua_linjer`, `b4_tackning_scenarier`, `b4_nyckeltal_scenarier`.
- [x] **Omlopp enligt förarnas norm** (beställaren 2026-10-14: förarna byter alltid linje, Syd ↔ Norr och
      Öst ↔ Väst). `b4_omlopp.py`: NORMPAR (S↔N, Ö↔V), samma linje undviks (ej J), byte inom paret ≥ 0,5 min,
      robusthet = varv utan ≥ 3 min reglering (i dag 1). Resultat: 1b ryms 20/20 (8 varv) – robust 15/20
      (ej V 07:50, 08:50, 13:40, 14:40, 15:40); N2 20/20.
      "Sammanslagning" = reglering vid bytet till partnerlinjen (bussarna växlar redan V↔Ö, S↔N).
- [ ] **OSRM-vägdragning** – förberett: `s01_vagdragning.py` ruttar även utredningsalternativens nya delsträckor
      (FORSLAG_SEGMENT, NY_MOCKELO) och `forslagsgeometri()` används i kartor/GIS; OSRM-körtider redovisas i
      `b4_ua.json` (osrm_kontroll_nya_delstrackor). Blockerat i molnmiljön (router.project-osrm.org nekas) –
      tillåt domänen i miljöns nätverksinställningar eller kör `python src/kor_alla.py` lokalt.
      **QGIS-skript** `output/gis/rutta_med_osrm.py` (beställarens önskemål 2026-10-14): ruttar `00_segment` med OSRM
      inifrån QGIS och uppdaterar `00_stadslinjer`, `00_stadslinjer_forskjutna` (spåranalysen portad till ren
      Python, identisk med s01), `b4_ua_linjer`, `b4_ua_korvagar` (delar matchas på hållplatsernas
      koordinater; planerad väg 1b skyddas via fältet `planerad_del`). Tillbaka till analyskedjan:
      `python src/s01_vagdragning.py --fran-gis`. **Via-punkter ("gömda stopp")**: lager `00_viapunkter` +
      `VIA_PUNKTER` i s01 (Lönnhagsvägen – Norrgårdsvägen kör vägen söder om huvudvägen, beställaren 2026-10-14);
      OSRM anropas med via + continue_straight, gäller även motsatt riktning. **Testat i QGIS 3.34 (headless,
      PyQGIS via apt, /usr/bin/python3.12)**: laddaren (0 fel, alla lager har objekt, exklusiv systemeffektgrupp,
      startvy Mariehamn) och rutta-skriptet med mock-OSRM (via-segment ruttas om, planerad del skyddas).
- [x] **UA-benämning och huvudalternativ** (beställaren 2026-10-15: kalla alternativen "UA – titel", inga
      sammanställningar ännu; en karta per UA med det mest realistiska alternativet, rapporten tar med alla).
      `src/b4_forslag.py` → `src/b4_ua.py` (`alternativ()`, `TITEL`, huvudalternativ `huvud`), utdata `b4_ua.*`,
      GIS-lager `b4_ua_hallplatser/_korvagar/_linjer` (fält `ua`), PM → `rapport/PM_utredningsalternativ.md`.
      Huvudalternativ (före kravet nedan): UA 1a V/Ö (17/20), UA 1b alla, UA 2, UA 3, UA 4 V/Ö + Solberget (20/20).
      Uteslutna: UA 1a och UA 4 med alla turer i dagens tidtabell (6 bussar). Linjerna i UA 1a, 1b och 4 visas
      som genomgående linje V–Ö (karta `b4_10_ua4_karta.png`, QGIS). Övriga driftformer i QGIS-gruppen
      "Övriga alternativ" och i rapportens tabeller.
- [x] **QGIS-visualiseringen felsökt** (beställaren: resultaten saknas/osynliga): (1) `b4_tackning_forandring`
      hade tomma geometrier – indexfel (shapely.box på pandas-serie + mask) i gis_export; rättat och export
      kontrollerar nu att inga lager har tomma geometrier. (2) GeoPackage levereras i journalläge DELETE (inte WAL).
      (3) Systemeffekter för alla scenarier, exklusiv grupp, förändringslager i varje UAsgrupp.
      (4) `linjenatsutredning.qgz` levereras färdig (relativa sökvägar).
- [x] **Täckningsytor som runda cirklar** (beställaren: "pixelcirklar"): `src/tackningsytor.py` ritar ytorna med
      exakta 400 m-cirklar runt hållplatserna, uppdelade per befolkningsruta (i stället för 50 m-rutor). Används i
      alla kartor (a2_1–a2_3, a3_1, b4_2, b4_4, b4_6, b4_10, b4_14) och i GIS-lagren `a2_tackningsytor`,
      `b4_tackning_scenarier` och `b4_tackning_forandring`. Invånartalen räknas oförändrat på 50 m-delpunkterna.
- [x] **Krav för V och Ö sammanslagna** (beställaren 2026-10-15: "det enda kravet är att hela omloppen ryms inom
      1 h med marginal i centrum på säg 5 min", och kortare restid för genomresande ska räknas med).
      `b4_omlopp`: `MARGINAL_VARV = 5`, `varv_vo` (varv = V-tur + Ö-turen bussen fortsätter med; tid i centrum =
      genomgång + reglering före nästa avgång), `varv_ok`, `plan_fast` (dagens omlopp fast), ny `genomgaende_ryms`
      (varje V-tur prövas för sig, Ö ≤ 2 min efter pulsen). Kravet gäller alla driftformer för UA på linje V;
      varv som redan i dag har < 5 min (V 07:50 + Ö 08:20, 4 min) godtas oförändrade. Robust-varianterna för V
      (VO_robust, VO_sol_robust, 1b robust) utgår. `b4_natverk.genomgaende` lägger till mönster VÖ/ÖV utan
      bytesstraff (≈ 0,6 resor/vardag, −1,1 resenärsmin). Resultat: **UA 1a, 1b och 4 ger alla 16/20** (ej V 07:50,
      13:40, 14:40 – Ö:s skolturer 28–29 min – och 08:20 → linje N); minsta tid i centrum 5,5 (1a), 7,5 (1b),
      6,0 (4); 1b alla 20 turer bara 1,5–2,5 min i skolvarven. Solberget indragen ger inga fler turer → UA 4
      huvudalternativ utan indragning; **UA 4Y 8/8 utan Solberget indragen** (≥ 6 min). Känslighet 4: 3 min 16/20,
      5 min 2/20 (Ö +2,5). Kostnad: 1a ★ +11,6 k€, 1b ★ +6,7 k€, 4 ★ +6,4 k€, 4Y +2,8 k€. Figurer b4_2, b4_3,
      b4_8–b4_14, b5_1, GIS och rapporterna (B4, B5, PM) uppdaterade.
- [x] **UA 4 känslighet – Solberget på utvalda turer** (beställaren 2026-10-15): `b4_omlopp.genomgaende_ryms(sol=…)`
      drar in Solberget på enskilda Ö-turer där varvet annars inte ryms; `b4_ua.kanslighet_ua4` →
      `b4_kanslighet_ua4.csv`, `b4_ua.json` (ua.4.kanslighet_solberget), figur `b4_15_ua4_kanslighet.png`, tabell 4.5.
      (Första versionen med Ö ≤ 2/3 min efter pulsen ersatt enligt nästa punkt.)
- [x] **Ö startar när V har kommit tillbaka** (beställaren 2026-10-15: "flytta Ö så att den startar senare, det
      viktiga är att de får plats inom 55 minuter, helst 50"). `MAX_SKIFT_PARTNER = None` (ingen gräns efter
      pulsen), `MARGINAL_VARV_ONSKAD = 10`. Huvudresultaten oförändrade (16/20, 4Y 8/8). Känsligheten för UA 4
      omgjord: A/B ≤ 55 min med Solberget kvar/vid behov, C/D ≤ 50 min; omväg 3–8 min. ≤ 5 min: 16/20 utan
      indragning; 5,5–7 min: 16/20 med Solberget indraget på 10 Ö-turer (4Y: 6); 50 min nås inte. Omloppsfiguren
      ritar inte längre kortare Ö-turer som en prickad förlängning (såg ut som längre körtid).
- [x] **Ny tvättad påstigandedata, hösten 2026** (beställaren 2026-11-02: den tidigare datan hade många fel; gör
      om analysen på samma sätt). `data/raw/Databas_vardag_host.xlsx` (medelpåstigande per vardag per tur och
      hållplats, linjerna N, S, V, Ö; 82 turer; med operatörens omlopp 204–209). `config.PASTIGANDE_XLSX`,
      `LINJER_NY_DATA`; `data_las.pastigande()` matchar tur-ID mot GTFS och hållplats via namn; linje J ur Radata.
      - **A1:** kontroll K1/K2 (`a1_kontroll_host.csv`): 93–98 % av centrumpåstigningarna på turens första
        hållplats (landsbygd 95–99 %, sommar 0 %), startsegment N 0,24 / S 0,21 (kontroll 0,30) → registreringsfelet
        borta, ingen centrumkorrigering (S4 skulle flytta bara 6–8 %). 321 påstigande/vardag (≈ 3 × sommaren).
        OD 31,7 / 29,6 resor/h, 66 % via centrum (sommar korrigerad 63 %). Gamla S4-matrisen sparad som
        `a1_od_*_sommar.csv`. Rapport A1 omskriven (sommardatan som bakgrund), figurer a1_1, a1_3–a1_5.
      - **A3:** 11 kandidater för indragning (S: Torggatan, Stadshuset, Hamngatan, Skillnadsgatan, Östra
        Esplanadgatan, Neptunigatan, Gröna Udden; N: Elverksgatan, Idrottsgården; V: Åbrinken; V/Ö: Savoy), 6 bör
        prövas. Sommarundantagen gäller bara hållplatser utan linje i höstdatan (J).
      - **B4:** dagens omlopp = operatörens (`b4_omlopp.omlopp_operator`, `b4_omlopp_operator.csv`, figur b4_1).
        Avvikelser mot härledda: V 08:20 → Ö 08:45 utan uppehåll, V 10:20 → S 10:50 efter 3 min; 6 omlopp i trafik
        16:40–16:43 (ramen 5 fordon). `vand_ok` jämför vändtid per tur mot i dag. **UA 1a, 1b och 4: 15/20**
        (ej V 07:50, 08:20, 10:20, 13:40, 14:40); **16/20 med S 10:50 i omlopp 204** (`FLYTTA_JUST`, scenario
        `VO_just`); **UA 4Y 7/8** (8/8 med S 10:50 flyttad); 4 + Solberget 16/20. Solberget ≈ 16 påstigande/vardag.
        Restid 1a +23, 1b +11, 4 +25 resenärsmin/vardag. Kostnad 1a ★ +10,9 k€, 1b ★ +6,2 k€, 4 ★ +6,0 k€,
        4Y +2,5 k€. Rapporter A1, A3, B4, B5, PM, GIS (lager `a1_od_*_host`, `_sommar`) uppdaterade.
- [x] **Ingen korrigering, pilar, fler/färre avgångar och rättade omlopp** (beställaren 2026-11-03):
      - Ingen centrumkorrigering alls – även linje J (sommardata) används som den är. OD 31,7 / 29,6 resor/h,
        67 % via centrum. Figur 1.3 jämför med sommardatan som levererad.
      - OD-flöden med pilar i färdriktningen: PNG (a1_4, a1_5, en panel, pilspets mitt på bågen och vid målet) och
        QGIS (`pil()` i gis_export: böjd ArrowLine + mittpil, bågarna kortade i ändarna, filter `"i_karta" = 1`).
      - Fler/färre avgångar per vardag inom 400 m, viktat med befolkningen: `b4_systemeffekter.avgangar_forandring`
        (json `forandring_avgangar_mariehamn`), GIS-lagret `b4_avgangar_forandring` (grönt/rött, etiketter, i varje
        UA-grupp), figur `b4_16_avgangar_forandring.png`, tabell 4.3 / PM tabell 3. 1a/1b 179 inv. +16, UA 2 55 +20,
        UA 3 44 +22 / 24 −22, UA 4 20 +16, Solberget indragen 49 −20.
      - Omloppen rättade (`b4_omlopp.OPERATOR_RATTELSE`): N 11:20, S 11:50, N 12:20 och S 10:50 → omlopp 205,
        N 16:50, S 17:20, N 17:50 → omlopp 204. Högst 5 bussar samtidigt. V 10:20 fortsätter inte längre som S →
        **UA 1a, 1b och 4: 16/20, UA 4Y 8/8, 4 + Solberget 17/20**; varianten S 10:50 utgår. Figur b4_1 utan den
        streckade linjen, omloppen i nummerordning. Kostnad 1a ★ +12,0 k€, 1b ★ +6,5 k€, 4 ★ +6,7 k€, 4Y +3,0 k€.
- [x] **Effekt som vinnare/förlorare-yta** (beställaren 2026-11-03, exempelkarta "påverkan-yta"): effekt =
      (avgångar efter − i dag inom 400 m) × befolkning per 50 m-punkt, gaussisk utjämning 150 m
      (`tackningsytor.effektyta`, `effekt_mesh`). GIS: `b4_effekt` (rutnät, sammanslaget per klass, grönt/rött) och
      `b4_hallplatser_frekvens` (avgångar i dag → efter, % i sju klasser), i varje UA-grupp. Figur b4_16 omgjord till
      effektkarta med hållplatserna i %. Data: `b4_systemeffekter_hallplatser.csv`, `avg_<scenario>` i
      `b4_systemeffekter_tackning.csv.gz`.
- [x] **Kvällens omlopp sammanslagna med dagens** (beställaren 2026-11-03): `OPERATOR_SLA_IHOP` – omlopp 206
      (S/N från 16:50) körs av 205 och 207 (V/Ö från 16:40) av 208. Fyra omlopp + J = 5 bussar, omloppstid 61,4 h.
      Antal turer oförändrat (16/20, 4Y 8/8, Solberget 17/20). Kostnad 1a ★ +11,6 k€, 1b ★ +6,7 k€, 4 ★ +6,4 k€,
      4Y +2,8 k€. Känslighet UA 4: 5,5–7 min → Solberget på 10 / 6 Ö-turer; över 7 min 6 / 2 turer.
- [x] **UA 5 – Linje V via Cedersvägen, linje N rakt på Västra utfarten** (operatörens förslag via beställaren
      2026-11-15): `b4_ua` typ `flytta` (`SVANG`, `svang()`, `flytta_monster`, `flytta_hallplatser`,
      `ua5_detaljer`), N −2 min på alla 22 turer (bas), V +2 min (känslighet 1 min; tidtabellen ger ≈ 0,6 min).
      Resultat: ★ V/Ö 17/20 V-turer (som i dag 07:50, 13:40, 14:40; Ö 08:45 +2,5 min), dagens drift 16/20, alla
      20 ryms inte (2 min i centrum). N i centrum 4 → 6 min (+0,7 h reglering/vardag). Påstigande i svängen 0,95
      per vardag; 121 inv. fler avgångar (+22), ingen färre, 62 lyfts till ≥ 30; effekt +2 196; restid −10 min/vardag.
      Variant `N` (bara N rakt på, ingen i svängen): ingen förlorar hållplats/avgångar, 28 inv. +22, −21 min/vardag,
      −0,2 k€. Kostnad ★ +0,7 k€. Figurer b4_17 (karta), b4_18 (omlopp); B4 4.7, PM 3.6, B5, GIS (grupp UA 5,
      `b4_ua_linjer` ua 5/5N), QGIS-projektet.
- [x] **UA 4 – exakta flygtider** (beställaren 2026-11-15: på flygplatsen 2–1,5 h före avgång, buss därifrån ≈ 30
      min efter landning): `FLYG_AVGANGAR` 07:15/11:00/17:10, `FLYG_ANKOMSTER` 10:35/16:45/21:35, `FLYG_FORE` (120, 90),
      `FLYG_EFTER` (25, 45, 30); `flygmatchning`, `flyg_extraturer`. Dagens V-turer når 3 av 6 flyg (V 08:50, 15:10,
      17:10) → **UA 4Y 3/3** (+1,6 k€); UA 4 ★ (16/20) når samma 3. Extra turer 05:15 (omlopp 204, +2,2 h),
      10:50 (204 i uppehåll, +0,5 h), 21:50 (205, +1,7 h): +63,3 k€/år (52,7–75,0), varav 10:50 +9,4 k€. Figur b4_19
      (flygtider), tabell 4.4a–b i B4, 5.2 i B5. Känslighet: 5,5–7 min omväg → 4Y kräver Solberget på Ö 09:20 och 15:40.
- [x] **Omloppsfigurerna** visar operatörens omlopp för i dag (tidigare "Omlopp nan") och "Buss n" för ombyggda planer.
- [x] **OSRM-vägdragning i kartor och analys** (beställaren 2026-11-03 och 2026-11-23: "sluta använda fågelvägen"):
      router.project-osrm.org tillåten i miljön; alla 138 segment ruttade med OSRM. Linje N:s busslänk Doktorsvägen –
      Uppgårdsvägen (ej öppen för bil) ruttas till länkens ändar, länken rak (`BUSSLANK`). Anslutningsspetsarna till
      hållplatsernas exakta läge tas bort (`_utan_spetsar`), och kartorna ritar linjerna sammanhängande
      (`kartlib.sammanfoga`). UA 5: nya delsträckor Västra macken → Elverksgatan, Åsvägen → Stenhuggarvägen,
      Klintvägen → Tekniska verken; linje V stannar vid Stenhuggarvägen (avfarten ligger norr om Västra macken).
      Bo-Bil (UA 3) räknas med vägavstånd i stället för fågelväg. A3:s numrering N1–N5 låst till Fas A-lägena
      (`NR_REFERENS`). Följder: fordonskm 1 136 → 1 287/vardag; UA 1a/1b 178 inv. (179); UA 2 58 inv. (55);
      UA 3 +0,5 min/tur (+0,1); UA 4 omväg 1,7 km, +5 min/tur (+4), 16/20 med Ö +2,5 min, Solberget ger inga fler
      turer, 4Y +2,2 k€, extra flygturer 65,2 k€; UA 5 125 inv. fler / 11 färre (V lämnar Västra macken), −0,2 k€.
      Kostnader: 1a ★ +11,8 k€, 1b ★ +6,5 k€, 3 ±0, 4 ★ +8,1 k€. A3: 154 inv. ny täckning, 180 lyfts (N4 97).
- [x] **Introduktion till varje UA** (beställaren 2026-11-23): B4 4.2–4.7 och PM 3.1–3.6 inleds med syfte, dagens
      trafik, vad som prövas och vad som avgör.
- [x] **Kartor och figurer omarbetade** (beställaren 2026-11-23):
      - UA 5-kartan (b4_17) visar i dag och UA 5 sida vid sida; ingen täckningsyta, eftersom inga nya hållplatser
        tillkommer.
      - Ny inzoomad flygplatskarta (b4_20). Terminalhållplatsen flyttad till vändslingan framför terminalen
        (`FLYGPLATSEN_XY`); UA 4 ger då 22 inv. bättre (21 ny täckning).
      - Känsligheten för UA 4 redovisas som tabell i stället för fig 9b/4.15.
      - Källtexter borttagna från alla kartor; beställaren sätter källor i rapporten.
      - Rena figurer: små rubriker (9,5 pt, normal vikt) och små teckenförklaringar; inga inforutor, tabeller eller
        fotnoter i figurerna (siffrorna står i rapporttexten och tabellerna); ingen norrpil, liten skalstock.
      - Alla kartor har ljusgrå OSM-bakgrund (`src/bakgrundskarta.py`: OpenFreeMap/OpenMapTiles-vektorplattor,
        cache `data/processed/osm_plattor/`, kräver `mapbox_vector_tile`). Används vid publicering: ange
        © OpenMapTiles © OpenStreetMap-bidragsgivare.
      - OD-matrisen är en figur med FM och EM sida vid sida (a1_4_od_fm_em.png, 75 % av resorna); den gamla
        a1_5 har utgått.
- [x] **Kostnad som fordonskm och fordon** (beställaren 2026-11-23): kostnaden redovisas bara som förändrade
      fordonskilometer (per vardag och år) och om linjen kräver fler fordon. Eurobelopp, fordonstimmar,
      enhetskostnader och break-even har tagits bort ur B4, B5 och PM; `b5_kalkyl.py` räknar bara fordon och km,
      figur 5.1/13 visar fordonskm per vardag (rött = kräver fler fordon). Huvudalternativen: 1a +44, 1b +25,
      2 ±0, 3 ±0, 4 +27 (4Y +5, extra flygturer +44), 5 −1 fordonskm per vardag; alla med fem fordon.
- [x] **Linjenamn, färger, UA 3 och påstigandedata** (beställaren 2026-11-23):
      - Linjerna heter Västra, Östra, Norra, Södra och Järsö (genomgående linje: Västra–Östra) i figurer, rapporter
        och QGIS (`config.NAMN_LINJE`, `config.fullnamn`, `kartlib.fullnamn_fig` före varje sparning). Färger:
        Västra #005be6, Östra #a86f00, Norra #6f4388, Södra #00a884, Järsö #ff72df, med vit kontur.
      - UA 3: Norra är enkelriktad och Maxinge har bara hållplats för södergående buss. Bussen vänder i rondellen
        söder om Maxinge, kör norrut, Michaelsvägen och Godbyvägen söderut till Bo-Bil (läge A, västra sidan).
        Via-punkter med angiven ordning i `s01_vagdragning.VIA_PUNKTER`; segment med via-punkter undantas från
        omvägsspärren. Följd: +450 m och +0,9 min per tur (25 km/h: +1,6), +10 fordonskm per vardag, ryms med fem
        fordon, Norras vändtid ≈ 3 min, restid +30 resenärsminuter.
      - Ny `src/a1_pastigande_byten.py` → `output/data/pastigande_byten_skolresor.xlsx` och kartorna a1_6–a1_8:
        påstigande per hållplats FM/EM (höst), byten (nätutläggning av OD + biljettypen Bussbyte 2h), skolresor
        (skolkort, sommardata, 34 skoldagar; FM 06–09, EM 12–18). A1 avsnitt 1.5 Målpunkter och bytespunkter.
- [x] **UA 6 – linje Norra i båda riktningarna** (beställaren 2026-11-24: fri förbättring utan ramar).
      Nätmodellen prövade tvärlinjer (Kalmarnäs – Solberget – Hindersböle – Bo-Bil – Maxinge: −19 resenärsmin./vardag;
      via Strandnäs skola/Godbyvägen: −4) och Norra baklänges (−164). UA 6 = Norra även moturs, 22 turer, +1 fordon,
      +257 fordonskm/vardag, 888 inv. får minst 30 avg./vardag (andel 55,6 → 61,6 %). `src/b4_ua6_norra.py`,
      figur b4_21, B4 4.8 (följande avsnitt omnumrerade 4.9–4.11), PM 3.7, B5.
      Omlopp (beställaren: förarna växlar Norra/Södra): A = tre bussar i rotation Norra medurs → Södra → Norra
      moturs, Västra/Östra och Järsö som i dag, 6 fordon, omloppstid 61,4 → 75,4 h; B = dagens 5 fordon, varannan
      Norra-tur moturs. Med väntetid (halva turintervallet, `vantan` i b4_natverk.Nat): A −154, B +385
      resenärsminuter per vardag. Figur b4_22. Omloppsfigurerna visar åter linjebokstäver (N, S, V, Ö, J) i staplarna.
- [x] **Realistiskt alternativ och vänd Norra** (beställaren 2026-11-24: låg efterfrågan, ~320 påstigande/vardag).
      Prövat utan fler bussar: Västra varje timme + Norra moturs varje timme (+147 resenärsmin./vardag, sämre), vända
      hela Norra (Bo-Bil utan omväg, 64 m kortare, men +105 resenärsmin./vardag – rekommenderas inte; skrivet i
      UA 3-avsnitten). UA 6 markerat som "kräver extra buss", alternativ vid växande resande.
      UA 7 (`src/b4_ua7_kvall.py`, figur b4_23), omarbetat efter beställarens idé (varannan Västra → Norra moturs):
      varianter prövade med kvällens påstigande som ursprung och väntetid; varannan Västra ±0, varannan Östra +29,
      Södra varannan timme +14, alla tre Västra-turer → Norra moturs −16 resenärsmin./kväll (huvud). Omlopp 208:
      Östra/Norra moturs efter 18, −3 fordonskm/vardag, Västras ~4 kvällsresenärer anropsstyrt. Jämförelse:
      Västra+Östra anropsstyrda (−81 fordonskm). B4 4.9 (följande omnumrerade 4.10–4.12), PM 3.8, B5.
- [x] **Färgrättelse och målpunktskarta** (beställaren 2026-11-24): Södra #ff72df, Järsö #00a884 (byttes). Ny
      `src/a1_malpunkter.py` → figur a1_9 (A1 figur 1.8) och `output/data/malpunkter.csv`: skolor, sjukhus,
      köpcentrum, hamnar, fritidsanläggningar, arbetsplats- och handelsområden ur OpenStreetMap (poi, landuse).
- [x] **Principskiss över dagens nät** (`src/a0_principskiss.py`, a0_principskiss.png; PM figur 0, B4 figur 4.0):
      schematisk, linjefärger, körriktningar (dubbelpil = båda riktningarna).
- [x] **UA 3 – vända bara norra slingan** (`src/b4_ua3_slinga.py`, figur b4_24; B4 figur 4.24, PM figur 7b):
      varvet -379 m/tur, körtid 25.7 min (i dag 26.0), Bo-Bil utan vändning,
      men +181 resenärsmin./vardag (Centrum → Maxinge 8 → 14 min). Jämförelsetabell i UA 3-avsnitten.
- [ ] B6 Färdigställ PM

## Att ta ställning till vid granskningen av Fas A
1. **OD-korrigeringen (A1):** godtas landsbygdslinjerna som kontrollgrupp och startsegmentet (3 hpl, ≤ 800 m)
   som basfall? Korrigerad matris (63 % av resorna via centrum) blir underlag för B4–B5.
2. **Svag faktisk tillgänglighet (A2):** gränsen sattes till < 30 avgångar per vardag (sämre än halvtimmestrafik).
3. **Hållplatskriterier (A3):** lågt påstigande < 0,1/vardag, lucka efter indragning ≤ 600 m, < 25 inv. förlorar
   täckning. Påstigandet är sedan 2026-11-02 den tvättade höstdatan (terminstid); linje J fortfarande sommardata.
4. ~~**Fas B, utredningsalternativ:**~~ (beställaren valde UA 2026-10-14, se Fas B) – utgå från områdena i `a3_behov_ny_linjestrackning.csv` (norr/nordost mellan linje N
   och Ö, Möckelö Strand, Dalkullavägen) och körtidsutrymmet från indragna hållplatser på linje S/V.
   Omloppsverifiering: GTFS saknar block_id; operatörens omlopp finns i den tvättade höstdatan (från 2026-11-02).

## Underlag (inventerat i A0)
| Underlag | Fil | Kommentar |
|---|---|---|
| Påstigandedata, höst (tvättad) | `data/raw/Databas_vardag_host.xlsx` | Medelpåstigande per vardag per tur och hållplats, linjerna N, S, V, Ö, med operatörens omlopp. Underlag från 2026-11-02. |
| Påstigandedata, sommar | `Analys_resemönster.xlsx` (flik Radata) | Valideringar per tur/hållplats/biljettyp, 2026-05-08 – 2026-09-14 (121 dagar, 92 vardagar). Används nu bara för linje J och som jämförelse. |
| OD-matris FM/EM | `data/raw/Analys_resemonster_OD.xlsx` | Dubbelt begränsad gravitationsmodell (β = 0,1), 83 hållplatsområden. Kopierad hit från uppladdad fil. |
| GTFS | `gtfs_latest/` | Ålands landskapsregering, giltig fr.o.m. 2026-08-18. Stadslinjer J, N, S, Ö, V (route_id 11–15). Saknar shapes.txt. |
| Befolkning | `Befolkning/Befolk_2024.shp` | 154 rutor 1×1 km, EPSG:3067, 17 697 invånare. |
| Befintlig täckning | `täckningsgrad*.png` | QGIS-kartor (400 m), utan siffror – räknas om i A2 med samma princip. |
| Kustlinje | `data/processed/kontext_land.gpkg` | GSHHG full upplösning (via PyPI `basemap-data-hires`), landmask och kartbakgrund. |

## Noteringar till nästa körning
- Typvardag i GTFS: tisdag 2026-09-01 (`data_las.typvardag()`); restider ur GTFS (ingen shapes.txt).
- Gemensamma moduler: `src/data_las.py` (inläsning), `src/kartlib.py` (kartstil, bågar, etiketter).
- **GIS-export för QGIS:** `src/gis_export.py` → `output/gis/linjenatsutredning.gpkg` (EPSG:3067, stilar inbäddade
  i `layer_styles`, även som .qml i `output/gis/stilar/`). Kör om efter varje steg; lägg till Fas B-lagren där.
- **Vägdragning (OSRM) + förskjutning av linjer på samma gata:** `src/s01_vagdragning.py` (cache
  `data/processed/vagdragning_segment.gpkg`). OSRM blockerat i molnmiljön → i nuläget raka streck (kalla='rak').
  När `router.project-osrm.org` är tillåten (eller lokalt): `python src/kor_alla.py` kör om hela kedjan
  (s01 → A1–A3 → kartor → GIS). A3:s kandidatlägen följer då gatunätet – granska om resultaten i A3.
- **Fas B4–B5:** körs med `python src/b4_omlopp.py && python src/b4_ua.py && python src/b4_kartor.py &&
  python src/b4_sammanslagning.py && python src/b4_systemeffekter.py && python src/b5_kalkyl.py &&
  python src/gis_export.py && python src/pm_export.py` (ingår i `kor_alla.py`). Utredningsalternativen definieras i
  `b4_ua.alternativ()`; restider Möckelö enligt beställaren (befintlig väg 2 min, förlängning 1 min).
- **Kartbakgrund:** `src/bakgrundskarta.py` hämtar OSM-vektorplattor från tiles.openfreemap.org en gång
  (cache i `data/processed/osm_plattor/`, incheckad). `kartlib.ny_karta(..., bakgrund='kust')` ger den gamla
  GSHHG-bakgrunden om plattorna saknas.
- **Test av QGIS-filerna:** `apt-get install python3-qgis qgis-providers` och kör med `/usr/bin/python3.12`,
  `QT_QPA_PLATFORM=offscreen` och `OGR_SQLITE_JOURNAL=DELETE` (molnmiljön klarar inte SQLite-WAL i QGIS).
- Internet: PyPI, repo-GitHub, router.project-osrm.org (OSRM) och tiles.openfreemap.org (kartbakgrund).
- Python-bibliotek utöver requirements: geopandas, shapely, pyproj, pyogrio (installeras med pip).

- 2026-11-25: UA 3-kartan (figur 4.6 / PM figur 7) omritad: bara Norra, dubbel linje där sträckan körs åt båda
  hållen (söderut förbi Maxinge-hållplatsen, vändning i rondellen söder om den, norrut till Michaelsvägen), pilar i rätt
  riktning, utgående körväg via Vikingagränd prickad, lätt täckningsändring utan grå yta och 400 m-cirklar.
- 2026-11-25: UA 3 ★ ändrat till norra slingan baklänges via Bo-Bil (beställaren): Bolstavägen – Bo-Bil norrut –
  Michaelsvägen – Maxinge söderut, ingen vändning. b4_ua3_slinga körs före b4_ua och är källa för UA 3 (körtid
  −0,3 min, −379 m/tur, −8 fordonskm/vardag, +181 resenärsmin., 5 fordon). Figur 4.6/PM 7 omritad, B4, B5, PM,
  GIS uppdaterade. Vändningen vid Maxinge (+450 m, +30) och hela Norra baklänges (+105) redovisas som jämförelse.
- 2026-11-26: Presentation (avstämningsmöte): bild 10–13 (UA 1–4) omgjorda med nyckeltal, kort text och nya kartor
  (src/ppt_bilder.py → output/ppt), ny bild 14 med kostnadstabell (fordon, fordonskm per vardag och år, andel av
  dagens cirka 342 000 fordonskm per år). output/ppt/Avstamningsmote_261126.pptx
- 2026-11-26: Presentationen: den extra kostnadsbilden borttagen; i stället fylls bilden "Analys och
  konsekvensbeskrivning" i med beställarens nio UA-namn: resenärsnytta, tidtabellspåverkan, genomförbarhet,
  kommentar samt fordon och fordonskm per vardag och år, med raden "I dag, totalt" (≈ 342 000 fordonskm per år).
- 2026-11-26: UA 8 – stadsbuss till Jomala kyrkby (kreativt förslag, +1 fordon godtas), src/b4_ua8_jomala.py.
  A: alla 22 Norraturer via kyrkbyn (Hjortronstigen → Vikingahallen – Jomala kyrka – Rönngården → Maxinge), varv
  26 → 39 min, 6 fordon, +174 fordonskm/vardag, restid +271 resenärsmin. (Centrum – Maxinge 8 → 21 min); ovanpå UA 3
  +410. B: ny Jomalalinjen (K) varje timme 06:20–20:20, 33 min, genomgående med Järsö på två bussar, Järsö +4 turer
  (timtrafik hela dagen), 6 fordon, +373 fordonskm/vardag (+254 utan Järsöturerna), restid −56. Omlopp: min antal
  fordon med straff 30 min för byte mellan linjegrupper (förarna växlar inom paren). Kyrkbyn: cirka 260 inv. inom
  400 m, avgångar 27 → 49 (A) / 42 (B). B4 4.10 (4.11–4.13 omnumrerade), PM 3.9 + slutsats 12, B5, figur 4.25–4.26.
- 2026-11-26: UA 8 omarbetat till en stomsatsning (beställaren: egen linje, får vara slinga men ska täcka nya
  områden; landskapsregeringen vill se stomsatsning och vision): Jomalaringen Centrum – Nabben – Kalmsta –
  Österkalmare – Jomala skola – Jomala kyrkby – Dalkarby – Källarvägen – Åsvägen – Västra macken – Centrum, 19,3 km,
  35 min, ny norra båge 12 km. Cirka 860 invånare får stadsbuss inom 400 m. Steg 1 medurs varje timme: 6 fordon,
  +290 fordonskm/vardag (+77 600/år, +23 %), restid ±0. Steg 2 båda hållen: 7 fordon, +580 (+155 200/år, +45 %),
  restid −76. A (Norra via kyrkbyn) och B (Jomalalinje på Norras gator) redovisas som prövade varianter.
- 2026-11-26: Jomalaringen förlängd för effektiv bussanvändning (beställaren: 25 min stillastående per timme är
  ohållbart): ringen tar nu även flygplatsen och Möckelö Strand ny (Källarvägen – flygplatsen – Posten – Lönnhagsvägen
  – Möckelö Strand ny – Sviby bro – Västra macken – Centrum), 27,4 km, 50 min, 10 min reglering (83 % körtid).
  1 060 inv. får stadsbuss inom 400 m. Steg 1: 6 fordon, +411 fordonskm/vardag (+110 000/år, +32 %), restid −14.
  Steg 2: 7 fordon, +822 (+220 000/år, +64 %), restid −84. Kort ring (35 min) redovisas som förkastad.
- 2026-11-26: UA 8 omarbetat efter beställarens kritik (lös problemet: kyrkbyn saknar användbar förbindelse med
  Mariehamn; slinga under 27 min för halvtimmestrafik). Jomalapendeln Centrum – Nya Godbyvägen – Dalkarbyvägen –
  Vikingahallen – Jomala kyrka och tillbaka via Maxinge: 14,1 km, 25,9 min (OSRM × 1,05 + 0,3 min/uppehåll), varje
  halvtimme 06:20–20:50, en buss: 6 fordon, +424 fordonskm/vardag (+113 300/år, +33 %), restid −69, kyrkbyn
  29 → 59 avg. B: varannan tur hem via Jomala skola – Vesterkalmare – Nabben (30,3 min), 6 fordon men ~2 min
  vändtid, +460 fordonskm, Vesterkalmare ~90 inv. Österkalmare ryms inte. Ringlinjen och Norra via kyrkbyn förkastade.
- 2026-12-08: Principskisser per UA (src/ua_principskisser.py → output/kartor/skiss_ua1–8.png) i samma stil som
  a0_principskiss: dagens nät nedtonat, UA:ts ändring i linjefärg med körriktning, ny hållplats = stjärna, utgår =
  kryss. Inlagda först i varje UA-avsnitt i B4 (4.2–4.10) och PM (3.1–3.9).
- 2026-12-08: UA Kjell 1 och 2 – beställarens förslag A och B ur Excelfilen "Förslag Jomala" (src/ua_kjell.py).
  Norra Godbyvägen norrut via Bo-Bil till Jomala kyrkby och tillbaka Nya Godbyvägen – Maxinge – Doktorsvägen –
  Sjukhuset; Östra tar Hindersböleslingan; Vikingagränd utgår. Kjell 1: Norra ut via Polishuset. Kjell 2: Norra ut
  via Nabben, Västra in via Polishuset. Norra 32 min (+6,7), Östra +6,3, Västra +7,2 (K2). Pulsen bryts: K1 7 fordon,
  +143 fordonskm/vardag, restid +447; K2 8 fordon, +198, restid +522. Principskisser skiss_kjell1–2 (samma format som
  dagens skiss), omlopp kjell_omlopp.png. B4 4.11 (4.12–4.14 omnumrerade), PM 3.10 + slutsats 13, B5.
  Principskissmodulen: bas() tar maxinge/sviby-parametrar.
- 2026-12-08: UA Kjell med justerade avgångstider (beställaren: tiderna får ändras för att minimera bussarna),
  ua_kjell.tidsoptimera: kedjor enligt dagens omlopp, minst 2 min vändtid, lika förskjutning per linje (jämna
  intervall), iterativt; Kjell 2 med Västra/Östra högst 15 min senare. Kjell 1: 5 fordon (Södra +4,7 min, Västra/Östra
  upp till ~25 min senare på eftermiddagen). Kjell 2: 6 fordon (Södra +4,7, 17 V/Ö-turer i medel 5–7 min). Rapporter
  och B5 uppdaterade; omloppsfiguren visar de justerade tiderna.
- 2026-12-08: UA Kjell, justerade tider: omloppsblocken från dagens omlopp behålls (ua_kjell.kedjeplan) – Norra/Södra
  mitt på dagen samlat på ett omlopp (som 205), det andra (som 204) med långt uppehåll mitt på dagen (beställaren).
  Endast Västra/Östra i Kjell 2 byggs om (minst 2 min även vid byte inom paret). Fordon oförändrat: 5 respektive 6.
- 2026-12-08: Principskisserna (UA 1–8 och UA Kjell 1–2) visar nu hela nätet som dagens principskiss: alla linjer i
  sina färger med körriktning, ändpunkter med bokstav och Östras skolturer – inget nedtonat (beställaren). UA:ts
  ändring ritas ovanpå; ny hållplats = stjärna, utgår = kryss. Teckenförklaringen listar alla linjer.
- 2026-12-08: UA Kjell 1–3 enligt beställarens PM "Att nå Jomala kyrkby" (åtgärd 1–3). Kjell 3 ny (= åtgärd 1+2+3:
  Östras fem skolturer som i dag). Rättat: Västra i Kjell 2/3 kör UT via Polishuset – Vedhuggsvägen – Sjukhuset – Sviby
  bro och hem som i dag (tidigare in via Polishuset, +7,2 min – fel), Norra i Kjell 2/3 kör Österleden direkt (utan
  Nabben), Vikingagränd behålls (Östra), Östras skolturer i Kjell 1/2 kör från skolan direkt upp på Godbyvägen.
  Körtidstillägg nu = modell(ny sträckning) − modell(ersatt sträckning), OSRM per hållplatspar (kortaste av
  riktningsvarianterna, cache data/interim/ua_kjell_osrm.json), stadsdelsträckor kalibrerade per linje mot
  tidtabellen (Norra 0,68, Östra 0,83, Västra 0,90), landsväg norr om Bo-Bil okalibrerad. Tidigare svans från
  b4_ua3_slinga (jämn hastighet) underskattade Sjukhuset – Centrum.
  Jämförelse med beställaren: Norra 32,8/30,8 min (beställaren 30/28), Östra 30,6 (28), Västra 29,2 (28); längder
  stämmer (Östra +3,3 km mot 1,9). Justerade tider (Västra/Östra högst 15 min senare, glidande kedja godtas inte):
  Kjell 1 och 2 = 6 fordon, Kjell 3 = 5 fordon (18 korta vändningar). Med beställarens körtider: 5 fordon alla,
  Kjell 3 även med dagens avgångstider. B4 4.11, PM 3.10, B5 (rad K3) uppdaterade; principskiss Kjell 3;
  "övriga linjer nedtonade" borttaget ur skisstexterna.
- 2026-12-08: UA Kjell 1–3 räknas nu med beställarens körtider (beställaren: "kör på hans tider"): Norra +4/+2 min,
  Östra +5 (skolturer +3, i Kjell 3 oförändrade), Västra +1; väglängd från OSRM. Vår modell som känslighet
  (med_var_modell, tillagg_min_var_modell). Resultat: alla tre ryms med 5 fordon med justerade tider (Kjell 1: Södra
  +2 min, Västra/Östra ≤4 min; Kjell 2: Västra/Östra ≤4 min; Kjell 3: Västra/Östra +3 min, eller dagens tider med 3
  korta vändningar). Dagens tider: 7 / 6 / 5 fordon. Restid +313 / +335 / +288 resenärsmin. per vardag; fordonskm
  +135 / +139 / +123 per vardag. B4 4.11, PM 3.10, B5 och sammanfattningar uppdaterade.
- 2026-12-08: UA Kjell: vår körtidsmodell borttagen helt (beställaren: kör bara på Kjells tider) – ur ua_kjell.py
  (kalibrering, känslighet) och ur B4, PM och B5. Resultaten oförändrade.
- 2026-12-08: Principskisser UA Kjell: ingen stjärna för Bo-Bil och ingen "Ny hållplats" i teckenförklaringen. Kryss heter nu "Borttagna hållplatser" i teckenförklaringen (UA 3-skissen, Bo-Bil-kartan).
- 2026-12-09: UA Kjell rättad efter beställaren: Östra tar Hindersböleslingan "från Vikingavägen" – rakt fram i östra
  rondellen, Godbyvägen norrut, in på Vikingavägen till Bolstavägen – och trafikerar INTE Vikingagränd. Vikingagränd
  (söder om Maxinge, mellan Nya Godbyvägen och Godbyvägen) passeras inte av någon linje och utgår (kryss i skisserna,
  "Borttagna hållplatser"). Östra +2,8 km (skolturer +2,2). Fordon oförändrat (5 med justerade tider; Kjell 3 även
  dagens). Fordonskm +124 / +128 / +117 per vardag; restid +411 / +436 / +379; 23 inv. förlorar hållplats.
- 2026-12-09: UA Kjell följer nu beställarens åtgärder i ordning och med hans namn (åtgärderna är kumulativa enligt
  PM:ets tabeller): Kjell 1 – Östra linjen tar Hindersböleslingan (åtgärd 1); Kjell 2 – Skolturerna görs separata
  (åtgärd 1+2, NY: Norra via Polishuset, Östras 5 skolturer som i dag); Kjell 3 – Västra linjen kör ut via
  Strandgatan (åtgärd 1+2+3). Tidigare Kjell 2 (Excelns förslag B = åtgärd 1+3) utgår. Kjell 2: 6 fordon med dagens
  tider, 5 med justerade (Södra, Västra, Östra +2 min, 2 korta vändningar), +113 fordonskm/vardag, restid +355.
- 2026-12-09: Sammanslagning av Västra och Östra utesluten helt (beställaren). Huvudalternativ utan sammanslagning:
  UA 1a och 1b dagens tidtabell (8 resp. 16 av 20 turer, +22 resp. +25 fordonskm/vardag), UA 5 dagens tidtabell
  (16 av 20 Västra-turer). UA 4: ny driftform Y_skift – de 3 flygturerna (Västra 08:50, 15:10, 17:10) via
  flygplatsen, Östra-turen som samma buss kör efter avgår 4 min senare (b4_omlopp.genomgaende_ryms med
  genomgang=VAND_SEPARAT=2 min); 5 fordon, +5 fordonskm/vardag, samma 3 av 6 flyg som tidigare. Känslighet 4 min:
  Östra 3 min senare; 6 min: bara Västra 17:10. VO-, Solberget- och Y_VO-driftformerna, fig 4.8/4.9/4.11/4.15,
  tabell 4.2/4.5 och kanslighet_ua4 borttagna ur rapporterna; b4_sammanslagning ur kor_alla och GIS. B4 4.2, 4.5
  (kort notis), 4.6, 4.7, 4.12–4.14, PM, B5, skisser UA 1/4, kartor, GIS och presentationen (bild 10, 13, 14)
  uppdaterade.
- 2026-12-14: Täckningsgrad per ålder och kön (hela utredningsområdet, stadstrafik inom 400 m) för UA Kjell 1–3 (ua_kjell.tackning_grupper): i dag 62,1/69,0/75,3/68,1/70,6/68,5 % (stämmer med beställarens tabell 62/69/75/68/70/68 inom avrundning), Kjell 64,0/70,7/77,2/69,9/72,4/70,3 %, netto +316 invånare. B4 4.11 och PM 3.10.
- 2026-12-17: Kartorna påstigande, byten och skolresor FM/EM (a1_6–a1_8) med större text (etiketter 10, förklaring 10,5, rubrik 13 pt) och teckenförklaringens cirklar bredvid varandra.
- 2026-12-17: Täckningskartorna (Möckelö, N2): teckenförklaringen visar bara det som syns i utsnittet (linjer som passerar kartan, sämre tillgänglighet bara om den finns) och har större text (9 pt); större etiketter i Möckelökartan.
