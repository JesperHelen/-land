# 4 Justering av linjenätet

> **Status.** Delleverans i Fas B. Kapitlet redovisar dagens omlopp och de utredningsalternativ (UA) som
> beställaren valde ut efter granskningen av Fas A (2026-10-14), inklusive UA 4 om linje Västra till flygplatsen och
> UA 5 om svängen via Cedersvägen (operatörens förslag 2026-11-15). Varje UA prövas **för sig** i flera driftformer.
> Sammanslagning av linjer, t.ex. Västra och Östra till en genomgående linje, är utesluten (beställaren
> 2026-12-09); linjerna körs var för sig. Kapitlet är uppdaterat 2026-11-02 med den tvättade påstigandedatan från
> hösten 2026 och operatörens omlopp, som finns i samma underlag.
>
> - **Huvudalternativ (★):** den mest realistiska driftformen. Den visas på kartorna och i QGIS.
> - **Uteslutna:** driftformer som kräver fler bussar. De redovisas i tabellerna men får ingen karta.
>
> En sammanställning för beställaren finns i `PM_utredningsalternativ.md`.

> **Sammanfattning.** Stadstrafiken körs i dag med fem bussar. Förarna byter linje i centrum enligt en fast
> norm: Södra ↔ Norra och Östra ↔ Västra. Bussen som har kört linje Västra fortsätter alltså som linje Östra
> och tvärtom. Verifieringen utgår från operatörens omlopp, med beställarens rättelser (avsnitt 4.1). Linje Västra
> har nästan ingen marginal: en förlängning ryms bara på de turer där bussen ändå hinner tillbaka till Östras
> avgång. För flygplatsen (UA 4) avgår därför den Östra-tur som följer en flygtur 4 minuter senare.
>
> Linjerna och utredningsalternativens körvägar följer gatunätet (OSRM, OpenStreetMap), och
> fordonskilometrarna är vägavstånd. Med den verkliga vägdragningen kör stadstrafiken 1 287 km per vardag.
>
> | UA | Huvudalternativ (★) | Turer | Fordon (fler?) | Fordonskm per vardag | Uteslutet |
> |---|---|---|---|---|---|
> | UA 1a – Möckelö Strand ny via dagens vägar (+4,5 min/tur) | Dagens tidtabell, de turer som ryms | 8 av 20 | 5 (nej) | +22 | Alla turer med dagens tidtabell (6 fordon) |
> | UA 1b – Möckelö Strand ny via förlängd Norrgårdsvägen (+2,5 min/tur) | Dagens tidtabell, de turer som ryms | 16 av 20 | 5 (nej) | +25 | – |
> | UA 2 – N2 på linje Östra (+0,5 min/tur) | Alla turer | 20 av 20 | 5 (nej) | ±0 | – |
> | UA 3 – Linje Norra via Bo-Bil, norra slingan baklänges (−0,3 min/tur) | Alla turer | 22 av 22 | 5 (nej) | −8 | – |
> | UA 4 – Linje Västra via flygplatsen (+5 min/tur) | De 3 turer som når ett flyg; Östra-turen efter avgår 4 min senare | 3 av 20 | 5 (nej) | +5 | Alla turer (6 fordon) |
> | UA 5 – Linje Västra via Cedersvägen, linje Norra rakt på Västra utfarten (Västra +2, Norra −2 min/tur) | Dagens tidtabell, de Västra-turer som ryms | 16 av 20 Västra-turer | 5 (nej) | −1 | – |
> | UA 6 – Linje Norra i båda riktningarna (kräver extra buss) | Norra även moturs, var 30:e minut | 22 turer till | 6 (ja, +1) | +257 | – |
> | UA 7 – Kvällstrafik efter efterfrågan | Norra åt båda hållen efter kl. 18 i stället för Västra | 3 turer flyttas | 5 (nej) | −3 | – |
> | UA 8 – Jomalapendeln, stadsbuss till Jomala kyrkby (kräver extra buss) | Pendel Centrum – Maxinge – Jomala kyrkby varje halvtimme | 30 turer | 6 (ja, +1) | +424 | – |
> | UA Kjell 1 – Östra linjen tar Hindersböleslingan | Alla turer, justerade avgångstider | 22 Norra + 20 Östra | 5 (nej) | +124 | Dagens avgångstider (7 fordon) |
> | UA Kjell 2 – Skolturerna görs separata | Alla turer, justerade avgångstider | 22 Norra + 15 Östra | 5 (nej) | +113 | Dagens avgångstider (6 fordon) |
> | UA Kjell 3 – Västra linjen kör ut via Strandgatan | Alla turer, dagens eller 3 min senare avgångstider för Västra/Östra | 22 Norra + 15 Östra + 20 Västra | 5 (nej) | +117 | – |
>
> Övriga driftformer och tillval:
>
> - **UA 1b:** Västra 07:50, 08:20, 13:40 och 14:40 kör som i dag, eftersom de följs av Östras skolturer.
> - **UA 4:** med dagens tidtabell ryms 7 av 20 turer, men ingen av dem når ett flyg. Huvudalternativet når tre av
>   sex flyg (avgångarna 11:00 och 17:10 och ankomsten 16:45), samma som tidigare. Ankomsten 10:35 kan läggas till med
>   en extra tur i ett befintligt uppehåll (+14,5 fordonskm per vardag, inga fler fordon).
> - **UA 5:** varianten med bara linje Norra rakt på (svängen utan buss) ger samma vinst för Norra utan att belasta
>   Västra.
>
> **Effekter:**
>
> - **Möckelö Strand ny (UA 1a eller 1b):** 178 invånare får en hållplats inom 400 m, och andelen i Mariehamn
>   ökar från 83,6 till 84,8 %.
> - **N2 (UA 2):** 58 invånare får en hållplats inom 400 m.
> - **Bo-Bil (UA 3):** 44 invånare får minst 30 avgångar per vardag, medan 23 invånare vid Vikingagränd förlorar
>   hållplatsen.
> - **Flygplatsen (UA 4):** 21 invånare nära flygplatsen får en hållplats inom 400 m med 3 avgångar per vardag.
> - **Svängen (UA 5):** ingen förlorar hållplatsen inom 400 m. 125 invånare får fler avgångar och 62 lyfts till
>   minst 30 avgångar per vardag, medan 11 invånare väster om Västra macken får 17 färre, eftersom linje Västra inte
>   längre stannar där. Svängen har i dag cirka 1 påstigande per vardag.
> - **Fler och färre avgångar (figur 4.16):** i UA 1b får 178 invånare 16 avgångar mer per vardag inom 400 m (UA 1a
>   8), i UA 2 får 58 invånare 20 mer, i UA 4 får 22 invånare 3 mer och i UA 5 får 125 invånare upp till 22
>   mer. Färre avgångar ger UA 3, där 24 invånare vid Vikingagränd får 22 färre medan 44 vid Bo-Bil får 22 fler,
>   och UA 5, där 11 invånare får 17 färre.
> - **Påstigande (höst 2026):** den nya hållplatsen i Möckelö Strand beräknas få 1,5–6,5 påstigande per vardag
>   (UA 1b) och N2 2,2–11,8.
>
> UA 1a, 1b, 4 och 5 använder samma lilla tidsutrymme på linje Västra och ryms inte fullt ut tillsammans utan fler
> bussar. UA 5 i varianten med bara linje Norra rakt på påverkar inte linje Västra.

## 4.1 Ramen – dagens omlopp

Stadstrafiken har fem linjer som alla utgår från Centrum (figur figur 4.0). Västra, Norra och Södra är slingor som körs
i en riktning, med Västras sträcka till Möckelö och Norras till Maxinge fram och tillbaka. Östra kör ut via Nabben
till Solberget och Kalmarnäs och tillbaka via Sjukhuset. Järsö kör söderut till Järsö och tillbaka.

![Figur 4.0](../output/kartor/a0_principskiss.png)

*Figur 4.0. Stadstrafikens linjenät i dag – principskiss med grova drag och körriktningar (ej skalenlig). Dubbelpil anger
sträckor som körs i båda riktningarna.*

**Metod.** Ramen för utredningsalternativen är att linjenätet ska rymmas inom dagens omloppsplaner, med samma antal
fordon och samma körtid. Påstigandedatan från hösten 2026 (kapitel 1) anger operatörens omlopp för varje tur.
De används som dagens omlopp för en typisk vardag (tisdag 2026-09-01):

- **Operatörens omlopp:** i påstigandedatan finns sex omlopp (204–209) för linjerna Norra, Södra, Västra och Östra. Linje Järsö kör i ett eget omlopp. Turer
  som saknas i påstigandedatan har lagts in i det omlopp där de passar i tid.
- **Rättelser (beställaren 2026-11-03):** några turer ligger i fel omlopp i datan och har flyttats:
  - Norra 11:20, Södra 11:50 och Norra 12:20 (i datan omlopp 204) och Södra 10:50 (i datan omlopp 209) hör till omlopp 205,
    som därmed kör Södra och Norra växelvis hela dagen;
  - Norra 16:50, Södra 17:20 och Norra 17:50 (i datan omlopp 208) hör till omlopp 204;
  - kvällens omlopp körs vidare av dagens: Södra/Norra från 16:50 (i datan omlopp 206) av omlopp 205, och Västra/Östra från
    16:40 (i datan omlopp 207) av omlopp 208.
- **Antal fordon:** med rättelserna körs trafiken med fyra omlopp (204, 205, 208 och 209) och linje Järsö, dvs. fem
  bussar, lika många som tidtabellen kräver.
  Det har kontrollerats genom att omloppen också har härletts ur tidtabellen, med minimikostnadstilldelning.
  Den härledda planen följer förarnas norm för linjebyten och har minst 1 minuts vändtid, eller 0,5 minut vid
  byte inom paret. Ramen är fem fordon.
- **Norm för linjebyten:** enligt beställaren byter föraren linje vid varje vändning i centrum, Södra ↔ Norra
  och Östra ↔ Västra, så långt tidtabellen medger. Operatörens omlopp följer normen.
- **Vändtid:** vid byte inom paret (t.ex. Västra → Östra) räcker 0,5 minut, eftersom regleringen då kan tas vid nästa
  byte i varvet. Vändningar som redan i dag är kortare godtas oförändrade.

Ett UA har verifierats på följande sätt:

1. Alternativets körtidsförändring läggs på berörda turer. Avgångstiderna från centrum ligger fast, så att
   pulsen och bytesmöjligheterna behålls.
2. **UA 2 och 3, och driftformerna med dagens tidtabell:** omloppen byggs om. Alternativet ryms om det
   räcker med fem fordon och omloppstiden ökar med högst 10 minuter per dag. Toleransen motsvarar att dagens
   sista tur kan bli något längre.
3. Ryms inte alla turer prövas turerna en i taget, och det redovisas hur många som ryms.
4. **Linjerna körs var för sig.** Sammanslagning av Västra och Östra är utesluten (beställaren 2026-12-09, avsnitt 4.5).
   För flygturerna i UA 4 ligger operatörens omlopp fast, och den Östra-tur som samma buss kör efter en flygtur avgår
   så mycket senare att vändtiden blir minst 2 minuter. Övriga avgångstider ligger fast.
5. **Tid i centrum för linje Västra:** varje varv, dvs. Västra-turen och Östra-turen, bör rymmas inom 55 minuter, så
   att det blir minst 5 minuter i centrum per timme (beställaren 2026-10-15). Varv som redan i dag har mindre marginal
   godtas oförändrade. I operatörens omlopp gäller det Västra 07:50 följd av Östras skoltur 08:20 (4 minuter).
6. **Robusthet (UA 2 och 3):** varje varv, dvs. två på varandra följande byten, bör ha minst 3 minuters
   reglering vid något av bytena. Antalet varv utan sådan reglering redovisas. I dag finns ett sådant varv
   (linje Järsö 13:17–15:20).

**Resultat.** Dagens 93 vardagsturer körs med fem fordon (figur 4.1):

- **Norra och Södra:** omlopp 205 växlar mellan Södra och Norra hela dagen, från 06:50 till 21:13. Omlopp 204 kör Norra och Södra på
  förmiddagen och från 14:20 till 18:16.
- **Västra och Östra:** omlopp 208 och 209 växlar mellan Västra och Östra. Omlopp 208 kör också hela kvällen, till 21:07, och
  omlopp 209 slutar 18:03.
- **Linje Järsö** kör i ett eget omlopp.

Körtiden är 42,5 timmar och omloppstiden 61,4 timmar per vardag.

Linjerna Norra, Södra, Västra och Östra avgår från centrum i en gemensam puls (:20 och :50) med 30 minuters intervall i
rusningstid. Linje Järsö går ungefär en gång i timmen. Vändtiden i centrum varierar mellan linjerna:

| Linje | Turer per vardag | Körtid per tur (median) | Vändtid i centrum (median) |
|---|---|---|---|
| Järsö | 9 | 48 min (41–62) | 5,5 min (1–19) |
| Norra | 22 | 26 min | 4 min |
| Södra | 22 | 23 min | 7 min |
| Västra | 20 | 27 min | 3 min |
| Östra | 20 | 23 min (skolturer 28–29) | 7 min (1–2 efter skolturer) |

Marginalerna är små. Med 2 minuters lägsta vändtid i stället för 1 minut skulle det krävas sex fordon,
eftersom linje Järsö vänder på 1 minut 14:19–14:20 och 15:19–15:20 och fordonen växlar linje 08:45–08:50.
Vändtiderna i tabellen är också bytestiderna i paren: efter en Västra-tur har bussen 3 minuter innan den
fortsätter som Östra, och efter en Östra-tur 7 minuter innan den fortsätter som Västra. Ett varv Västra + Östra har alltså i dag
normalt 10 minuter i centrum. I operatörens omlopp finns följande undantag:

- **4 minuter:** Västra 07:50 följs av Östras skoltur 08:20 (29 min).
- **5 minuter:** Västra 13:40 och 14:40 följs av Östras skolturer 14:10 och 15:10 (28 min).
- **7 minuter:** Västra 08:20 vänder direkt, utan uppehåll, till Östras extra skoltur 08:45 (28 min).
- **13 minuter:** Västra 13:10 och 14:10 följs av Östras korta turer (20 min).
- **Ingen gräns:** efter Västra 09:50 + Östra 10:20 och Västra 10:20 står bussen till eftermiddagen, och efter Västra 17:10 + Östra
  17:40 och Västra 20:40 slutar omloppet.

![Figur 4.1](../output/kartor/b4_1_omlopp_idag.png)

*Figur 4.1. Operatörens omlopp för en typisk vardag, ur påstigandedatan hösten 2026, med beställarens
rättelser. Varje rad är ett omlopp och varje stapel en tur i linjens färg. Markeringar anger byten under
3 minuter (blått: byte inom paret Västra → Östra). Det nedre diagrammet visar antalet bussar i trafik.*

## 4.2 UA 1a och UA 1b – Möckelö Strand ny

**Introduktion.** Linje Västra slutar i dag vid hållplatsen Möckelö Strand i stadstrafikens västra del. Där vänder
bussen och kör tillbaka mot Norrgårdsvägen. Söder om vändpunkten bor cirka 240 invånare som har mer än 400 m till
närmaste hållplats. Det är det största av de områden i kapitel 3 som bara kan nås med ändrad linjesträckning.
UA 1a och 1b förlänger linje Västra till en ny hållplats, *Möckelö Strand ny*, cirka 700 m söder om dagens vändpunkt.

![Principskiss UA 1](../output/kartor/skiss_ua1.png)

*Principskiss UA 1. Linje Västra till Möckelö Strand ny via dagens vägar (UA 1a, fram och tillbaka) eller via förlängd Norrgårdsvägen (UA 1b, streckad). Ej skalenlig.*

- **Syfte:** ge invånarna söder om Möckelö Strand en hållplats inom 400 m. Den nya hållplatsen når 178 av dem.
- **I dag:** Möckelö Strand har 20 avgångar per vardag med linje Västra och cirka 5 påstigande per vardag (höst 2026).
- **Två vägval:**
  - UA 1a använder dagens vägar, och bussen kör samma väg fram och tillbaka till den nya hållplatsen.
  - UA 1b förutsätter att Norrgårdsvägen förlängs till Hamnskärsvägen, så att bussen kan köra en slinga. Vägen
    finns inte i dag.
- **Det som avgör:** om den längre körtiden på linje Västra ryms i dagens omlopp utan fler bussar, och om
  förlängningen av Norrgårdsvägen är värd att bygga.

**Utformning.** Linje Västra vänder i dag vid hållplatsen Möckelö Strand: bussen kör Norrgårdsvägen →
Möckelö Strand (1,6 min) → Norrgårdsvägen (1 min). Den nya hållplatsen, *Möckelö Strand ny*, placeras i det
indikativa läget från kapitel 3, cirka 700 m söder om dagens vändpunkt. Restiderna är beställarens:

- **den befintliga vägen** mellan Norrgårdsvägen och den nya hållplatsen tar 2 minuter (cirka 1,4 km längs
  gatunätet enligt OSRM, som i beställarens skiss);
- **förlängningen av Norrgårdsvägen** från Möckelö Strand till den nya hållplatsen skulle ta 1 minut
  (cirka 0,7 km). Vägen finns inte i dag.

De 3 minuter som angavs för dagens vägar är alltså Möckelö Strand → Norrgårdsvägen (1 min, som bussen redan
kör) plus den befintliga vägen (2 min). Två varianter har prövats:

- **1a – dagens vägar:** bussen kör som i dag till Möckelö Strand och tillbaka till Norrgårdsvägen. Därefter
  kör den den befintliga vägen till den nya hållplatsen och samma väg tillbaka. Tillägget blir
  2 + 0,5 + 2 = **4,5 minuter per tur** och 2,7 km per tur. Bussen måste kunna vända vid den nya hållplatsen.
- **1b – förlängd Norrgårdsvägen, slinga:** bussen kör Möckelö Strand → förlängningen (1 min) → den nya
  hållplatsen (0,5 min) → den befintliga vägen (2 min) → Norrgårdsvägen. Sträckan Möckelö Strand →
  Norrgårdsvägen (1 min enligt tidtabellen) körs inte längre. Tillägget blir 1 + 0,5 + 2 − 1 = **2,5 minuter
  per tur** och 1,5 km per tur. Som känslighet har 3,5 minuter prövats, om tidtabellens minut inte kan
  räknas av. Bussen kör alltså rakt fram från Möckelö Strand på den nya vägen till den nya hållplatsen och
  tillbaka till Norrgårdsvägen på befintlig väg, bl.a. Möckelövägen, i stället för att vända. Det motsvarar
  beställarens skiss 2026-10-15 (slingan 3 min, minus 1 min som inte körs tillbaka, plus 0,5 min uppehåll).

*Tabell 4.1. UA 1a och UA 1b – effekter och verifiering mot dagens omlopp (★ = huvudalternativ). Linjerna Västra
och Östra körs var för sig (sammanslagning utesluten, beställaren 2026-12-09).*

| | UA 1a – dagens vägar | UA 1b – förlängd Norrgårdsvägen, slinga |
|---|---|---|
| Körtid per tur | +4,5 min | +2,5 min (känslighet +3,5) |
| **Dagens tidtabell, de turer som ryms** | **★ 8 av 20 turer, 5 bussar** | **★ 16 av 20 turer, 5 bussar** (känslighet +3,5 min: 8 av 20) |
| Västra-turer som kör via Möckelö Strand ny | 09:50, 10:20, 13:10, 13:40, 15:40, 16:40, 17:40, 20:40 | alla utom 07:50, 08:20, 13:40, 14:40 |
| Alla 20 turer, dagens tidtabell | 6 bussar – **utesluten** (kräver ett fordon till) | 5 bussar, men bara 0,5–1,5 min vändtid i varven med Östras skolturer – ryms inte |
| **Kostnad: fordonskm per vardag (per år)** | **+22 km (cirka +5 800)** | **+25 km (cirka +6 500)** |
| **Kostnad: fler fordon** | **Nej, 5 som i dag** (alla turer: +1, utesluten) | **Nej, 5 som i dag** |
| Invånare som får hållplats inom 400 m | 178 | 178 |
| Avgångar vid nya hållplatsen | 8 per vardag | 16 per vardag |
| Invånare med fler / färre avgångar inom 400 m | 178 (+8) / 0 | 178 (+16) / 0 |
| Uppskattat påstigande (höst 2026) | 0,7–3,3 per vardag | 1,5–6,5 per vardag |
| Restid, befintliga resenärer | +14 resenärsminuter per vardag | +16 resenärsminuter per vardag |

Restiden för befintliga resenärer är omvägen för genomresande på linje Västra, cirka 8 resor per vardag.

**Bedömning.**

- **UA 1a, alla turer med dagens tidtabell – utesluten:** kräver ett sjätte fordon.
- **UA 1a ★ med dagens tidtabell (huvudalternativ):** 8 av 20 turer ryms med fem bussar, framför allt mitt på dagen
  och på eftermiddagen. Omvägen på 4,5 minuter gör att de flesta Västra-turer inte hinner tillbaka till Östras
  avgång en halvtimme senare.
- **UA 1b ★ med dagens tidtabell (huvudalternativ):** 16 av 20 turer ryms med fem bussar. Västra-turen kommer
  tillbaka före Östras avgång, så att båda linjerna behåller pulsen.
- **Fyra turer kör som i dag i UA 1b:**
  - Västra 07:50, 13:40 och 14:40 följs av Östras skolturer (28–29 minuter), som i dag har bara 4–5 minuter i
    centrum per varv.
  - Västra 08:20 vänder direkt till Östras skoltur 08:45.
- **Effekt:** båda varianterna ger 178 invånare en hållplats inom 400 m – UA 1b med 16 och UA 1a med 8 avgångar per
  vardag. Ingen får färre avgångar. Det beräknade påstigandet är 1,5–6,5 (UA 1b) respektive 0,7–3,3 (UA 1a) per
  vardag med höstens nivå.

UA 1b ger alltså dubbelt så många turer som UA 1a och kortare omväg (2,5 i stället för 4,5 minuter), men den
förutsätter en ny väg. För 1a behövs en vändmöjlighet vid den nya hållplatsen.

![Figur 4.2](../output/kartor/b4_2_mockelo_karta.png)

*Figur 4.2. UA 1a och UA 1b – huvudalternativen. Grönt
anger invånare som får bättre tillgänglighet och grått befolkning som
fortfarande saknar hållplats inom 400 m. Linjerna och den befintliga vägen följer gatunätet (OSRM), och
förlängningen (streckad) är schematisk eftersom vägen inte finns i dag.*

![Figur 4.3](../output/kartor/b4_3_mockelo_omlopp.png)

*Figur 4.3. Omlopp före och efter för UA 1a och UA 1b, alla driftformer (★ = huvudalternativ). Skrafferad del av en tur är tillagd körtid och prickad ram
anger att turen avgår senare än i dag. Rubriker i rött anger lösningar som kräver fler bussar. Blå markering anger
kort byte inom linjeparet.*

## 4.3 UA 2 – N2 på linje Östra

**Introduktion.** Linje Östra kör från Österkullagatan ut till Kalmarnäs vändplan i sydöstra Mariehamn och tillbaka
samma väg. Sträckan är cirka 1,8 km lång och saknar hållplats. Invånarna längs mitten av sträckan har därför mer
än 400 m till närmaste hållplats, trots att bussen passerar dem. UA 2 lägger hållplatsen N2 från kapitel 3 där
bussen redan kör.

![Principskiss UA 2](../output/kartor/skiss_ua2.png)

*Principskiss UA 2. Ny hållplats N2 på linje Östra mellan Österkullagatan och Kalmarnäs vändplan. Ej skalenlig.*

- **Syfte:** 58 invånare får en hållplats inom 400 m utan att körvägen ändras.
- **I dag:** Kalmarnäs vändplan har 21 avgångar per vardag (linje Östra och landsbygdslinje 5) och cirka 10
  påstigande per vardag. Österkullagatan har cirka 2.
- **Prövas:** ett uppehåll vid N2 på alla 20 Östra-turer, i genomsnitt 0,5 minut per tur.
- **Det som avgör:** att den extra halva minuten ryms i varven Västra + Östra, särskilt i varven med Östras skolturer.

**Utformning.** Hållplatsen N2 placeras på sträckan mellan Österkullagatan och Kalmarnäs vändplan, i
läget från kapitel 3. Bussen passerar läget i båda riktningarna. Ett uppehåll per tur i genomsnitt
(0,5 minut) har antagits.

**Resultat.**

- **Omlopp:** alla 20 turer ryms med fem bussar (figur 4.5), och alternativet är lika robust som i dag.
  Skolturen 08:20 kommer tillbaka 08:49,5 och bussen fortsätter som linje Västra 08:50 efter ett kort byte. Om
  kravet på 5 minuter i centrum per varv Västra + Östra ska gälla även här får varven med Östras skolturer 3,5–4,5
  minuter, mot 4–5 minuter i dag.
- **Täckning:** 58 invånare får en hållplats inom 400 m med 20 avgångar per vardag. Ingen får färre avgångar.
- **Påstigande:** det uppskattade påstigandet är 2,2–11,8 per vardag med höstens nivå. Linje Östra har stadsnätets
  högsta påstigande per invånare.
- **Ombordvarande:** cirka 15 resor per vardag passerar N2 och får en halv minut längre restid, sammanlagt
  cirka 8 resenärsminuter per vardag.
- **Kostnad:** ±0 fordonskm, eftersom hållplatsen ligger på linjens väg; inga fler fordon.

**Bedömning.** Alternativet ryms i dagens omlopp.

![Figur 4.4](../output/kartor/b4_4_n2_karta.png)

*Figur 4.4. UA 2, ny hållplats N2 på linje Östra.*

![Figur 4.5](../output/kartor/b4_5_n2_omlopp.png)

*Figur 4.5. Omlopp före och efter för UA 2.*

## 4.4 UA 3 – Linje Norra via Bo-Bil

**Introduktion.** Linje Norra är en enkelriktad slinga. Från centrum kör den norrut till Maxinge och därefter via
Vikingagränd österut mot Bolstavägen. Maxinge har bara en hållplats, på västra sidan av Nya Godbyvägen, så
bussen kan bara stanna där när den kör söderut. I dag kör bussen därför förbi Maxinge norrut, vänder i
rondellen norr om hållplatsen och stannar vid Maxinge på väg söderut. Enligt beställaren måste bussen ofta vänta
vid Nya Godbyvägen. UA 3 låter linje Norra stanna vid Bo-Bil på Godbyvägen, där landsbygdslinjerna redan stannar,
i stället för vid Vikingagränd.

![Principskiss UA 3](../output/kartor/skiss_ua3.png)

*Principskiss UA 3. Norras norra slinga körs baklänges: Nabben – Hindersböle – Bo-Bil – Maxinge – Doktorsvägen. Vikingagränd utgår. Ej skalenlig.*

- **Syfte:** linje Norras avgångar vid Bo-Bil, och om möjligt en jämnare körtid.
- **I dag:**
  - Vikingagränd har 22 avgångar per vardag med linje Norra men bara cirka 0,06 påstigande per vardag.
  - Bo-Bil trafikeras av landsbygdslinjerna 1–4, med 14–15 avgångar per vardag och riktning.
- **Prövas:** den nya körvägen på alla 22 turer.
- **Det som avgör:** om omvägen ryms i omloppen, och om förlusten för de närmast boende vid Vikingagränd vägs
  upp av vinsten vid Bo-Bil.

**Utformning.** Linje Norra behåller sitt varv kring centrum (ut via Polishuset, hem via Sjukhuset och
Yrkesgymnasiet), men den norra slingan körs baklänges (beställaren 2026-11-25): Vedhuggsvägen – Nabben –
Hindersböle – Bolstavägen – Godbyvägen norrut – Bo-Bil – Michaelsvägen – rondellen – Nya Godbyvägen söderut –
Maxinge – Hjortronstigen – Uppgårdsvägen – Doktorsvägen – Sjukhuset (figur 4.6 och 4.24). Bussen når då både
Bo-Bil (hållplatsläget på östra sidan) och Maxinge (västra sidan) i rätt körriktning utan att vända.
Vikingagränd trafikeras inte längre. Busslänken Doktorsvägen – Uppgårdsvägen körs åt motsatt håll mot i dag.

**Resultat.**

- **Körtid:** längs gatunätet (OSRM) blir Norras varv 11,28 km i stället för 11,66 km, alltså 379 m kortare per
  tur. Med dagens genomsnittshastighet i varvet och ett uppehåll vid Bo-Bil (+0,5 minut) blir körtiden 25,7 i
  stället för 26,0 minuter per tur (−0,3 minut).
- **Omlopp:** alternativet ryms med alla 22 turer och fem fordon (figur 4.7). Linje Norras vändtid i centrum blir
  något längre än i dag.
- **Bo-Bil:** hållplatsen får linje Norras 22 avgångar utöver landsbygdslinjernas. Cirka 44 invånare får
  därmed minst 30 avgångar per vardag i stället för 15–29.
- **Vikingagränd:** 23 invånare förlorar hållplats inom 400 m. Påstigandet vid Vikingagränd är cirka 0,06 per
  vardag (höst 2026), och hållplatsen bedömdes redan i kapitel 3 som en hållplats som bör prövas.
- **Fler och färre avgångar (figur 4.16):** 44 invånare vid Bo-Bil får 22 avgångar fler per vardag inom 400 m,
  och 24 invånare vid Vikingagränd får 22 färre. Av dem förlorar 23 hållplatsen inom 400 m helt.
- **Restid:** cirka 55 resor per vardag får längre och 27 kortare restid, sammanlagt cirka 181 resenärsminuter
  längre per vardag. Resan Centrum – Maxinge på förmiddagen, Norras största flöde (cirka 1,2 resor per timme),
  går via Nabben och Hindersböle och tar cirka 14 i stället för 8 minuter. Resor från Maxinge mot Hindersböle och
  Solberget blir också längre. Hemresan Maxinge – Centrum blir cirka 6 minuter kortare.
- **Kostnad:** −8 fordonskm per vardag (379 m kortare per tur); inga fler fordon.

**Andra sätt att nå Bo-Bil.** Med dagens körriktning kommer bussen söderut till Maxinge, och Bo-Bil ligger öster
därom. Bussen måste då vända i rondellen söder om Maxinge och köra Michaelsvägen – Godbyvägen söderut till Bo-Bil,
vilket ger 450 m längre väg per tur och cirka 0,9 minut (1,6 minuter med 25 km/h) längre körtid. Restiden blir
bara 30 resenärsminuter längre per vardag, men omvägen tar det mesta av linje Norras marginal i centrum. Att
vända hela Norra (moturs) når också Bo-Bil och Maxinge utan omväg, men Norras största flöden går medurs.

*Tabell. Tre sätt att nå Bo-Bil med linje Norra.*

| | Väg per tur | Körtid per tur | Restid, resenärsminuter per vardag |
|---|---|---|---|
| ★ UA 3 – norra slingan baklänges | −379 m | −0,3 min | +181 |
| Medurs, vänder vid Maxinge | +450 m | +0,9 min | +30 |
| Hela Norra baklänges | −64 m | ±0 | +105 |

Den baklängesvända slingan är alltså bäst för bussen och ger täckningen vid Bo-Bil, men sämst för resenärerna
mellan centrum och Maxinge. Nätmodellen räknar bara med stadslinjerna; om landsbygdslinjerna mellan centrum och
Maxinge kan användas med samma biljett blir förlusten för resan Centrum – Maxinge mindre.

**Bedömning.** Alternativet ryms med fem fordon, kortar varvet och ger linje Norra avgångar vid Bo-Bil, där 44
invånare får fler avgångar, medan 23 vid Vikingagränd förlorar hållplatsen. Priset är längre restid för resorna
mellan centrum och Maxinge på förmiddagen. Förlusten vid Vikingagränd kan mildras om hållplatsen N3 söder om
Maxinge (kapitel 3) genomförs samtidigt.

![Figur 4.6](../output/kartor/b4_6_bobil_karta.png)

*Figur 4.6. UA 3. Norras norra slinga körs baklänges: från Bolstavägen norrut förbi Bo-Bil, Michaelsvägen och
söderut förbi Maxinge. Vikingagränd utgår. Rött anger invånare som får sämre tillgänglighet och grönt invånare som
får bättre. Pilarna visar körriktningen.*

![Figur 4.24](../output/kartor/b4_24_norra_slinga.png)

*Figur 4.24. Linje Norra i dag och i UA 3, med den norra slingan baklänges via Bo-Bil. Pilarna visar körriktningen.*

![Figur 4.7](../output/kartor/b4_7_bobil_omlopp.png)

*Figur 4.7. Omlopp före och efter för UA 3.*

## 4.5 Sammanslagning av linjer – utesluten

Beställaren har uteslutit att linjer slås ihop till genomgående linjer, t.ex. Västra och Östra till en linje
Västra–Östra (2026-12-09). Linjerna körs därför var för sig i alla utredningsalternativ, och förarna byter som i
dag mellan linjerna i paren Södra ↔ Norra och Östra ↔ Västra. En förlängning av linje Västra måste rymmas inom
dagens vändtid i centrum. Annars kör turen som i dag, eller så avgår den Östra-tur som samma buss kör direkt efter
några minuter senare (UA 4, flygturerna).

## 4.6 UA 4 – Linje Västra via flygplatsen

**Introduktion.** Mariehamns flygplats har vardagar sex flyg till och från Stockholm-Arlanda och Åbo, men ingen
busslinje når terminalen i dag. Närmaste hållplats är Posten på Flygfältsvägen, cirka 800 m längs vägen från
terminalen. Där stannar linje Västra och landsbygdslinjerna 1 och 4. UA 4 leder linje Västra upp till terminalen.

![Principskiss UA 4](../output/kartor/skiss_ua4.png)

*Principskiss UA 4. Linje Västra via flygplatsen. Ej skalenlig.*

- **Syfte:** kollektivtrafik till och från flyget. Resenären ska kunna vara på flygplatsen 2–1,5 timmar före
  avgång och åka därifrån cirka 30 minuter efter landning (beställaren).
- **I dag:** Posten har 24 avgångar per vardag och cirka 2 påstigande per vardag på linje Västra.
- **Prövas** (linjerna Västra och Östra körs var för sig):
  - alla Västra-turer via terminalen med dagens tidtabell;
  - de turer som ryms med dagens tidtabell;
  - bara de turer som når ett flyg, där den Östra-tur som samma buss kör efter avgår några minuter senare
    (huvudalternativ);
  - extra turer för de flyg som tidtabellen inte når.
- **Det som avgör:** omvägens körtid, cirka 5 minuter per tur, och vilka flyg som ska nås.

**Utformning.** Linje Västra passerar i dag Posten på Flygfältsvägen. I alternativet kör bussen från Posten upp till
flygterminalen, runt terminalen och tillbaka till Norra Svibyvägen, och därefter vidare mot Källarvägen som i
dag (figur 4.10 och 4.20). Körvägen följer gatunätet enligt OSRM och stämmer i huvudsak med beställarens skiss, men
vägen till och från terminalen är något längre än skissen.

- **Omväg:** cirka 1,7 km per tur längs vägarna. Med 25 km/h och 0,5 minuts uppehåll blir tillägget cirka
  **5 minuter per tur** (känslighet 4–6 minuter). Med skissens längd, 1,4 km, var tillägget 4 minuter.
- **Vid flygplatsen:** bussen är där cirka 17 minuter efter avgången från centrum, t.ex. 09:07 med turen 08:50.

**Flygen (beställaren 2026-11-15).** Flygtiderna kommer från bokningssidan för vardagar i november 2026. Kravet
från beställaren:

- **avgående flyg:** resenären ska vara på flygplatsen 2–1,5 timmar före avgång;
- **ankommande flyg:** en buss ska gå från flygplatsen cirka 30 minuter efter landning. Här godtas 25–45 minuter,
  så att resenärerna hinner hämta bagaget.

Flygtiderna antas vara desamma alla vardagar. Skärmbilderna visar olika datum (16–18 november) för olika flyg.

*Tabell 4.4a. Flygen och bussen – vilken Västra-tur når varje flyg (figur 4.19).*

| Flyg | Bussen ska vara vid flygplatsen | Västra-tur i dagens tidtabell | Vid flygplatsen |
|---|---|---|---|
| Avgång 07:15 till Stockholm-Arlanda (HP 281) | 05:15–05:45 | ingen – första Västra-turen (07:20) är där 07:36 | – |
| Avgång 11:00 till Åbo (HP 285) | 09:00–09:30 | **Västra 08:50** | 09:07 (1 h 53 min före) |
| Ankomst 10:35 från Stockholm-Arlanda (HP 282) | 11:00–11:20 | ingen – Västra 10:20 är där 10:36, nästa Västra-tur går först 13:10 | – |
| Avgång 17:10 till Stockholm-Arlanda (HP 283) | 15:10–15:40 | **Västra 15:10** | 15:27 (1 h 43 min före) |
| Ankomst 16:45 från Åbo (HP 286) | 17:10–17:30 | **Västra 17:10** | 17:27 (42 min efter) |
| Ankomst 21:35 från Stockholm-Arlanda (HP 284) | 22:00–22:20 | ingen – sista Västra-turen (20:40) är där 20:56 | – |

Dagens Västra-turer når alltså tre av sex flyg: avgångarna 11:00 och 17:10 och ankomsten 16:45. Huvudalternativet
kör till flygplatsen bara på dessa tre turer (Västra 08:50, 15:10 och 17:10).

För de tre andra flygen har extra Västra-turer via flygplatsen prövats. De körs av ett omlopp som står stilla, så
inget extra fordon behövs:

*Tabell 4.4b. Extra Västra-turer för de flyg som dagens tidtabell inte når.*

| Flyg | Extra tur från centrum | Vid flygplatsen | Körs av | Fordonskm per vardag | Fler fordon? |
|---|---|---|---|---|---|
| Avgång 07:15 | 05:15–05:47 | 05:32 (1 h 43 min före) | omlopp 204, som i dag börjar 06:50 | +14,5 | Nej |
| Ankomst 10:35 | 10:50–11:22 | 11:07 (32 min efter) | omlopp 204, i uppehållet 10:16–14:20 | +14,5 | Nej |
| Ankomst 21:35 | 21:50–22:22 | 22:07 (32 min efter) | omlopp 205, efter sista turen 21:13 | +14,5 | Nej |
| **Summa** | | | | **+43,5** | **Nej** |

- **Ankomsten 10:35** är enklast att nå: omlopp 204 står stilla mitt på dagen. Uppehållet används troligen för
  förarens rast, och det behöver stämmas av med operatören.
- **Avgången 07:15 och ankomsten 21:35** ligger utanför dagens trafikdygn (06:50–21:13). Den extra turen
  förlänger trafikdygnet för omlopp 204 respektive 205. Anropsstyrd trafik eller taxi bör jämföras för dessa
  två flyg.

*Tabell 4.4. UA 4 – alla driftformer, verifiering mot dagens omlopp (★ = huvudalternativ). Västra och Östra körs
var för sig.*

| Driftform | Turer via flygplatsen | Flyg som nås | Fordon | Fler fordon? | Fordonskm per vardag |
|---|---|---|---|---|---|
| Alla turer, dagens tidtabell – **utesluten** | 20 av 20 | 3 av 6 | **6** | **Ja, +1** | +34 |
| Dagens tidtabell, de turer som ryms | 7 av 20 | 0 av 6 | 5 | Nej | +12 |
| Flygturerna, dagens tidtabell | 0 av 3 | 0 av 6 | 5 | Nej | ±0 |
| **★ Flygturerna, Östra-turen efter avgår 4 min senare** | **3 av 3** | **3 av 6** | 5 | Nej | +5 |
| Extra tur 10:50 för ankomsten 10:35 (tabell 4.4b) | 1 extra tur | +1 | 5 | Nej | +14,5 |
| Extra turer för alla tre övriga flyg (tabell 4.4b) | 3 extra turer | +3 | 5 | Nej | +43,5 |
| Känslighet 4 min omväg, flygturerna | 3 av 3 (Östra 3 min senare) | 3 av 6 | 5 | Nej | +5 |
| Känslighet 6 min omväg, flygturerna | 1 av 3 (Västra 17:10) | 1 av 6 | 5 | Nej | +2 |

**Resultat.**

- **Dagens tidtabell:** omvägen ryms inte. Med omvägen tar Västra 32 minuter, och bussen hinner inte tillbaka till
  Östras avgång en halvtimme senare. Alla turer kräver ett sjätte fordon. Utan extra fordon ryms 7 av 20 turer
  (Västra 09:50, 10:20, 13:10, 13:40, 15:40, 16:40 och 17:40), men ingen av dem når ett flyg.
- **Flygturerna med senare Östra-tur (huvudalternativ):** de tre Västra-turer som når ett flyg (08:50, 15:10 och 17:10)
  kör via flygplatsen. Den Östra-tur som samma buss kör direkt efter avgår 4 minuter senare än i dag (Östra 09:24,
  15:44 och 17:44 i stället för 09:20, 15:40 och 17:40), så att bussen får 2 minuters vändtid i centrum. Östra-turen
  har marginal nog att ta igen förskjutningen, så inga andra turer påverkas. Det ryms med fem bussar.
- **Flygen:** huvudalternativet når samma tre av sex flyg som när Västra och Östra var sammanslagna – avgångarna
  11:00 och 17:10 och ankomsten 16:45.
- **Fler flyg utan fler bussar:** ankomsten 10:35 kan nås med en extra tur 10:50 i omlopp 204:s uppehåll mitt på
  dagen (+14,5 fordonskm per vardag). Då nås fyra av sex flyg. Avgången 07:15 och ankomsten 21:35 ligger utanför
  dagens trafikdygn och förlänger omlopp 204 respektive 205.
- **Känslighet:** med 4 minuters omväg räcker 3 minuters senare Östra-tur. Med 6 minuter ryms bara Västra 17:10,
  eftersom bussen annars får för lite tid i centrum mellan Östra-turen och nästa Västra-tur.

**Effekter.**

- **Täckning:** 21 invånare nära terminalen får en hållplats inom 400 m med 3 avgångar per vardag (4 med den extra
  turen 10:50). Ingen får färre avgångar.
- **Restid:** genomresande på linje Västra får cirka 5 minuter längre restid på de tre turerna, cirka 7
  resenärsminuter per vardag. Resenärer som byter från Västra till de tre senarelagda Östra-turerna får 4 minuter
  längre väntan.
- **Flygresenärerna:** OD-matrisen saknar flygplatsen som målpunkt, så nyttan för dem ingår inte i beräkningen.

**Bedömning.**

- **Utesluten:** att förlänga alla Västra-turer till flygplatsen. Med dagens tidtabell krävs en sjätte buss.
- **Huvudalternativ ★:** linje Västra kör via flygplatsen på de tre turer som når ett flyg (08:50, 15:10 och 17:10),
  och de tre Östra-turer som följer avgår 4 minuter senare. Flygplatsen nås då vid samma tre flyg som tidigare, med
  fem bussar och utan sammanslagning. Kostnaden är +5 fordonskm per vardag (cirka +1 700 per år).
- **Tillval:** en extra tur 10:50 för ankomsten 10:35 ryms i ett befintligt uppehåll (+14,5 fordonskm per vardag).
  Uppehållet används troligen för förarens rast, så det behöver stämmas av med operatören. Morgonflyget 07:15 och
  kvällsflyget 21:35 bör jämföras med anropsstyrd trafik eller taxi.

Det som behöver beslutas är om tre Östra-avgångar per vardag kan gå 4 minuter senare. Den verkliga körtiden till
terminalen bör mätas: blir omvägen 6 minuter ryms bara en av flygturerna.

![Figur 4.10](../output/kartor/b4_10_ua4_karta.png)

*Figur 4.10. UA 4 – huvudalternativet: linje Västra via flygplatsen på flygturerna. Körvägen följer gatunätet
(OSRM). Kartan visar bara huvudalternativet; övriga driftformer finns i tabell 4.4.*

![Figur 4.20](../output/kartor/b4_20_flygplatsen_zoom.png)

*Figur 4.20. UA 4 – flygplatsen inzoomad: linje Västra kör från Posten söderut till Flygfältsvägen, upp till
terminalen, vänder i slingan framför terminalbyggnaden och kör samma väg tillbaka förbi Posten mot Källarvägen.
Pilarna visar körriktningen.*

![Figur 4.12](../output/kartor/b4_12_flygplatsen_omlopp.png)

*Figur 4.12. Omlopp före och efter för UA 4, alla driftformer (★ = huvudalternativ). Skrafferad del är tillagd
körtid och svart prickad ram anger att turen avgår senare än i dag.*


![Figur 4.19](../output/kartor/b4_19_flygtider.png)

*Figur 4.19. UA 4 – flygen och bussen en vardag: fönstret då bussen ska vara vid flygplatsen (blått), Västra-turerna
i dagens tidtabell som når flygen och de extra turer som behövs för övriga flyg (se tabellen ovan).*

## 4.7 UA 5 – Linje Västra via Cedersvägen, linje Norra rakt på Västra utfarten

**Introduktion.** Linje Norra kör på väg mot centrum en sväng öster om Västra utfarten, via Stenhuggarvägen,
Cedersvägen och Klintvägen. Operatören har via beställaren (2026-11-15) föreslagit att linje Västra tar över svängen
och att linje Norra kör rakt på Västra utfarten. Enligt operatören sparar det linje Norra ett par minuter, vilket kan göra
stor skillnad. För de flesta är det inte långt att gå till hållplatserna på Västra utfarten, t.ex. för den som ska
till Maxinge.

![Principskiss UA 5](../output/kartor/skiss_ua5.png)

*Principskiss UA 5. Linje Västra tar svängen via Cedersvägen, och linje Norra kör rakt på Västra utfarten. Ej skalenlig.*

- **Syfte:** mer marginal för linje Norra, som i dag har 4 minuter i centrum före bytet till linje Södra.
- **I dag:** svängens tre hållplatser har 22 avgångar per vardag med linje Norra, men tillsammans bara cirka 1
  påstigande per vardag.
- **Prövas:**
  - linje Norra rakt på Västra utfarten på alla 22 turer;
  - linje Västra via svängen med dagens tidtabell (Västra och Östra körs var för sig);
  - en variant utan buss i svängen.
- **Det som avgör:** om linje Västras längre körtid ryms, och om gångavståndet till Västra utfarten är acceptabelt.

**Utformning (figur 4.17).** Båda linjerna kör svängen i riktning mot centrum.

- **Linje Norra i dag:** Sjukhuset → Stenhuggarvägen → Cedersvägen → Klintvägen → Elverksgatan, en sväng öster om
  Västra utfarten.
- **Linje Norra i UA 5:** rakt på Västra utfarten, Sjukhuset → Västra macken → Elverksgatan. Norra stannar vid Västra
  macken, där Västra och Östra redan stannar, i stället för vid Stenhuggarvägen 50 m bort.
- **Linje Västra i dag:** Åsvägen → Västra macken → Tekniska verken på Västra utfarten.
- **Linje Västra i UA 5:** svänger av vid Stenhuggarvägen och kör Stenhuggarvägen → Cedersvägen → Klintvägen tillbaka
  till Västra utfarten vid Tekniska verken. Avfarten ligger norr om hållplatsen Västra macken, så linje Västra
  stannar vid Stenhuggarvägen i stället för vid Västra macken 50 m bort.
- **Längd (längs gatunätet):** linje Norra får cirka 185 m kortare väg per tur (1 066 i stället för 1 251 m), och
  linje Västra cirka 185 m längre.

**Körtid.**

- **Huvudberäkningen** utgår från operatörens uppgift: svängen tar 2 minuter. Linje Norra blir 2 minuter kortare på
  alla 22 turer, och linje Västra blir 2 minuter längre på de turer som kör svängen.
- **Tidtabellen** ger en mindre skillnad. Norra kör Sjukhuset → Elverksgatan på 3,0 minuter. Östra kör Sjukhuset →
  Tekniska verken rakt på Västra utfarten på 2,0 minuter, och med resten till Elverksgatan blir det cirka 2,3
  minuter. Skillnaden enligt tidtabellen är alltså cirka 0,7 minuter. Tidtabellens tider mellan hållplatserna i
  svängen är grova, och operatörens uppgift bygger på verklig körtid. Därför redovisas 1 minut som känslighet.

*Tabell 4.6. UA 5 – driftformer, verifiering mot dagens omlopp (★ = huvudalternativ).*

| Driftform | Västra-turer via svängen | Fordon | Fler fordon? | Linje Norra i centrum | Fordonskm per vardag |
|---|---|---|---|---|---|
| Alla Västra-turer, dagens tidtabell | 20 av 20 | 5 | Nej, men varven med Östras skolturer får 2 min i centrum – ryms inte | 4 → 6 min | −1 |
| **★ Dagens tidtabell, de turer som ryms** | **16 av 20** | 5 | Nej | 4 → 6 min | −1 |
| Känslighet 1 min, de turer som ryms | 16 av 20 | 5 | Nej | 4 → 5 min | −1 |
| Variant: bara linje Norra rakt på, svängen utan buss | 0 | 5 | Nej | 4 → 6 min | −4 |

**Omlopp (figur 4.18).**

- **Linje Norra** får 6 minuter i centrum i stället för 4 vid alla 20 byten Norra → Södra. Det är 0,7 timmar mer
  reglering per vardag, med samma bussar och samma tidtabell för Södra. Det är den stora vinsten med alternativet:
  en försening på Norra sprids inte lika lätt vidare till Södra.
- **Dagens tidtabell (★):** 16 av 20 Västra-turer ryms via svängen. Västra 07:50, 13:40 och 14:40 följs av Östras
  skolturer, och Västra 08:20 vänder direkt till Östras skoltur 08:45; de fyra kör rakt som i dag. Med 1 minuts
  körtid ryms samma 16 turer.
- **Alla 20 Västra-turer** ryms inte. Varven med Östras skolturer får bara 2 minuter i centrum.
- **Kostnad:** −1 fordonskm per vardag (cirka −200 per år), eftersom Norras väg rakt på är kortare än svängen;
  inga fler fordon. Linje Norras vinst blir väntetid i centrum.

**Effekter.**

- **Påstigande i svängen:** 0,95 per vardag (höst 2026). Det är 0,42 vid Stenhuggarvägen, 0,10 vid Cedersvägen
  och 0,43 vid Klintvägen. Svängen används alltså nästan inte för påstigning.
- **Gångavstånd till Västra utfarten:** 50 m från Stenhuggarvägen till Västra macken, 130 m från Klintvägen
  till Tekniska verken och 300 m från Cedersvägen till Västra macken.
- **Täckning (figur 4.16):** ingen förlorar hållplatsen inom 400 m. 125 invånare får fler avgångar, upp till
  22 fler per vardag. Det gäller dels invånare kring Cedersvägen och Klintvägen som redan har linje Norra vid
  Sjukhuset och nu också får Västra, dels invånare väster om Västra macken som får linje Norra. 62 invånare lyfts till
  minst 30 avgångar per vardag. 11 invånare väster om Västra macken får 17 avgångar färre, eftersom linje Västra inte
  längre stannar där och de redan har linje Norra inom 400 m. Effekten är netto +1 765 invånare × avgångar per vardag.
- **Svängens hållplatser** (Stenhuggarvägen, Cedersvägen och Klintvägen) får 16 Västra-turer i stället för 22 Norra-turer,
  och Västra macken får 22 Norra-turer i stället för 16 Västra-turer. Vid Västra 07:50, 08:20, 13:40 och 14:40 kör ingen
  buss svängen, och resenärerna får gå till Västra utfarten.
- **Restid:** cirka 4 resenärer per vardag åker genom svängen på linje Norra och sparar 2 minuter. Netto blir det
  cirka 8 resenärsminuter kortare restid per vardag. Med 1 minuts körtid är effekten i stort sett noll (+2
  resenärsminuter).
- **Till Maxinge:** linje Norra går i dag Centrum → Maxinge → … → Sjukhuset → svängen → Centrum. Den som ska från
  Cedersvägen till Maxinge åker alltså redan i dag via centrum. Från Västra macken (riktning ut från stan) går
  landsbygdslinjerna 2–4 till Maxinge 7 gånger per vardag (7–9 minuter). Landsbygdslinjerna ingår inte i
  nätmodellen.

**Variant: bara linje Norra rakt på.** Om svängen inte trafikeras alls och linje Västra kör som i dag gäller följande:

- ingen förlorar hållplatsen inom 400 m, och ingen får färre avgångar, eftersom svängens hållplatser ligger
  inom 400 m från Västra macken, Tekniska verken, Elverksgatan eller Sjukhuset;
- 28 invånare väster om Västra macken får linje Norra (+607 invånare × avgångar per vardag), och resenärerna vinner
  cirka 21 minuter per vardag;
- linje Norra får samma vinst i centrum, och linje Västra påverkas inte.

Avståndet till hållplatsen blir då längre för de närmast boende, upp till cirka 300 m från Cedersvägen till
Västra macken, och lutningen bör bedömas på plats.

**Bedömning.**

- **Huvudalternativ ★:** linje Västra via Cedersvägen med dagens tidtabell. 16 av 20 Västra-turer kör svängen, och
  alternativet ryms med fem bussar.
- **Den stora vinsten är linje Norras robusthet:** 2 minuter mer reglering i varje varv Norra → Södra, utan fler bussar.
  Kostnaden för resenärerna är försumbar, eftersom svängen har cirka ett påstigande per vardag.
- **Varianten med bara linje Norra rakt på** ger samma vinst för Norra utan att belasta Västra. Ingen förlorar hållplatsen
  inom 400 m och ingen får färre avgångar. Den bör övervägas om gångvägen till Västra utfarten bedöms acceptabel.
- **Konflikt med UA 1a, 1b och 4:** UA 5 lägger 2 minuter på linje Västra och konkurrerar om samma tidsutrymme.
  Tillsammans med UA 4 blir tillägget cirka 7 minuter på flygturerna, och då ryms de inte. Varianten med bara linje
  Norra rakt på konkurrerar inte med de andra alternativen.
- Operatörens uppgift om 2 minuter bör kontrolleras med restidsdata eller en provkörning.

![Figur 4.17](../output/kartor/b4_17_svangen_karta.png)

*Figur 4.17. UA 5 – linje Norra och Västra i dag (vänster) och med UA 5 (höger). Pilarna visar körriktningen, och
hållplatserna är färgade efter den linje som stannar där.*

![Figur 4.18](../output/kartor/b4_18_svangen_omlopp.png)

*Figur 4.18. Omlopp före och efter för UA 5, alla driftformer (★ = huvudalternativ). Svart streck i en Norra-tur
anger kortare körtid (rakt på Västra utfarten).*

## 4.8 UA 6 – Linje Norra i båda riktningarna

**Introduktion.** UA 6 är ett friare förslag än UA 1–5 och prövas utanför ramen om inga fler fordon. Linje Norra
är i dag en enkelriktad slinga: Centrum – Doktorsvägen – Maxinge – Hindersbölevägen – Nabben – Sjukhuset –
Norragatan – Centrum, med 22 turer per vardag. Den som åker ut från centrum på morgonen åker oftast direkt, men
hemresan går hela varvet runt. Maxinge, den tredje största målpunkten (avsnitt 1.5), ligger tidigt i slingan, så
den som åker hem från Maxinge till centrum på eftermiddagen får åka via Hindersböle, Nabben och Sjukhuset.

![Principskiss UA 6](../output/kartor/skiss_ua6.png)

*Principskiss UA 6. Linje Norra i båda riktningarna. Ej skalenlig.*

- **Syfte:** kortare restid åt båda hållen och dubbel turtäthet längs Norra.
- **Prövas:** linje Norra kör även moturs, med samma 22 turer per vardag som i dag (var 30:e minut).
- **Det som avgör:** hur mycket restiden kortas för dagens resenärer, och vad det extra fordonet ger i turtäthet.

Andra idéer har också prövats i nätmodellen, bland annat en tvärlinje Kalmarnäs – Solberget – Kalmsta –
Hindersböle – Bo-Bil – Maxinge och en tvärlinje via Strandnäs skola och Godbyvägen. De ger högst en
åttondel av restidsvinsten i UA 6 med dagens resmönster (cirka 4–19 resenärsminuter per vardag) och har därför
inte gått vidare.

**Utformning.** Moturs kör bussen samma gator och stannar vid samma hållplatser som i dag, i omvänd ordning
(figur 4.21). Vid Maxinge finns bara hållplats för södergående buss. Moturs kommer bussen från Vikingagränd, kör
norrut till rondellen norr om Maxinge och stannar vid Maxinge på väg söderut, spegelvänt mot i dag. Busslänken
mellan Doktorsvägen och Uppgårdsvägen behöver kunna köras i båda riktningarna.

**Resultat.**

- **Restid:** −164 resenärsminuter per vardag för dagens resenärer, och cirka 36 resor per vardag blir kortare.
  Den största vinsten är hemresan Maxinge – Centrum på eftermiddagen, som går från cirka 17 till 8 minuter.
  Resor från Hindersbölevägen, Uppgårdsvägen och Doktorsvägen till centrum blir 3–8 minuter kortare.
  Nätmodellen räknar inte väntetid, så vinsten av den dubblade turtätheten kommer därutöver.
- **Turtäthet:** Norras hållplatser får 44 avgångar per vardag i stället för 22. 888 invånare får minst 30
  avgångar per vardag, och 1 459 får minst 60. Andelen av Mariehamns invånare med minst 30 avgångar inom 400 m
  ökar från 55,6 till 61,6 %.
- **Omlopp:** förarna växlar i dag mellan Södra och Norra vid varje vändning, och linjerna har lika många turer
  (22 var). Med Norra åt båda hållen blir det 44 Norra-turer men fortfarande 22 Södra-turer, så det går inte att
  växla Norra – Södra – Norra som i dag. I stället körs Norra/Södra-gruppen av tre bussar i en fast rotation:
  Norra medurs → Södra → Norra moturs → Norra medurs … (figur 4.22). Vid varje puls avgår en buss på varje
  linje och riktning. Föraren byter linje eller riktning vid varje vändning och kör Södra var tredje tur. Norra
  har 4 minuters reglering i centrum (26 minuters varv) och Södra 7 minuter. Västra/Östra och Järsö körs som i
  dag. Totalt behövs 6 fordon i stället för 5, och omloppstiden ökar från 61,4 till 75,4 timmar per vardag.
- **Utan extra fordon (variant B):** med dagens fem fordon kan varannan Norra-tur köras moturs, och omloppen
  ändras inte. Då går varje riktning bara en gång i timmen. Med väntetiden räknad som halva turintervallet blir
  restiden för dagens resenärer cirka 385 resenärsminuter per vardag längre än i dag, så variant B är sämre än att
  låta Norra vara som i dag. Med ett extra fordon (variant A) blir restiden cirka 154 resenärsminuter kortare,
  även med väntetiden medräknad.
- **Kostnad:** +256 fordonskm per vardag (11,7 km per varv × 22 turer) och ett extra fordon.

**Bedömning.** UA 6 ger den största restidsvinsten av alla alternativ, cirka 15 gånger mer än UA 5, och dubbel
turtäthet för cirka 6 000 invånare längs Norra. Det kräver ett extra fordon och ligger därför utanför uppdragets
ram. Med dagens efterfrågan, cirka 320 påstigande per vardag, är ett extra fordon svårt att motivera, och UA 6
redovisas därför som ett alternativ för ett läge med växande resande, inte som ett förslag nu. Att köra varannan tur moturs med dagens fordon fungerar inte: turtätheten halveras i varje riktning och
restiden blir längre än i dag. UA 6 förutsätter alltså ett extra fordon, och omloppen blir effektiva med en fast
rotation Norra medurs → Södra → Norra moturs på tre bussar.

![Figur 4.21](../output/kartor/b4_21_norra_bada_riktningar.png)

*Figur 4.21. UA 6 – linje Norra i dag (en riktning) och med UA 6 (båda riktningarna). Grönt anger invånare som
får minst 30 avgångar per vardag inom 400 m.*

![Figur 4.22](../output/kartor/b4_22_norra_omlopp.png)

*Figur 4.22. UA 6 – omlopp i dag, med Norra i båda riktningarna var 30:e minut (A, sex bussar) och med varannan
Norra-tur moturs (B, fem bussar). Mörk Norra-stapel = moturs.*

## 4.9 UA 7 – Kvällstrafik efter efterfrågan

**Introduktion.** Stadstrafiken har cirka 320 påstigande per vardag, och efterfrågan räcker inte för att motivera
fler bussar. UA 7 flyttar i stället kvällens resurser till den linje som har resenärerna. Efter kl. 18 kör två
bussar: omlopp 205 kör Södra och Norra varannan halvtimme, och omlopp 208 kör Östra och Västra. Efter kl. 18 stiger
cirka 22 resenärer på per vardag, varav 11 på Norra, 5 på Södra, 4 på Västra och 2 på Östra. På
Norra stiger cirka 3,6 på vid Maxinge, troligen personer som slutar arbetet, och de flesta av dem ska
till centrum. Med dagens enkelriktade Norra åker de hela varvet runt.

![Principskiss UA 7](../output/kartor/skiss_ua7.png)

*Principskiss UA 7. Efter kl. 18 kör Norra åt båda hållen i stället för Västra; Västras få kvällsresor blir anropsstyrda (prickad). Ej skalenlig.*

- **Syfte:** kortare restid för kvällens resenärer på Norra, utan fler bussar och utan fler fordonskilometer.
- **Prövas:** omlopp 208 kör Norra moturs i stället för Västra efter kl. 18 (18:40, 19:40, 20:40). Norra går då åt
  båda hållen varje timme på kvällen, medurs :20 och moturs :40. Östra körs som i dag, och Västras få
  kvällsresenärer hänvisas till anropsstyrd trafik.
- **Det som avgör:** om vinsten på Norra är större än förlusten på Västra.

**Varianter.** Flera sätt att flytta kvällsturer till Norra har prövats. Kvällens resor bygger på påstigandet efter
kl. 18 per hållplats, med destinationer enligt eftermiddagens OD-matris, och väntetiden räknas som halva
turintervallet.

*Tabell. UA 7 – varianter för kvällstrafiken efter kl. 18 (per kväll, cirka 20 resor).*

| Variant | Restid (resenärsminuter; minus = kortare) | Resor kortare | Resor längre |
|---|---|---|---|
| Alla tre Västra-turer blir Norra moturs | −16 | 2,4 | 0,0 |
| Varannan Västra-tur blir Norra moturs | ±0 | 1,7 | 0,8 |
| Varannan Östra-tur blir Norra moturs | +29 | 1,6 | 4,2 |
| Västra och Östra varannan timme, Norra moturs varje timme | +25 | 2,3 | 4,8 |
| Södra varannan timme, Norra moturs varannan timme | +14 | 1,7 | 2,1 |

Att göra varannan Västra-tur till Norra moturs ger ingen vinst: Norra moturs och Västra går då båda bara varannan
timme, och vinsten för Norras resenärer äts upp av förlusten för Västras. Att ta turer från Östra eller Södra ger
längre restid, eftersom de har fler kvällsresenärer än Västra. Bäst är att låta alla tre Västra-turer bli Norra
moturs.

**Resultat (huvudvarianten).**

- **Restid:** cirka 16 resenärsminuter kortare per kväll, och cirka 2,4 resor blir kortare, främst
  Maxinge – Centrum (17 i stället för 8 minuter).
- **Västra:** de cirka 4 resenärerna per kväll på Västra (de flesta stiger på i Centrum, vid Lönnhagsvägen
  och Sviby bro) får ingen buss efter kl. 18 och hänvisas till anropsstyrd trafik.
- **Omlopp:** omlopp 208 kör Östra 18:10 → Norra moturs 18:40 → Östra 19:10 osv. Norra moturs tar 26 minuter, så
  det blir 4 minuters reglering före Östra och 7 minuter före Norra. Föraren byter linje vid varje vändning.
- **Kostnad:** −3 fordonskm per vardag (Norra är 1,1 km kortare än Västra per tur); inga fler fordon.
  Därtill kommer kostnaden för några anropsstyrda resor per kväll.
- **Turtäthet:** Norras hållplatser får 3 avgångar till per vardag och Västras 3 färre. Det ändrar knappt
  täckningen (4 invånare kommer över och 12 under 30 avgångar per vardag).

**Jämförelse: Västra och Östra anropsstyrda.** Om både Västra och Östra blir anropsstyrda efter kl. 18 kan omlopp
208 sluta 18:07. Det sparar 81 fordonskm och 3 fordonstimmar per vardag, men ger ingen förbättring för
resenärerna, och cirka 6,5 resenärer per kväll får anropsstyrd resa i stället för buss.

**Bedömning.** UA 7 är realistiskt med dagens efterfrågan. Det gör inte nätet dyrare, ger kvällens största
resenärsgrupp på Norra en direkt resa hem från Maxinge, och påverkar bara ett fåtal resenärer på Västra. Effekten
är liten i absoluta tal, eftersom kvällens resande är litet, men den går åt rätt håll. Det förutsätter en lösning
för Västras få kvällsresenärer, till exempel anropsstyrd trafik.

![Figur 4.23](../output/kartor/b4_23_kvall.png)

*Figur 4.23. UA 7 – kvällstrafik efter kl. 18: Norra åt båda hållen varje timme, Södra och Östra som i dag, Västra
anropsstyrd. Cirklarna visar påstigande efter kl. 18.*

## 4.10 UA 8 – Jomalapendeln: stadsbuss till Jomala kyrkby (kräver extra buss)

**Introduktion.** Problemet är att invånarna i Jomala kyrkby inte på ett användbart sätt kan åka kollektivt till
Mariehamn och tillbaka (beställaren 2026-11-26). Kyrkbyn trafikeras bara av landsbygdslinjerna 2–4, med 14 avgångar
per vardag och riktning på oregelbundna tider. Vesterkalmare och Österkalmare saknar kollektivtrafik nästan helt.
Ett extra fordon godtas, om omloppen optimeras om.

![Principskiss UA 8](../output/kartor/skiss_ua8.png)

*Principskiss UA 8. Jomalapendeln Centrum – Jomala kyrka varje halvtimme (A) och varannan tur hem via Vesterkalmare (B, streckad). Ej skalenlig.*

- **Syfte:** en enkel och tät förbindelse kyrkbyn – Mariehamn åt båda hållen hela dagen.
- **Krav:** en tur under 27 minuter, så att en buss kan köra varje halvtimme.
- **Det som avgör:** körtiden, och hur mycket bussen används.

**A – Jomalapendeln (huvudförslag).** Centrum – Nya Godbyvägen (utan uppehåll) – Dalkarbyvägen – Vikingahallen –
Jomala församlingshem – Jomala kyrka (vänder) och tillbaka samma väg till Maxinge (hållplatsen på västra sidan nås
söderut) och Centrum (figur 4.25). Varje halvtimme 06:20–20:50, i pulsen i centrum.

- **Körtid:** 14,1 km och 25,9 minuter per tur, alltså cirka 4 minuters reglering varje halvtimme. Centrum – Jomala
  kyrka tar cirka 12 minuter, ungefär som med landsbygdslinjerna. Maxinge – Centrum tar 6 minuter.
- **Omlopp (figur 4.26):** en buss kör pendeln hela dagen; övriga omlopp är som i dag. 6 fordon (+1).
- **Kyrkbyn:** cirka 250 invånare inom 400 m får 59 i stället för 29 avgångar per vardag, och avgång varje halvtimme
  åt båda hållen.
- **Dagens resenärer:** cirka 69 resenärsminuter kortare restid per vardag, eftersom Maxinge får en snabb väg till
  centrum. Ingen får längre restid.
- **Kostnad:** +424 fordonskm per vardag, cirka +113 000 per år (+33 % mot i dag).

**B – varannan tur via Vesterkalmare.** Som A, men varannan tur kör hem via Jomala skola – Vesterkalmare (ny
hållplats) – Nabben – Centrum (30 minuter). Kyrkbyn får då två avgångar i timmen med ojämnt intervall (:20 och
:52), och Vesterkalmare en.

- **Omlopp:** ryms med en buss (6 fordon), men bara med cirka 2 minuters vändtid i varje ände, under rekommenderade
  3 minuter.
- **Vesterkalmare:** cirka 90 invånare inom 400 m får 15 avgångar per vardag.
- **Dagens resenärer:** cirka 82 resenärsminuter kortare restid per vardag.
- **Kostnad:** +460 fordonskm per vardag, cirka +123 000 per år.
- **Österkalmare** ligger längre bort och ryms inte i en halvtimmesslinga.

*Tabell. UA 8 – Jomalapendeln (typvardag).*

| | A – pendel varje halvtimme | B – varannan tur via Vesterkalmare |
|---|---|---|
| Tur | 25,9 min (14,1 km) | 25,9 / 30,3 min |
| Avgångar i kyrkbyn | 29 → 59 | 29 → 59 |
| Vesterkalmare | – | 0 → 15 avgångar (cirka 90 invånare) |
| Reglering | cirka 4 min per halvtimme | cirka 2 min per vändning |
| Fordon | 6 (+1) | 6 (+1) |
| Fordonskm per vardag / år | +424 / cirka +113 000 | +460 / cirka +123 000 |
| Restid dagens resenärer, resenärsminuter per vardag | −69 | −82 |

**Prövade och förkastade varianter.** Två tidigare försök förkastades:

- **Norra via kyrkbyn:** gör Norra 13 minuter längre för alla som åker förbi Maxinge.
- **Ringlinje via Österkalmare, kyrkbyn och Dalkarby:** 35–50 minuter per varv och går därför bara en gång i
  timmen. Den löser inte problemet med en användbar förbindelse åt båda hållen.

**Bedömning.** A löser problemet direkt: kyrkbyn får buss till och från Mariehamn varje halvtimme, på 12 minuter,
med en buss som kör nästan hela tiden. Dagens resenärer vinner också, genom snabbare resor från Maxinge. Kostnaden
är ett extra fordon och cirka en tredjedel fler fordonskilometer. B ger även Vesterkalmare buss en gång i timmen,
men tidtabellen blir sårbar, och kyrkbyn får ojämnt intervall. A rekommenderas, och Vesterkalmare och Österkalmare
kan i stället prövas med anropsstyrd trafik eller en omläggning av landsbygdslinje 5. Pendeln bör planeras
tillsammans med Jomala kommun (medfinansiering och hållplatser), med samordnad biljett mot landsbygdslinjerna.

![Figur 4.25](../output/kartor/b4_25_jomala_karta.png)

*Figur 4.25. UA 8 – Jomalapendeln (A) och varianten med varannan tur via Vesterkalmare (B). Pilarna visar
körriktningen.*

![Figur 4.26](../output/kartor/b4_26_jomala_omlopp.png)

*Figur 4.26. Omlopp i dag, med A och med B (P = Jomalapendeln).*

## 4.11 UA Kjell 1, 2 och 3 – beställarens förslag för Jomala

**Introduktion.** Beställaren har beskrivit hur Jomala kyrkby kan få stadstrafik med i stort sett dagens
trafikkoncept, med halvtimmesavgångar från centrum (PM:et "Att nå Jomala kyrkby", med egna körtidsbedömningar).
Förslaget byggs upp i tre åtgärder, där varje åtgärd läggs till den föregående. UA Kjell 1–3 följer åtgärderna i
samma ordning.

- **UA Kjell 1 – Östra linjen tar Hindersböleslingan (åtgärd 1):**
  - Norra kör som i dag ut via Polishuset – Strandgränd – Musikinstitutet – Vedhuggsvägen. Därifrån kör den
    Sjukhusvägen och östra rondellen ut på Godbyvägen, via Bo-Bil till Jomala kyrkby. Den kommer tillbaka via S:t
    Olofs väg och Nya Godbyvägen till Maxinge – Hjortronstigen – Doktorsvägen (motsatt riktning mot i dag) –
    Sjukhuset – Yrkesgymnasiet – Centrum.
  - Östra fortsätter rakt fram i östra rondellen, Godbyvägen norrut och in på Vikingavägen. Den tar över Norras
    hållplatser Bolstavägen – Lillåkersvägen – Högbackagatan – Backebergs sportfält – Hindersbölevägen – Örtvägen –
    Lemlandsvägen och kör sedan Kalmsta och Kalmarnäs som i dag.
  - Alla 20 Östraturer kör via Hindersböle, även de fem skolturerna. Skolturerna kör från Strandnäs skola direkt
    upp på Godbyvägen.
- **UA Kjell 2 – Skolturerna görs separata (åtgärd 1 + 2):** som Kjell 1, men Östras fem skolturer via Strandnäs
  skola kör som i dag (Strandnäs skola – Nabben – Kalmsta). Bara de övriga 15 Östraturerna kör via Hindersböle.
  - **Skillnaden mot Kjell 1 gäller bara skolturerna.** I Kjell 1 blir de 31 minuter och hinner inte runt på en
    halvtimme. I Kjell 2 behåller de dagens 28 minuter.
  - Priset är att Hindersböle får 15 i stället för 20 Östraturer per vardag.
- **UA Kjell 3 – Västra linjen kör ut via Strandgatan (åtgärd 1 + 2 + 3):** som Kjell 2, och dessutom:
  - Norra kör direkt ut på Österleden till östra rondellen och slipper Polishuset – Vedhuggsvägen.
  - Västra tar över Norras början: Polishuset – Strandgränd – Musikinstitutet – Vedhuggsvägen – Sjukhuset till Sviby
    bro, och sedan hem som i dag.
  - Hållplatserna på Västra utfarten (Ålandsplan, Tekniska verken, Västra macken) trafikeras då bara söderut.
- **I alla tre utgår Vikingagränd.** Hållplatsen ligger söder om Maxinge, mellan Nya Godbyvägen och Godbyvägen.
  Norra kommer ned Nya Godbyvägen direkt till Maxinge, och Östra svänger av från Godbyvägen öster om hållplatsen.

![Principskiss UA Kjell 1](../output/kartor/skiss_kjell1.png)

*Principskiss UA Kjell 1 – Östra linjen tar Hindersböleslingan. Ej skalenlig.*

![Principskiss UA Kjell 2](../output/kartor/skiss_kjell2.png)

*Principskiss UA Kjell 2 – Skolturerna görs separata. Östras skolturer kör som i dag (streckat). Ej skalenlig.*

![Principskiss UA Kjell 3](../output/kartor/skiss_kjell3.png)

*Principskiss UA Kjell 3 – Västra linjen kör ut via Strandgatan. Ej skalenlig.*

**Körtider.** Beräkningen bygger på beställarens körtidsbedömning, som läggs på dagens tidtabelltid. Väglängden är
räknad längs gatunätet (OSRM).

*Tabell. Tidtabelltid och längd per varv.*

| Linje | I dag | Kjell 1 | Kjell 2 | Kjell 3 | Längd |
|---|---|---|---|---|---|
| Norra | 26 min | 30 min | 30 min | 28 min | +3,2 km (Kjell 3: +3,0) |
| Östra via Hindersböle | 23 min | 28 min | 28 min | 28 min | +2,8 km |
| Östra skolturer | 28 min | 31 min | 28 min (som i dag) | 28 min (som i dag) | Kjell 1: +2,2 km |
| Västra | 27 min | 27 min | 27 min | 28 min | Kjell 3: +0,4 km |
| Södra | 23 min | 23 min | 23 min | 23 min | – |

**Resultat.**

- **Omlopp med dagens avgångstider:**
  - Kjell 1 kräver 7 bussar (+2). Norra på 30 minuter hinner inte tillbaka till Södras avgång en halvtimme senare,
    och skolturerna på 31 minuter hinner inte tillbaka till Västras avgång.
  - Kjell 2 kräver 6 bussar (+1). Bara Norra-problemet finns kvar.
  - **Kjell 3 ryms med dagens 5 bussar och dagens avgångstider**, eftersom alla linjer är högst 28 minuter. Tre
    vändningar blir dock kortare än rekommenderat (som kortast 1 minut).
- **Omlopp med justerade avgångstider (figur 4.27):** beställaren tillåter att avgångstiderna ändras för att minimera
  antalet bussar (2026-12-08). Norra/Södra följer dagens omlopp med minst 2 minuters vändtid, och blocket mitt på
  dagen behålls (ett omlopp kör Norra/Södra samlat, det andra får ett långt uppehåll). Västra/Östra får avgå högst
  15 minuter senare. Alla tre förslagen ryms då med **dagens 5 bussar**:
  - **Kjell 1:** Södra avgår 2 minuter senare (:22/:52). Några Västra/Östra-turer avgår 3–4 minuter senare kring
    skolturerna, och 11 vändningar blir kortare än rekommenderat.
  - **Kjell 2:** Södra avgår 2 minuter senare, och nästan alla Västra- och Östraturer avgår 2 minuter senare. Bara
    2 vändningar blir kortare än rekommenderat.
  - **Kjell 3:** Norra och Södra går som i dag. Nästan alla Västra- och Östraturer avgår 3 minuter senare, så att
    alla vändningar blir minst 2 minuter.
- **Kostnad:** +124 (Kjell 1), +113 (Kjell 2) och +117 (Kjell 3) fordonskm per vardag, cirka +32 700, +29 700
  respektive +30 700 per år, utan fler fordon.
- **Restid för dagens resenärer:** +411, +355 respektive +379 resenärsminuter per vardag. De största förlusterna är
  Centrum – Maxinge och resorna från Vikingagränd, som får gå till Maxinge eller Bo-Bil. Centrum – Maxinge tar 15
  (Kjell 1 och 2) respektive 13 minuter (Kjell 3) i stället för 8, eftersom bussen kör via kyrkbyn först. Centrum –
  Jomala kyrka tar 10 respektive 8 minuter. Resor till och från kyrkbyn finns inte i stadstrafikens data och ingår
  inte.
- **Turtäthet:** 23 invånare vid Vikingagränd förlorar hållplatsen inom 400 m.
  - Kjell 1 och 2: cirka 660 invånare får bättre och 460 sämre turtäthetsklass.
  - Kjell 3: cirka 840 bättre och 480 sämre.
  - Sämre får bland andra boende vid Hindersböle, som får Östra i stället för både Norra och Östra (i Kjell 2 och 3
    bara 15 turer). I Kjell 3 gäller det också boende längs Västra utfarten, som bara får södergående stadstrafik.

**Täckningsgrad per befolkningsgrupp.** Andelen av befolkningen i hela utredningsområdet (17 697 invånare i
befolkningsrutorna) som har en hållplats för stadstrafiken inom 400 m. Ålder och kön är fördelade jämnt inom varje
1 km-ruta. Kjell 1, 2 och 3 trafikerar samma hållplatser och ger därför samma täckning.

*Tabell. Andel av befolkningen nära stadstrafiken (hållplats inom 400 m), i dag och med UA Kjell 1–3.*

| | 0–14 år | 15–64 år | 65 år och äldre | Män | Kvinnor | Totalt |
|---|---|---|---|---|---|---|
| I dag | 62,1 % | 69,0 % | 75,3 % | 68,1 % | 70,6 % | 68,5 % |
| UA Kjell 1–3 | 64,0 % | 70,7 % | 77,2 % | 69,9 % | 72,4 % | 70,3 % |
| Förändring | +1,9 | +1,7 | +1,9 | +1,8 | +1,8 | +1,8 procentenheter |

- **Netto +316 invånare** får stadstrafik inom 400 m (12 123 → 12 439). 340 tillkommer längs Godbyvägen och i Jomala
  kyrkby (Strandnäs hotell, Bo-Bil, Dalkarbyvägen, Vikingahallen, Jomala församlingshem och Jomala kyrka), varav cirka
  56 barn 0–14 år. 24 invånare vid Vikingagränd förlorar stadstrafiken.
- **Barn 0–14 år** har lägst täckning både i dag och efter, men ökar lika mycket som övriga grupper.
- Hållplatserna längs Godbyvägen trafikeras redan i dag av landsbygdslinjerna 1–4. Räknas all busstrafik är
  vinsten därför mindre; ökningen gäller stadstrafiken med halvtimmestrafik.

*Tabell. UA Kjell 1, 2 och 3 (typvardag).*

| | UA Kjell 1 – Östra tar Hindersböleslingan | UA Kjell 2 – Skolturerna separata | UA Kjell 3 – Västra ut via Strandgatan |
|---|---|---|---|
| Norra / Östra / Västra, min per varv | 30 / 28 (skolturer 31) / 27 | 30 / 28 (skolturer 28) / 27 | 28 / 28 (skolturer 28) / 28 |
| Östraturer via Hindersböle | 20 | 15 | 15 |
| Fordon, dagens avgångstider | 7 (+2) | 6 (+1) | **5 (±0)** |
| Fordon, justerade avgångstider | **5 (±0)** | **5 (±0)** | **5 (±0)** |
| Förskjutna avgångar | Södra 2 min; Västra/Östra 3–4 min kring skolturerna | Södra 2 min; Västra/Östra 2 min | Västra/Östra 3 min (eller inga) |
| Vändningar kortare än rekommenderat (justerade tider) | 11 | 2 | 0 |
| Fordonskm per vardag / år | +124 / cirka +32 700 | +113 / cirka +29 700 | +117 / cirka +30 700 |
| Centrum – Jomala kyrka / Centrum – Maxinge | 10 / 15 min | 10 / 15 min | 8 / 13 min |
| Restid dagens resenärer, resenärsminuter per vardag | +411 | +355 | +379 |
| Invånare med bättre / sämre turtäthetsklass | 658 / 463 | 658 / 461 | 839 / 475 |
| Förlorar hållplatsen inom 400 m (Vikingagränd) | 23 | 23 | 23 |

**Bedömning.** Alla tre stegen ger Jomala kyrkby linje Norra varje halvtimme utan fler bussar, till cirka +115–125
fordonskm per vardag (+9–10 %). Varje åtgärd gör upplägget robustare:

- Åtgärd 2 tar bort de för långa skolturerna, så att vändningarna går ihop.
- Åtgärd 3 kortar Norra till 28 minuter, så att dagens avgångstider kan behållas.

Kjell 3 är därför bäst. Det ger dessutom fler invånare bättre turtäthet än Kjell 1 och 2. Marginalerna är små, så
körtiderna på Godbyvägen – kyrkbyn och i Hindersböle bör provköras före genomförande. Nackdelarna är desamma i alla
tre: Centrum – Maxinge blir 5–7 minuter längre, Vikingagränd utgår och Hindersböle får färre turer.

![Figur 4.27](../output/kartor/kjell_omlopp.png)

*Figur 4.27. Omlopp i dag och med UA Kjell 1, 2 och 3 med justerade avgångstider. Skrafferat:
förlängd körtid; prickad ram: avgår senare än i dag.*

## 4.12 Systemeffekter per UA

Varje UA har prövats för sig mot dagens nät (figur 4.13 och 4.14). Täckningen gäller invånarna i
Mariehamn (14 821). UA 4 redovisas i tabell 4.4 och UA 5 i tabell 4.6 och 4.7.

*Tabell 4.3. Systemeffekter, i dag och med UA 1–3 för sig (★ = huvudalternativ). UA 4 redovisas i tabell 4.4.*

| | I dag | UA 1a alla turer (utesluten) | UA 1a ★ dagens tidtabell | UA 1b ★ dagens tidtabell | UA 2 ★ N2 | UA 3 ★ Bo-Bil |
|---|---|---|---|---|---|---|
| Turer via alternativet | – | 20 av 20 | 8 av 20 | 16 av 20 | 20 av 20 | 22 av 22 |
| Hållplats inom 400 m | 83,6 % | 84,8 % | 84,8 % | 84,8 % | 84,0 % | 83,4 % |
| Minst 15 avgångar per vardag | 81,0 % | 82,2 % | 81,0 % | 82,2 % | 81,4 % | 80,8 % |
| Minst 30 avgångar per vardag | 55,6 % | 55,6 % | 55,6 % | 55,6 % | 55,6 % | 55,9 % |
| Svag tillgänglighet (1–29 avg.) | 28,0 % | 29,2 % | 29,2 % | 29,2 % | 28,4 % | 27,6 % |
| Invånare med bättre / sämre turtäthetsklass | – | 178 / 0 | 178 / 0 | 178 / 0 | 58 / 0 | 44 / 24 |
| **Invånare med fler / färre avgångar inom 400 m** (avgångar per vardag) | – | **178 (+20) / 0** | **178 (+8) / 0** | **178 (+16) / 0** | **58 (+20) / 0** | **44 (+22) / 24 (−22)** |
| Invånare × avgångar per vardag, netto | – | +3 557 | +1 423 | +2 846 | +1 164 | +444 |
| Fordon | 5 | **6** | 5 | 5 | 5 | 5 |
| Fordonskilometer per vardag | 1 287 | 1 342 | 1 309 | 1 312 | 1 287 | 1 279 |
| Längre restid, befintliga resenärer (resenärsmin. per vardag) | – | 35 | 14 | 16 | 8 | 181 |

**Effekt: fler och färre avgångar × befolkning.** Turtäthetsklassen visar bara när invånarna byter klass.
Därför redovisas också effekten, dvs. hur antalet avgångar per vardag inom 400 m ändras för varje invånare:

> effekt = (avgångar efter − avgångar i dag) × invånare

Effekten räknas per 50 m-punkt och läggs ut som en utjämnad yta (gaussisk utjämning, 150 m), så att man ser
var vinnarna (grönt) och förlorarna (rött) bor. Hållplatserna färgas efter hur mycket antalet avgångar ändras i
procent (figur 4.16). Antalet avgångar är antalet unika turer som stannar inom 400 m.

- **Fler avgångar:** i UA 1b får 178 invånare vid Möckelö Strand ny 16 avgångar mer per vardag (UA 1a 8). I UA 2
  får 58 invånare vid N2 20 mer, och i UA 4 får 22 invånare vid flygplatsen 3 mer.
- **Färre avgångar i UA 3:** 24 invånare vid Vikingagränd får 22 avgångar färre. Samtidigt får 44 invånare vid
  Bo-Bil 22 fler, så att nettot blir positivt (+444 invånare × avgångar per vardag).
- **UA 5:** 125 invånare får fler avgångar, upp till 22 per vardag, och 11 invånare väster om Västra macken får
  16 färre. Nettot blir +1 765 invånare × avgångar per vardag. Med bara linje Norra rakt på får 28 invånare fler
  (+607) och ingen färre.

*Tabell 4.7. Systemeffekter av UA 5 (Mariehamn).*

| | I dag | UA 5 ★ dagens tidtabell | UA 5 variant: bara Norra rakt på |
|---|---|---|---|
| Västra-turer via svängen | – | 16 av 20 | 0 |
| Hållplats inom 400 m | 83,6 % | 83,6 % | 83,6 % |
| Minst 30 avgångar per vardag | 55,6 % | 56,0 % | 55,6 % |
| Svag tillgänglighet (1–29 avg.) | 28,0 % | 27,6 % | 28,0 % |
| Invånare med fler / färre avgångar inom 400 m | – | 125 (+22) / 11 (−16) | 28 (+22) / 0 |
| Invånare × avgångar per vardag, netto | – | +1 765 | +607 |
| Fordon | 5 | 5 | 5 |
| Fordonskilometer per vardag | 1 287 | 1 286 | 1 283 |
| Restid befintliga resenärer (resenärsmin. per vardag) | – | −8 | −21 |

I QGIS finns effekten i gruppen för varje UA:

- `b4_effekt`: effektytan som rutnät, grönt för vinnare och rött för förlorare, i invånare × avgångar per
  vardag och hektar;
- `b4_hallplatser_frekvens`: hållplatserna efter förändrat antal avgångar i procent, med etiketter som
  "Vikingagränd 22 → 0";
- `b4_avgangar_forandring`: de exakta 400 m-ytorna med antal avgångar och invånare (släckt från början).

![Figur 4.16](../output/kartor/b4_16_avgangar_forandring.png)

*Figur 4.16. Fler och färre avgångar inom 400 m per UA: förändrat antal avgångar × befolkning, utjämnad yta
(grönt fler, rött färre), och hållplatserna efter förändrat antal avgångar i procent. Till höger nere: invånare
i Mariehamn som får fler respektive färre avgångar.*

Förändringarna är lokala och syns bara i de berörda områdena (figur 4.14):

- **Möckelö Strand ny:** 178 invånare som i dag saknar hållplats får en med 16 avgångar per vardag (UA 1b) eller 8
  (UA 1a). Andelen med svag tillgänglighet ökar därför. Det är en förbättring:
  invånarna flyttar från *ingen hållplats* till *svag tillgänglighet*.
- **N2:** 58 invånare får en hållplats inom 400 m med 20 avgångar.
- **Bo-Bil:** 44 invånare lyfts till minst 30 avgångar per vardag, medan 23 invånare vid Vikingagränd förlorar
  hållplatsen inom 400 m.
- **Flygplatsen:** 21 invånare nära terminalen får en hållplats inom 400 m med 3 avgångar per vardag. Nyttan för
  flygresenärerna ingår inte, eftersom OD-matrisen saknar flygplatsen som målpunkt.
- **Svängen (UA 5):** invånarna kring Cedersvägen och Klintvägen har redan linje Norra inom 400 m vid Sjukhuset
  eller Västra utfarten. Därför förlorar ingen avgångar när Norra lämnar svängen, medan de som får Västra lyfts. Några
  få väster om Västra macken förlorar Västra-turerna där.

Förlusten för befintliga resenärer är störst i UA 3, cirka 181 resenärsminuter per vardag, eftersom resan
Centrum – Maxinge går runt den baklängesvända norra slingan. I övriga alternativ är den högst 35 resenärsminuter
per vardag, i det uteslutna alternativet med alla turer i UA 1a. Med höstens resande, cirka tre gånger sommarens, är restidsförlusterna större än i den
tidigare versionen men fortfarande små: högst cirka 4,5 minuter per berörd resa, och cirka 3 minuter i
huvudalternativen. Kostnaden (fordonskilometer och fordon) sammanfattas i kapitel 5.

![Figur 4.13](../output/kartor/b4_13_systemeffekter.png)

*Figur 4.13. Systemeffekter: invånare med bättre respektive sämre tillgänglighet för varje UA för sig
(UA 1a och 4 i flera driftformer; ★ = huvudalternativ). Nyckeltalen redovisas i tabellen ovan.*

![Figur 4.14](../output/kartor/b4_14_tackning_fore_efter.png)

*Figur 4.14. Turtäthet inom 400 m i dag och med alternativet, inzoomat per UA. Grön ram anger bättre och
röd ram sämre klass än i dag.*

## 4.13 Fortsatt arbete

Nästa leverans ska redovisa följande:

1. **Linje Västra.** Pröva tidtabellen mot verkliga körtider, särskilt Östras skolturer, som avgör vilka
   Västra-turer som ryms med förlängningarna. Undersök vändmöjligheten vid den nya hållplatsen (1a).
2. **Paret Norra ↔ Södra.** Reglering vid bytet Norra → Södra, med Södra som startar senare än pulsen, ger utrymme för linje Norra
   att nå Örtvägen. Pröva det tillsammans med Bo-Bil (3), alternativt i kombination med indragning av
   hållplatser på linje Södra enligt kapitel 3.
3. **Nordost.** En omläggning av linje Norra och Östra norr och nordost om centrum prövas för Lillåkersvägen,
   Solberget och Österkalmare, med och utan bibehållen puls.
4. **Dalkullavägen** på linje Västra konkurrerar om samma lilla tidsutrymme som Möckelö Strand och flygplatsen.
5. **Flygplatsen.** Kontrollera körtiden Posten – terminalen (restidsdata eller
   provkörning). Den avgör om alla tre flygturerna ryms (tabell 4.4). Stäm av de senarelagda Östra-turerna och de extra turerna
   (tabell 4.4b) med operatören, särskilt förarens rast i omlopp 204 mitt på dagen, och jämför morgon- och
   kvällsflyget med anropsstyrd trafik. Pröva vändmöjligheten vid terminalen.
6. **Svängen (UA 5).** Kontrollera operatörens 2 minuter med restidsdata eller provkörning, bedöm gångvägen
   från Cedersvägen till Västra utfarten och välj mellan Västra i svängen och bara Norra rakt på. Pröva UA 5
   tillsammans med UA 1b eller UA 4.

## 4.14 Osäkerheter

- **Omloppen** är operatörens, enligt påstigandedatan från hösten 2026, med beställarens rättelser av omlopp
  204, 205 och 208 och kvällens omlopp sammanslagna med dagens (avsnitt 4.1). Förarnas raster ingår inte. Driftformerna där omloppen byggs om (UA 2 och 3, dagens tidtabell) använder omlopp som är
  härledda ur tidtabellen.
- **Körtider för nya delsträckor** bygger på beställarens restider (Möckelö Strand: 2 minuter på den befintliga
  vägen, 1 minut på förlängningen) och på vägavstånd längs gatunätet (Bo-Bil, flygplatsen). Alla linjer och nya
  delsträckor är ruttade med OSRM (OpenStreetMap). Den befintliga vägen till Möckelö Strand ny är 1,37 km enligt
  OSRM, nästan exakt som i beställarens skiss (1,36 km). OSRM:s egna körtider redovisas för kontroll i `b4_ua.json`.
- **Vägdragningen** följer OSRM:s bilprofil. Där OSRM väljer en annan väg än bussen styrs rutten med via-punkter
  (lagret `00_viapunkter`; t.ex. linje Västra mellan Lönnhagsvägen och Norrgårdsvägen). Linje Norras busslänk mellan
  Doktorsvägen och Uppgårdsvägen är inte öppen för bilar och ritas rak (cirka 100 m).
- **Flygplatsen:** körvägen följer gatunätet (OSRM), men hållplatsens läge vid terminalen är uppskattat ur
  beställarens skiss, och bussens verkliga körtid är inte mätt. Med 6 minuters omväg ryms bara en av de tre
  flygturerna. Flygtiderna
  gäller vardagar i november 2026 och antas vara desamma alla vardagar; de ändras med flygbolagets
  tidtabell.
- **Svängen (UA 5):** körtidsvinsten är operatörens uppgift (2 minuter). Tidtabellen ger cirka 0,6 minuter, och
  med 1 minut blir effekten för resenärerna i stort sett noll. Antalet turer som ryms ändras inte.
- **Senarelagda Östra-turer (UA 4)** förutsätter att resenärer som byter till Östra 09:24, 15:44 och 17:44 kan vänta 4
  minuter längre. Effekten på bytesresor ingår inte i nätverksmodellen.
- **Normen för linjebyten** (Södra ↔ Norra, Östra ↔ Västra) bygger på beställarens uppgift och bör stämmas av mot
  operatörens omloppsplaner.
- **Påstigande och restider** bygger på den tvättade höstdatan (kapitel 1), som avser terminstid. Linje Järsö
  bygger på sommardata, men berörs inte av utredningsalternativen. Ingen data har korrigerats.
- **Hållplatslägena** för Möckelö Strand och N2 är indikativa. Befolkningen är jämnt fördelad inom varje
  1 km-ruta, så antalet invånare som får täckning beror på det exakta läget.
