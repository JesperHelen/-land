# 4 Justering av linjenätet

> **Status.** Delleverans i Fas B. Kapitlet redovisar dagens omlopp och de utredningsalternativ (UA) som
> beställaren valde ut efter granskningen av Fas A (2026-10-14), inklusive UA 4 om linje Västra till flygplatsen och
> UA 5 om svängen via Cedersvägen (operatörens förslag 2026-11-15), samt en
> analys av sammanslagna linjer. Varje UA prövas **för sig** i flera driftformer. Kravet för en sammanslagen linje
> Västra–Östra har preciserats av beställaren 2026-10-15: varje varv Västra + Östra ska rymmas inom timmen med minst 5 minuter i
> centrum. Kapitlet är uppdaterat 2026-11-02 med den tvättade påstigandedatan från hösten 2026 och operatörens
> omlopp, som finns i samma underlag.
>
> - **Huvudalternativ (★):** den mest realistiska driftformen. Den visas på kartorna och i QGIS.
> - **Uteslutna:** driftformer som kräver fler bussar. De redovisas i tabellerna men får ingen karta.
>
> En sammanställning för beställaren finns i `PM_utredningsalternativ.md`.

> **Sammanfattning.** Stadstrafiken körs i dag med fem bussar. Förarna byter linje i centrum enligt en fast
> norm: Södra ↔ Norra och Östra ↔ Västra. Bussen som har kört linje Västra fortsätter alltså som linje Östra
> och tvärtom. Verifieringen utgår från operatörens omlopp, med beställarens rättelser (avsnitt 4.1). Linje Västra kan
> inte förlängas utan att Västra och Östra slås ihop till en genomgående linje Västra–Östra. Bussen
> fortsätter då som Östra efter en halv minut, och resenärer mellan Västra och Östra kan sitta kvar. Östra startar när Västra har
> kommit tillbaka. Det enda kravet är att varje varv Västra + Östra ryms inom 55 minuter, dvs. minst 5 minuter i
> centrum, och helst inom 50 minuter. I huvudalternativen startar Östra 0–2,5 minuter efter pulsen.
>
> Linjerna och utredningsalternativens körvägar följer gatunätet (OSRM, OpenStreetMap), och
> fordonskilometrarna är vägavstånd. Med den verkliga vägdragningen kör stadstrafiken 1 287 km per vardag.
>
> | UA | Huvudalternativ (★) | Turer | Fordon (fler?) | Fordonskm per vardag | Uteslutet |
> |---|---|---|---|---|---|
> | UA 1a – Möckelö Strand ny via dagens vägar (+4,5 min/tur) | Västra och Östra sammanslagna | 16 av 20 | 5 (nej) | +44 | Alla turer med dagens tidtabell (6 fordon) |
> | UA 1b – Möckelö Strand ny via förlängd Norrgårdsvägen (+2,5 min/tur) | Västra och Östra sammanslagna | 16 av 20 | 5 (nej) | +25 | – |
> | UA 2 – N2 på linje Östra (+0,5 min/tur) | Alla turer | 20 av 20 | 5 (nej) | ±0 | – |
> | UA 3 – Linje Norra via Bo-Bil, norra slingan baklänges (−0,3 min/tur) | Alla turer | 22 av 22 | 5 (nej) | −8 | – |
> | UA 4 – Linje Västra–Östra via flygplatsen (+5 min/tur) | Västra och Östra sammanslagna | 16 av 20 | 5 (nej) | +27 | Bara förlängning av Västra (6 fordon) |
> | UA 5 – Linje Västra via Cedersvägen, linje Norra rakt på Västra utfarten (Västra +2, Norra −2 min/tur) | Västra och Östra sammanslagna | 17 av 20 Västra-turer | 5 (nej) | −1 | – |
> | UA 6 – Linje Norra i båda riktningarna (kräver extra buss) | Norra även moturs, var 30:e minut | 22 turer till | 6 (ja, +1) | +257 | – |
> | UA 7 – Kvällstrafik efter efterfrågan | Norra åt båda hållen efter kl. 18 i stället för Västra | 3 turer flyttas | 5 (nej) | −3 | – |
> | UA 8 – Jomalapendeln, stadsbuss till Jomala kyrkby (kräver extra buss) | Pendel Centrum – Maxinge – Jomala kyrkby varje halvtimme | 30 turer | 6 (ja, +1) | +424 | – |
> | UA Kjell 1 – Norra till Jomala kyrkby via Polishuset, Östra via Hindersböle (kräver extra buss) | Alla turer, justerade avgångstider | 22 Norra + 20 Östra | 6 (ja, +1) | +135 | Dagens avgångstider (7 fordon) |
> | UA Kjell 2 – Norra till Jomala kyrkby via Österleden, Västra ut via Polishuset (kräver extra buss) | Alla turer, justerade avgångstider | 22 Norra + 20 Östra + 20 Västra | 6 (ja, +1) | +139 | Dagens avgångstider (7 fordon) |
> | UA Kjell 3 – som Kjell 2, Östras skolturer som i dag | Alla turer, justerade avgångstider | 22 Norra + 15 Östra + 20 Västra | 5 (nej) | +123 | Dagens avgångstider (7 fordon) |
>
> I UA 1a, 1b och 4 kör fyra Västra-turer som i dag, eftersom deras varv saknar marginal i operatörens omlopp:
>
> - Västra 07:50, 13:40 och 14:40 följs av Östras skolturer (28–29 minuter);
> - Västra 08:20 vänder direkt, utan uppehåll, till Östras skoltur 08:45.
>
> Övriga driftformer:
>
> - **UA 1a med dagens tidtabell:** 8 av 20 turer.
> - **UA 1b med alla turer:** ryms med fem bussar, men varven med Östras skolturer får bara 1,5–2,5 minuter i
>   centrum och uppfyller inte kravet.
> - **UA 4:**
>   - med dagens tidtabell 7 av 20 turer;
>   - med Solberget indragen ryms inga fler turer (16 av 20), bara mer tid i centrum, medan 49 invånare får 20
>     avgångar färre per vardag;
>   - **UA 4Y:** bara de 3 Västra-turer som når ett flyg (Västra 08:50, 15:10 och 17:10). Alla 3 ryms med Västra och Östra
>     sammanslagna och minst 5 minuter i centrum, utan att Solberget dras in;
>   - **flygen (tider från beställaren 2026-11-15):** dagens Västra-turer når tre av sex flyg (avgångarna 11:00 och
>     17:10 och ankomsten 16:45). Avgången 07:15 och ankomsterna 10:35 och 21:35 kräver extra turer, +44
>     fordonskm per vardag för alla tre, som körs av befintliga fordon (inga fler fordon).
> - **UA 5:** med dagens drift ryms 16 av 20 Västra-turer via svängen, alltså utan att Västra och Östra slås ihop. Linje Norra får
>   6 minuter i centrum i stället för 4 vid alla byten Norra → Södra. Varianten med bara linje Norra rakt på (svängen utan
>   buss) ger samma vinst för Norra utan att belasta Västra.
>
> **Effekter:**
>
> - **Möckelö Strand ny (UA 1a eller 1b):** 178 invånare får en hållplats inom 400 m, och andelen i Mariehamn
>   ökar från 83,6 till 84,8 %.
> - **N2 (UA 2):** 58 invånare får en hållplats inom 400 m.
> - **Bo-Bil (UA 3):** 44 invånare får minst 30 avgångar per vardag, medan 23 invånare vid Vikingagränd förlorar
>   hållplatsen.
> - **Flygplatsen (UA 4):** 21 invånare nära flygplatsen får en hållplats inom 400 m.
> - **Svängen (UA 5):** ingen förlorar hållplatsen inom 400 m. 125 invånare får fler avgångar och 62 lyfts till
>   minst 30 avgångar per vardag, medan 11 invånare väster om Västra macken får 17 färre, eftersom linje Västra inte
>   längre stannar där. Svängen har i dag cirka 1 påstigande per vardag.
> - **Fler och färre avgångar (figur 4.16):** i UA 1a och 1b får 178 invånare 16 avgångar mer per vardag inom
>   400 m, i UA 2 får 58 invånare 20 mer, i UA 4 får 22 invånare 16 mer och i UA 5 får 125 invånare upp till 22
>   mer. Färre avgångar ger UA 3, där 24 invånare vid Vikingagränd får 22 färre medan 44 vid Bo-Bil får 22 fler,
>   och UA 5, där 11 invånare får 17 färre.
> - **Genomgående linje Västra–Östra:** resor mellan Västra- och Östra-området slipper bytet i centrum. Med höstens resande
>   gäller det cirka 1,5 resor per vardag, och effekten ingår i restiderna.
> - **Påstigande (höst 2026):** den nya hållplatsen i Möckelö Strand beräknas få 1,5–6,5 påstigande per vardag
>   och N2 2,2–11,8.
>
> UA 1a, 1b, 4 och 5 använder samma tidsutrymme på linje Västra. Två av dem ryms inte tillsammans inom kravet utan
> fler bussar. UA 5 i varianten med bara linje Norra rakt på påverkar inte linje Västra.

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
4. **Sammanslagning (UA på linje Västra):** Västra och Östra slås ihop till en genomgående linje (avsnitt 4.5). Operatörens
   omlopp ligger fast, så att varje Västra-tur fortsätter som den tur som samma buss kör i dag. Bussen fortsätter efter
   0,5 minut, och Östra flyttas så att den startar när Västra har kommit tillbaka. Övriga avgångstider ligger fast.
5. **Kravet för linje Västra–Östra (beställaren 2026-10-15):** varje varv, dvs. Västra-turen och Östra-turen, ska rymmas inom
   55 minuter, så att det blir minst 5 minuter i centrum per timme, och helst inom 50 minuter. Tiden i centrum är genomgången Västra → Östra plus regleringen
   före bussens nästa avgång. Kravet tillämpas på alla driftformer för UA på linje Västra, även med dagens tidtabell.
   Varv som redan i dag har mindre marginal godtas oförändrade. I operatörens omlopp gäller det Västra 07:50 följd av
   Östras skoltur 08:20 (4 minuter).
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

*Principskiss UA 1. Linje Västra till Möckelö Strand ny via dagens vägar (UA 1a, fram och tillbaka) eller via förlängd Norrgårdsvägen (UA 1b, streckad), med Västra och Östra sammanslagna. Ej skalenlig.*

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

*Tabell 4.1. UA 1a och UA 1b – effekter och verifiering mot dagens omlopp (★ = huvudalternativ).*

| | UA 1a – dagens vägar | UA 1b – förlängd Norrgårdsvägen, slinga |
|---|---|---|
| Körtid per tur | +4,5 min | +2,5 min (känslighet +3,5) |
| **Västra och Östra sammanslagna** | **★ 16 av 20 turer, 5 bussar** | **★ 16 av 20 turer, 5 bussar** (känslighet: 16 av 20) |
| Minsta tid i centrum i de ändrade varven (krav 5 min) | 5,5 min | 7,5 min (känslighet 6,5) |
| Östra-turer som avgår senare än i dag | 14, 2 min efter pulsen | inga (känslighet: 14, 1 min) |
| Västra-turer som kör som i dag | 07:50, 08:20, 13:40, 14:40 | 07:50, 08:20, 13:40, 14:40 |
| Alla 20 turer, dagens tidtabell | 6 bussar – **utesluten** (kräver ett fordon till) | 5 bussar, men 1,5–2,5 min i centrum i varven med Östras skolturer – uppfyller inte kravet |
| Dagens tidtabell, de turer som ryms | 8 av 20 | 16 av 20 (samma som sammanslagna) |
| **Kostnad: fordonskm per vardag (per år)** | **+44 km (cirka +11 500)** | **+25 km (cirka +6 500)** |
| **Kostnad: fler fordon** | **Nej, 5 som i dag** (alla turer: +1, utesluten) | **Nej, 5 som i dag** |
| Invånare som får hållplats inom 400 m | 178 | 178 |
| Avgångar vid nya hållplatsen | 16 per vardag | 16 per vardag |
| Invånare med fler / färre avgångar inom 400 m | 178 (+16) / 0 | 178 (+16) / 0 |
| Uppskattat påstigande (höst 2026) | 1,5–6,5 per vardag | 1,5–6,5 per vardag |
| Restid, befintliga resenärer | +25 resenärsminuter per vardag | +12 resenärsminuter per vardag |

Restiden för befintliga resenärer är netto: omvägen för genomresande på linje Västra, cirka 8 resor per vardag, minus
vinsten för resor mellan Västra och Östra som slipper bytet (cirka 3 resenärsminuter per vardag).

**Bedömning.**

- **UA 1a, alla turer med dagens tidtabell – utesluten:** kräver ett sjätte fordon.
- **UA 1a med dagens tidtabell:** ryms bara på 8 turer.
- **UA 1a ★ med Västra och Östra sammanslagna (huvudalternativ):** 16 av 20 turer ryms med fem bussar (avsnitt 4.5,
  figur 4.9). Östra avgår då 2 minuter efter pulsen på 14 turer, och de ändrade varven har minst 5,5 minuter i
  centrum. Möckelö Strand ny kan alltså trafikeras redan med dagens vägar, utan fler bussar.
- **UA 1b ★ med Västra och Östra sammanslagna (huvudalternativ):** 16 av 20 turer ryms med fem bussar. Västra-turen kommer
  tillbaka en halv minut före Östras avgång, så Östra kan behålla pulsen, och varven har minst 7,5 minuter i centrum.
  Med alla 20 turer får varven med Östras skolturer bara 1,5–2,5 minuter i centrum.
- **Samma fyra turer kör som i dag i båda varianterna:**
  - Västra 07:50, 13:40 och 14:40 följs av Östras skolturer (28–29 minuter). De varven har redan i dag bara 4–5
    minuter i centrum.
  - Västra 08:20 vänder direkt till Östras skoltur 08:45. Varvet har 7 minuter i centrum, men med omvägen startar
    Östra 08:45 så mycket senare att det inte blir 5 minuter kvar (1a: 2,5 minuter, 1b: 4,5 minuter).
- **UA 1b med Solberget indraget på Östras skolturer 14:10 och 15:10:** då ryms även Västra 13:40 och 14:40, alltså 18
  av 20 turer. Varven blir dock 55,2 minuter, dvs. 4,8 minuter i centrum,
  strax under kravet på 5 minuter. Med "säg 5 minuter" som riktvärde är det en möjlig variant att pröva mot
  verkliga körtider. Solberget har cirka 16 påstigande per vardag (höst 2026).
- **Effekt:** båda varianterna ger 178 invånare en hållplats inom 400 m med 16 avgångar per vardag. Ingen får
  färre avgångar. Det beräknade påstigandet är 1,5–6,5 per vardag med höstens nivå.

UA 1a och UA 1b ger alltså lika många turer. Förlängningen av Norrgårdsvägen ger kortare omväg (2,5 i stället
för 4,5 minuter), större marginal i centrum och att Östra kan behålla pulsen, men den förutsätter en ny väg. För 1a
behövs en vändmöjlighet vid den nya hållplatsen.

![Figur 4.2](../output/kartor/b4_2_mockelo_karta.png)

*Figur 4.2. UA 1a och UA 1b – huvudalternativen. Linje Västra visas som del av den genomgående linjen Västra–Östra. Grönt
anger invånare som får bättre tillgänglighet och grått befolkning som
fortfarande saknar hållplats inom 400 m. Linjerna och den befintliga vägen följer gatunätet (OSRM), och
förlängningen (streckad) är schematisk eftersom vägen inte finns i dag.*

![Figur 4.3](../output/kartor/b4_3_mockelo_omlopp.png)

*Figur 4.3. Omlopp före och efter för UA 1a och UA 1b, alla driftformer (★ = huvudalternativ). Skrafferad del av en tur är tillagd körtid och prickad ram
anger att turen avgår senare än i dag. Rubriker i rött anger lösningar som kräver fler bussar eller inte
uppfyller kravet på 5 minuter i centrum per varv. Blå markering anger kort byte inom linjeparet.*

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

## 4.5 Sammanslagning av linjer

### 4.5.1 Princip – ett varv inom timmen

Bussarna växlar redan i dag mellan linjerna i paren Södra ↔ Norra och Östra ↔ Västra. Varje byte har i dag en egen reglering,
lika med linjens vändtid. Slås paret ihop till en genomgående linje fortsätter bussen direkt från A till B efter
0,5 minut, och regleringen tas en gång per varv. Kravet (beställaren) är att hela varvet A + B ryms inom timmen
med minst 5 minuter i centrum. Utrymmet för att förlänga A blir då det minsta av två tal:

- **varvet inom timmen:** 60 − 5 − körtiden för A − körtiden för B;
- **pulsen:** 30 − 0,5 − körtiden för A, om B ska avgå i pulsen. Flyttas B så att den startar när A har
  kommit tillbaka gäller bara varvet.

Om bytet skyltas som genomgående linje kan resenärerna dessutom sitta kvar på bussen.

*Tabell 4.2. Utrymme för förlängning per tur utan fler bussar (30 minuters turintervall, vanligt varv).*

| Linje (körtid) | Reglering ≥ 3 min vid varje byte | Genomgående, partnern i pulsen | Genomgående, partnern startar senare (varvet ≤ 55 min) |
|---|---|---|---|
| Norra (26 min), partner Södra | 1 min | 3,5 min | 6 min |
| Södra (23 min), partner Norra | 4 min | 6 min | 6 min |
| Västra (27 min), partner Östra | 0 min | 2,5 min | 5 min |
| Östra (23 min, skolturer 28–29), partner Västra | 4 min | 5 min | 5 min |

I varven med Östras skolturer finns inget utrymme alls för linje Västra: 27 + 28 minuter lämnar bara 5 minuter i
centrum, vilket är kravet.

**Behov.** Behovet har jämförts med de nio områden som enligt kapitel 3 kräver ändrad linjesträckning
(figur 4.8). Behövd tid per tur har beräknats som två gånger avståndet till närmaste körväg × 1,3 i
hastigheten 25 km/h plus 0,5 minuts uppehåll. För Möckelö Strand har beställarens restider via dagens vägar
(1a, 4,5 min) använts.

- **Ryms som genomgående linje med Östra i pulsen:** Solberget (linje Östra, cirka 5 min), Kalmsta (linje Östra, cirka
  4,5 min) och Solberget södra (linje Östra, cirka 4 min).
- **Ryms om partnerlinjen startar senare än pulsen:**
  - Möckelö Strand (linje Västra, 4,5 min, se avsnitt 4.5.2);
  - Dalkullavägen (linje Västra, 4,4 min).
- **Ryms inte:** Lillåkersvägen (linje Norra, 6,5 min), Österkalmare (linje Norra, 10 min) och Strömsnäs (linje Östra,
  10 min) kräver en större omläggning.

Utrymmet i ett par kan bara användas en gång, eftersom kravet gäller hela varvet. Förlängs linje Västra med 4,5
minuter finns bara 0,5 minut kvar för Östra. Tabellen gäller vanliga varv. I varven med Östras skolturer är utrymmet
mindre.

**Resor som kan bli direkta.** Skyltas bytet som genomgående linje kan resenärerna sitta kvar. För dagens
par ger det cirka 2,5 resor per vardag (Norra/Södra) respektive 1,5 (Västra/Östra), med höstens resande. Paret Södra/Östra skulle ge
flest, cirka 7 per vardag, men är inte ett av dagens par. Paren avgår från samma hållplatsläge i centrum
(Västra och Östra från läge 66202, Norra och Södra från läge 66201).

![Figur 4.8](../output/kartor/b4_8_sammanslagning.png)

*Figur 4.8. Sammanslagning av linjer. Till vänster områden utan hållplats inom 400 m. Uppe till höger
tidsutrymmet per linje (minuter per tur) i ett vanligt varv, med kravet 5 minuter i centrum per varv. Nere
till höger resor per vardag som kan bli direkta om bytet skyltas som genomgående linje.*

### 4.5.2 Västra och Östra sammanslagna – Möckelö Strand ny redan med dagens vägar?

Ett varv Västra → Östra → Västra tar 60 minuter, och två bussar kör varvet med 30 minuters förskjutning (figur 4.9). Kravet
är minst 5 minuter i centrum per varv.

- **I dag:** varvet består av Västra (27 min), byte (3 min), Östra (23 min) och byte (7 min), dvs. 10 minuter i centrum.
  Med Östras skolturer (28 min) blir det 5 minuter, och med skolturen 08:20 (29 min) 4 minuter. Avvikelserna i
  operatörens omlopp redovisas i avsnitt 4.1.
- **1a med dagens tidtabell:** Västra tar 31,5 minuter och kommer tillbaka 1,5 minut efter att Östra ska avgå. Bara 8 av
  20 turer ryms.
- **1a med Västra och Östra sammanslagna:** bussen fortsätter som linje Östra efter 0,5 minut. Östra avgår då 2 minuter efter
  pulsen, och varvet får 5,5 minuter i centrum. Det ryms.
- **1b med Västra och Östra sammanslagna:** Västra tar 29,5 minuter och hinner till Östras avgång i pulsen. Varvet får 7,5
  minuter i centrum.
- **Varv med Östras skolturer:** 1a ger 0,5 minut och 1b 2,5 minuter i centrum. Där kör Västra-turen som i dag.

Varje Västra-tur har prövats för sig med operatörens omlopp (b4_omlopp.py, figur 4.3). Resultatet:

- **Turer:** 16 av 20 Västra-turer kan trafikera Möckelö Strand ny med fem bussar, både i 1a och 1b. 07:50, 08:20,
  13:40 och 14:40 kör som i dag.
- **Östras avgångar (1a):** 14 av Östras 20 turer avgår 2 minuter senare än i dag, dvs. :22/:52 i stället för
  :20/:50 på förmiddagen och :12/:42 i stället för :10/:40 på eftermiddagen. I 1b avgår Östra som i dag.
- **Kostnad:** +44 fordonskm per vardag i 1a och +25 i 1b; inga fler fordon.

**Konsekvenser för resenärerna.** Resenärer som byter till linje Östra i pulsen får i 1a 2 minuter längre väntan,
och Östra kommer tillbaka till centrum 2 minuter senare. Östra når ändå centrum före nästa pulsavgång. Resenärer som åker
vidare från Västra till Östra kan sitta kvar. Nätverksmodellen räknar med det: resor mellan Västra- och Östra-området slipper
bytesstraffet. Med höstens resande gäller det cirka 1,5 resor per vardag, och restiden minskar med cirka 3
resenärsminuter per vardag (2,3 minuter per resa). Modellen räknar med en schablon för byten och fångar därför inte de 2 minuterna.

**Bedömning.** Ja – med Västra och Östra sammanslagna kan Möckelö Strand ny trafikeras redan med dagens vägar, på 16 av
20 turer och med dagens fem bussar. Förlängningen av Norrgårdsvägen (1b) ger inte fler turer, men den ger
följande:

- **Kortare omväg:** 2,5 i stället för 4,5 minuter per tur.
- **Större marginal:** minst 7,5 i stället för 5,5 minuter i centrum per varv.
- **Pulsen kvar:** Östra kan behålla sina avgångar i pulsen.

För 1a behövs en vändmöjlighet vid den nya hållplatsen.

![Figur 4.9](../output/kartor/b4_9_sammanslagning_vo.png)

*Figur 4.9. Sammanslagning av linje Västra och Östra: tidsbudget per varv med tiden i centrum mot kravet 5 minuter.*

## 4.6 UA 4 – Linje Västra–Östra via flygplatsen

**Introduktion.** Mariehamns flygplats har vardagar sex flyg till och från Stockholm-Arlanda och Åbo, men ingen
busslinje når terminalen i dag. Närmaste hållplats är Posten på Flygfältsvägen, cirka 800 m längs vägen från
terminalen. Där stannar linje Västra och landsbygdslinjerna 1 och 4. UA 4 leder linje Västra upp till terminalen.

![Principskiss UA 4](../output/kartor/skiss_ua4.png)

*Principskiss UA 4. Linje Västra via flygplatsen, med Västra och Östra sammanslagna. Ej skalenlig.*

- **Syfte:** kollektivtrafik till och från flyget. Resenären ska kunna vara på flygplatsen 2–1,5 timmar före
  avgång och åka därifrån cirka 30 minuter efter landning (beställaren).
- **I dag:** Posten har 24 avgångar per vardag och cirka 2 påstigande per vardag på linje Västra.
- **Prövas:**
  - alla Västra-turer via terminalen, med dagens tidtabell och med Västra och Östra sammanslagna;
  - med hållplatsen Solberget indragen;
  - bara de turer som når ett flyg (UA 4Y);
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

Dagens Västra-turer når alltså tre av sex flyg: avgångarna 11:00 och 17:10 och ankomsten 16:45. UA 4Y av linjen kör
till flygplatsen bara på dessa tre turer (Västra 08:50, 15:10 och 17:10).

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

**Solberget.** Hållplatsen Solberget på linje Östra ligger på en omväg. Dras den in kör bussen direkt mellan
grannhållplatserna, vilket sparar 1,6–2,5 minuter per Östra-tur. Det har prövats som ett sätt att få mer tid i
varvet Västra + Östra.

*Tabell 4.4. UA 4 – alla driftformer, verifiering mot dagens omlopp (★ = huvudalternativ).*

| Driftform | Turer via flygplatsen | Fordon | Fler fordon? | Minsta tid i centrum i de ändrade varven (krav 5 min) | Fordonskm per vardag |
|---|---|---|---|---|---|
| Alla turer, dagens tidtabell – **utesluten** | 20 av 20 | **6** | **Ja, +1** | – | +34 |
| Dagens tidtabell, de turer som ryms | 7 av 20 | 5 | Nej | 8 min | +12 |
| **★ Västra och Östra sammanslagna** | **16 av 20** | 5 | Nej | 5 min | +27 |
| Västra och Östra sammanslagna + Solberget indragen | 16 av 20 | 5 | Nej | 7,1 min | +27 |
| UA 4Y: flygturerna, dagens tidtabell | 0 av 3 | 5 | Nej | – | ±0 |
| **UA 4Y: flygturerna, Västra och Östra sammanslagna** | **3 av 3** | 5 | Nej | 5 min | +5 |
| UA 4Y: dito + Solberget indragen | 3 av 3 | 5 | Nej | 7,1 min | +5 |
| Extra turer för flygen 07:15, 10:35 och 21:35 (tabell 4.4b) | 3 extra turer | 5 | Nej | – | +44 |
| Känslighet 4 min, sammanslagna | 16 av 20 | 5 | Nej | 6 min | +27 |
| Känslighet 6 min, sammanslagna | 6 av 20 | 5 | Nej | 7 min | +10 |

**Resultat.**

- **Dagens tidtabell:** omvägen ryms inte. Alla turer kräver ett sjätte fordon, och utan extra fordon ryms bara
  7 av 20 turer.
- **Västra och Östra sammanslagna:** bussen fortsätter direkt som linje Östra, och Östra avgår 2,5 minuter efter pulsen. Då ryms
  16 av 20 turer, och de ändrade varven har minst 5 minuter i centrum, alltså precis kravet. Fyra turer ryms inte:
  - Västra 07:50, 13:40 och 14:40 följs av Östras skolturer: 32 + 28 minuter lämnar ingen tid i centrum;
  - Västra 08:20 vänder direkt till Östras skoltur 08:45 och skulle få 2 minuter.
- **Solberget indragen dessutom:** Östra 08:45 blir 2,2 minuter kortare, men Västra 08:20 ryms ändå inte. Indragningen
  ger alltså inga fler turer, bara mer tid i centrum (minst 7,1 minuter), medan 49 invånare runt Solberget får
  20 avgångar färre per vardag.
- **UA 4Y:** de tre flygturerna (Västra 08:50, 15:10 och 17:10) ryms med Västra och Östra sammanslagna, utan att Solberget
  dras in. Varven har minst 5 minuter i centrum, och Östra 09:20, 15:40 och 17:40 avgår 2,5 minuter efter pulsen.
  Med dagens tidtabell ryms ingen av dem.
- **Flygen:** huvudalternativet (16 av 20 turer) innehåller alla tre turer som når ett flyg. Både UA 4 ★ och
  UA 4Y når därmed tre av sex flyg; övriga tre kräver extra turer (tabell 4.4b).
- **Känslighet:** med 3–5 minuters omväg ryms samma 16 turer. Den beräknade omvägen, 5 minuter, ligger precis
  på gränsen med exakt 5 minuter i centrum. Med 5,5–7 minuter behöver Solberget dras in på en del Östra-turer (se
  känsligheten nedan).

**Känslighet – omvägens körtid och Solberget på utvalda turer (tabell 4.5).** Omvägens körtid är osäker,
eftersom bussens verkliga körtid till terminalen inte är mätt. Östra startar när Västra har kommit tillbaka, och fyra driftformer har prövats
för omvägar på 3–8 minuter:

- **A:** varvet Västra + Östra ≤ 55 minuter (kravet), Solberget kvar. Det är huvudalternativet.
- **B:** som A, men Solberget dras in på de Östra-turer där varvet annars inte ryms. Det gäller bara den Östra-tur som
  följer en Västra-tur via flygplatsen.
- **C:** varvet ≤ 50 minuter (helst), Solberget kvar.
- **D:** som C, men Solberget dras in där det behövs.

*Tabell 4.5. UA 4 – känslighet: turer via flygplatsen per omväg och driftform, alla 20 Västra-turer / UA 4Y:s 3
flygturer, fem bussar. "Östra startar efter pulsen" gäller driftform A och B.*

| Omväg per tur | Östra startar efter pulsen (högst) | A – varvet ≤ 55 min (krav), Solberget kvar | B – varvet ≤ 55 min, Solberget indraget där det behövs | C – varvet ≤ 50 min (helst), Solberget kvar | D – varvet ≤ 50 min, Solberget indraget där det behövs |
|---|---|---|---|---|---|
| 3 min | 0,5 min | 16 / 3 | 17 / 3 – Solberget indraget på Östra 08:45 | 6 / 1 | 6 / 1 |
| 4 min | 1,5 min | 16 / 3 | 17 / 3 – Solberget indraget på Östra 08:45 | 4 / 1 | 6 / 1 – Solberget indraget på 2 Östra-turer |
| **5 min (beräknad)** | **2,5 min** | **16 / 3** | 16 / 3 | 4 / 1 | 4 / 1 |
| 5,5 min | 3 min | 6 / 1 | 16 / 3 – Solberget indraget på 10 / 2 Östra-turer | 4 / 1 | 4 / 1 |
| 6 min | 3,5 min | 6 / 1 | 16 / 3 – Solberget indraget på 10 / 2 Östra-turer | 4 / 1 | 4 / 1 |
| 6,5 min | 4 min | 6 / 1 | 16 / 3 – Solberget indraget på 10 / 2 Östra-turer | 4 / 1 | 4 / 1 |
| 7 min | 4,5 min | 6 / 1 | 16 / 3 – Solberget indraget på 10 / 2 Östra-turer | 4 / 1 | 4 / 1 |
| 7,5 min | 5 min | 6 / 1 | 6 / 1 | 4 / 1 | 4 / 1 |
| 8 min | 5,5 min | 6 / 1 | 6 / 1 | 4 / 1 | 4 / 1 |

- **Upp till 5 minuters omväg** ryms 16 av 20 turer (UA 4Y 3 av 3) utan att Solberget dras in. Vid 5 minuter
  startar Östra 2,5 minuter efter pulsen och varven har exakt 5 minuter i centrum. Med upp till 4 minuter ryms
  dessutom Västra 08:20 om Solberget dras in på Östra 08:45.
- **Med 5,5–7 minuters omväg** behövs Solberget. Dras hållplatsen in på de Östra-turer som följer en Västra-tur via
  flygplatsen ryms fortfarande 16 av 20 turer (UA 4Y 3 av 3). Det gäller 10 Östra-turer (UA 4Y: Östra 09:20 och 15:40),
  och Östra-turen blir då 1,6–2,5 minuter kortare. Östra startar 3–4,5 minuter efter pulsen. Utan indragning (A) når
  bara Västra 17:10 flygplatsen, och flygen 11:00 och 17:10 går förlorade.
- **Solberget i B:** hållplatsen behålls med 10 av 20 avgångar (alla turer) eller 18 av 20 (UA 4Y). Ingen
  förlorar hållplatsen inom 400 m. Med alla turer får 49 invånare lägre turtäthetsklass (10 avgångar färre per
  vardag), vilket berör cirka 8 av Solbergets cirka 16 påstigande per vardag (höst 2026). Med UA 4Y byter ingen
  klass, och cirka 1,6 påstigande per vardag berörs.
- **Över 7 minuter** ryms bara 6 Västra-turer: de som följs av uppställning eller dagens slut (Västra 09:50, 10:20, 17:10
  och 20:40) och de som följs av Östras korta eftermiddagsturer (Västra 13:10 och 14:10).
- **Helst ≤ 50 minuter (C och D)** nås bara i varv där Östra-turen är kort (13:40 och 14:40, 20 minuter) eller
  bussen ställs upp efteråt. Dagens vanliga varv ligger redan på exakt 50 minuter.

Körtiden till terminalen bör därför mätas. Blir den högst 5 minuter behövs ingen indragning. Blir den
5,5–7 minuter är det rimligt att dra in Solberget bara på de Östra-turer som följer flygturerna (UA 4Y: Östra 09:20 och 15:40).
Solberget har fler resenärer under terminstid än vad sommardatan visade, så indragningen bör begränsas till
de turer där den verkligen behövs.

**Effekter.**

- **Täckning:** 21 invånare nära terminalen får en hållplats inom 400 m med 16 avgångar per vardag (UA 4Y 3).
  Ingen får färre avgångar.
- **Restid:** genomresande på linje Västra får cirka 5 minuter längre restid på de turer som kör via flygplatsen.
  Netto, med vinsten för resor mellan Västra och Östra som slipper bytet, blir det cirka 35 resenärsminuter per vardag
  (UA 4Y cirka 4).
- **Flygresenärerna:** OD-matrisen saknar flygplatsen som målpunkt, så nyttan för dem ingår inte i beräkningen.
- **Solberget (bara i varianten med indragning på alla turer):** 49 invånare får 20 avgångar färre per vardag,
  och 42 av dem förlorar hållplatsen inom 400 m. Hållplatsen har cirka 16 påstigande per vardag (höst 2026),
  vilket talar emot att dra in den på alla turer.

**Bedömning.**

- **Utesluten:** att bara förlänga linje Västra till flygplatsen. Med dagens tidtabell krävs en sjätte buss.
- **Det enda rimliga är en genomgående linje Västra–Östra:** Västra och Östra slås ihop, och Östra avgår upp till 2,5 minuter efter
  pulsen.
- **Huvudalternativ ★:** linje Västra–Östra via flygplatsen. 16 av 20 turer ryms med fem bussar, och Solberget behålls.
  Kostnaden är +27 fordonskm per vardag (cirka +7 200 per år), inga fler fordon.
  Huvudalternativet visas i figur 4.10.
- **UA 4Y:** samma linje, men bara de tre flygturerna (Västra 08:50, 15:10 och 17:10) går via flygplatsen. Alla tre
  ryms med kravet uppfyllt, och Solberget behålls. Kostnaden är +5 fordonskm per vardag, inga fler fordon.
- **Flygen:** både UA 4 ★ och UA 4Y når tre av sex flyg (avgångarna 11:00 och 17:10 och ankomsten 16:45). För
  alla sex flyg behövs tre extra turer, +44 fordonskm per vardag, som körs av befintliga fordon (tabell 4.4b).
  Den extra turen 10:50 för ankomsten 10:35 ryms i ett uppehåll i ett befintligt omlopp. Morgonflyget 07:15 och
  kvällsflyget 21:35 ligger utanför dagens trafikdygn och bör jämföras med anropsstyrd trafik.

Det som behöver beslutas är om en 2,5 minuter senare avgång för Östra är acceptabel (14 turer, i UA 4Y 3 turer), och
vilka av de tre flygen utanför dagens tidtabell som ska nås. Den verkliga körtiden till terminalen bör mätas
innan alternativet går vidare, eftersom den beräknade omvägen ligger precis på gränsen för kravet.
UA 4 konkurrerar om samma tidsutrymme som Möckelö Strand ny (UA 1a och 1b), eftersom båda förlänger linje Västra. Två
förlängningar av Västra ryms inte tillsammans inom kravet utan fler bussar. Hur UA kan kombineras prövas i ett senare
skede.

![Figur 4.10](../output/kartor/b4_10_ua4_karta.png)

*Figur 4.10. UA 4 – huvudalternativet: linje Västra–Östra (Västra och Östra sammanslagna) via flygplatsen.
Körvägen följer gatunätet (OSRM). Kartan visar bara huvudalternativet; övriga driftformer finns i tabell 4.4.*

![Figur 4.20](../output/kartor/b4_20_flygplatsen_zoom.png)

*Figur 4.20. UA 4 – flygplatsen inzoomad: linje Västra–Östra kör från Posten söderut till Flygfältsvägen, upp till
terminalen, vänder i slingan framför terminalbyggnaden och kör samma väg tillbaka förbi Posten mot Källarvägen.
Pilarna visar körriktningen.*

![Figur 4.11](../output/kartor/b4_11_flygplatsen_vo.png)

*Figur 4.11. UA 4: tidsbudget per varv Västra + Östra med tiden i centrum mot kravet 5 minuter.*

![Figur 4.12](../output/kartor/b4_12_flygplatsen_omlopp.png)

*Figur 4.12. Omlopp före och efter för UA 4, alla driftformer (★ = huvudalternativ). Skrafferad del är tillagd
körtid, svart prickad ram anger att turen avgår senare än i dag och ett svart streck i en Östra-tur anger kortare
körtid (Solberget indragen).*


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
  - linje Västra via svängen, med dagens drift och med Västra och Östra sammanslagna;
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

| Driftform | Västra-turer via svängen | Fordon | Fler fordon? | Minsta tid i centrum, ändrade varv Västra + Östra (krav 5 min) | Linje Norra i centrum | Fordonskm per vardag |
|---|---|---|---|---|---|---|
| Alla Västra-turer, dagens drift | 20 av 20 | 5 | Nej | 2 min – ryms inte | 4 → 6 min | −1 |
| Dagens drift, de turer som ryms | 16 av 20 | 5 | Nej | 8 min | 4 → 6 min | −1 |
| **★ Västra och Östra sammanslagna** | **17 av 20** | 5 | Nej | 5 min | 4 → 6 min | −1 |
| Känslighet 1 min, sammanslagna | 17 av 20 | 5 | Nej | 6 min | 4 → 5 min | −1 |
| Variant: bara linje Norra rakt på, svängen utan buss | 0 | 5 | Nej | – (Västra oförändrad) | 4 → 6 min | −4 |

**Omlopp (figur 4.18).**

- **Linje Norra** får 6 minuter i centrum i stället för 4 vid alla 20 byten Norra → Södra. Det är 0,7 timmar mer
  reglering per vardag, med samma bussar och samma tidtabell för Södra. Det är den stora vinsten med alternativet:
  en försening på Norra sprids inte lika lätt vidare till Södra.
- **Linje Västra och Östra sammanslagna (★):** 17 av 20 Västra-turer ryms via svängen. Västra 07:50, 13:40 och 14:40 följs av
  Östras skolturer och kör rakt som i dag. Västra 08:20 ryms om Östra 08:45 avgår 2,5 minuter senare. Med 1 minuts körtid
  ryms samma 17 turer, och Östra 08:45 avgår 1,5 minut senare.
- **Dagens drift (Västra och Östra var för sig):** 16 av 20 Västra-turer ryms via svängen, och då kör även Västra 08:20 rakt.
  UA 5 kräver alltså inte att Västra och Östra slås ihop, till skillnad från UA 1a, 1b och 4.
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
  längre stannar där och de redan har linje Norra inom 400 m. Effekten är netto +1 837 invånare × avgångar per vardag.
- **Svängens hållplatser** (Stenhuggarvägen, Cedersvägen och Klintvägen) får 17 Västra-turer i stället för 22 Norra-turer,
  och Västra macken får 22 Norra-turer i stället för 17 Västra-turer. Vid Västra 07:50, 13:40 och 14:40 kör ingen buss
  svängen, och resenärerna får gå till Västra utfarten.
- **Restid:** cirka 4 resenärer per vardag åker genom svängen på linje Norra och sparar 2 minuter. Netto blir det
  cirka 9–10 resenärsminuter kortare restid per vardag, inklusive resor mellan Västra och Östra som slipper bytet. Med
  1 minuts körtid är effekten i stort sett noll (+2 resenärsminuter).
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

- **Huvudalternativ ★:** linje Västra via Cedersvägen med Västra och Östra sammanslagna. 17 av 20 Västra-turer kör svängen,
  och alternativet ryms med fem bussar. Med dagens drift ryms 16 av 20 utan sammanslagning.
- **Den stora vinsten är linje Norras robusthet:** 2 minuter mer reglering i varje varv Norra → Södra, utan fler bussar.
  Kostnaden för resenärerna är försumbar, eftersom svängen har cirka ett påstigande per vardag.
- **Varianten med bara linje Norra rakt på** ger samma vinst för Norra utan att belasta Västra. Ingen förlorar hållplatsen
  inom 400 m och ingen får färre avgångar. Den bör övervägas om gångvägen till Västra utfarten bedöms acceptabel.
- **Konflikt med UA 1a, 1b och 4:** UA 5 lägger 2 minuter på linje Västra och konkurrerar om samma tidsutrymme.
  Tillsammans med UA 4 blir tillägget cirka 7 minuter. Enligt tabell 4.5 kräver det att Solberget dras in på
  en del Östra-turer. Varianten med bara linje Norra rakt på konkurrerar inte med de andra alternativen.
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

**Introduktion.** Beställaren har skissat hur Jomala kyrkby kan få stadstrafik med i stort sett dagens trafikkoncept
(Excelfilen "Förslag Jomala", förslag A och B, och PM:et "Att nå Jomala kyrkby" med åtgärd 1–3 och egna
körtidsbedömningar). Ingen hållplats utgår i något av förslagen.

- **Norra (åtgärd 1):** kör Godbyvägen norrut via Bo-Bil till Jomala kyrkby och tillbaka på Nya Godbyvägen söderut
  till Maxinge – Hjortronstigen – Doktorsvägen (motsatt riktning mot i dag) – Sjukhuset – Yrkesgymnasiet – Centrum.
- **Östra (åtgärd 1):** tar över Norras slinga på väg ut: Nabben – Godbyvägen – Vikingagränd – Bolstavägen –
  Lillåkersvägen – Högbackagatan – Backebergs sportfält – Hindersbölevägen – Örtvägen – Lemlandsvägen – Kalmsta.
- **UA Kjell 1 (förslag A, åtgärd 1):** Norra kör som i dag ut via Polishuset – Strandgränd – Musikinstitutet –
  Vedhuggsvägen och därifrån Godbyvägen norrut. Alla Östraturer kör via Hindersböle; skolturerna kör från Strandnäs
  skola direkt upp på Godbyvägen.
- **UA Kjell 2 (förslag B, åtgärd 1 och 3):** Norra kör Österleden direkt upp på Godbyvägen. Västra kör ut via
  Polishuset – Strandgränd – Musikinstitutet – Vedhuggsvägen – Sjukhuset till Sviby bro och hem som i dag, så
  hållplatserna på Västra utfarten (Ålandsplan, Tekniska verken, Västra macken) trafikeras bara söderut.
- **UA Kjell 3 (åtgärd 1, 2 och 3):** som Kjell 2, men Östras fem skolturer via Strandnäs skola går som i dag; bara
  övriga 15 Östraturer kör via Hindersböle.

![Principskiss UA Kjell 1](../output/kartor/skiss_kjell1.png)

*Principskiss UA Kjell 1. Norra till Jomala kyrkby via Polishuset; Östra via Vikingagränd och Hindersböle. Ej
skalenlig.*

![Principskiss UA Kjell 2](../output/kartor/skiss_kjell2.png)

*Principskiss UA Kjell 2. Norra till Jomala kyrkby via Österleden; Västra ut via Polishuset och Sjukhuset; Östra via
Hindersböle. Ej skalenlig.*

![Principskiss UA Kjell 3](../output/kartor/skiss_kjell3.png)

*Principskiss UA Kjell 3. Som Kjell 2, men Östras skolturer kör som i dag (streckat). Ej skalenlig.*

**Körtider – jämförelse med beställarens bedömning.** Tilläggen har räknats med samma modell för den nya sträckningen
och den som ersätts (OSRM per hållplatspar, × 1,05 + 0,3 min per uppehåll) och lagts på dagens tidtabelltid.
Stadsdelsträckor är kalibrerade per linje mot dagens tidtabell; landsvägen norr om Bo-Bil är inte kalibrerad.

*Tabell. Tidtabelltid per varv och längd: beställarens bedömning och vår beräkning.*

| Linje | I dag | Beställaren | Vår beräkning | Skillnad |
|---|---|---|---|---|
| Norra via Polishuset (Kjell 1) | 26 min | 30 min, 15,1 km | 32,8 min (+6,8), 14,9 km | +2–3 min |
| Norra via Österleden (Kjell 2, 3) | 26 min | 28 min, 14,9 km | 30,8 min (+4,8), 14,7 km | +2–3 min |
| Östra via Hindersböle | 23 min | 28 min, 14,8 km | 30,6 min (+7,6), +3,3 km | +2–3 min |
| Östra skolturer via Hindersböle (Kjell 1, 2) | 28 min | 31 min | 35,3 min (+7,3) | +4 min |
| Västra ut via Polishuset (Kjell 2, 3) | 27 min | 28 min, 13,2 km | 29,2 min (+2,2), 13,2 km | +1 min |
| Södra | 23 min | 23 min | 23 min | – |

- **Längderna stämmer väl.** Norra blir cirka 3 km längre och Västra 0,1–0,4 km längre i båda beräkningarna. För Östra
  ger vår beräkning 3,3 km mer i stället för 1,9 km: själva slingan Vikingagränd – Lemlandsvägen är drygt 2 km, och
  vägen upp på Godbyvägen och tillbaka till Kalmsta blir 1,1 km längre än den bit av Lemlandsvägen som försvinner.
- **Körtiderna stämmer i storleksordning men är 2–3 minuter längre i vår beräkning för Norra och Östra.**
  - Norra: slingan kyrkbyn – Maxinge (5,9 km) tar 11 minuter i vår modell mot beställarens 10, med sex uppehåll och
    vändningen vid kyrkan. Sträckan Vedhuggsvägen – Strandnäs hotell – Bo-Bil i tätort tar ytterligare cirka 3
    minuter.
  - Norra via Österleden blir cirka 2 minuter snabbare än via Polishuset i båda beräkningarna.
  - Östra: beställaren antar att Godbyvägen norrut tar lika lång tid som den bit av Lemlandsvägen som försvinner. I
    vår modell kostar den omvägen netto cirka 2 minuter.
  - Skolturerna: genvägen från Strandnäs skola direkt upp på Godbyvägen sparar bara några tiondelar av en minut i
    modellen, inte 2 minuter.
  - Västra: lika lång tid enligt tidtabellens tider på delsträckorna och 2–3 minuter längre i modellen (två fler
    uppehåll). Beställarens +1 minut ligger däremellan.
- **Vad skillnaden betyder:** med beställarens tider är alla linjer i Kjell 3 högst 28 minuter, och Kjell 3 ryms med
  dagens 5 bussar och dagens avgångstider. Med våra tider blir Västra + Östra cirka 60 minuter per varv, och då ryms
  inte paret på två bussar utan att avgångstiderna justeras.

**Resultat.**

- **Omlopp med dagens avgångstider:** alla tre förslagen kräver 7 bussar (+2) med våra körtider. Med beställarens
  körtider kräver Kjell 1 7, Kjell 2 6 och Kjell 3 5 bussar.
- **Omlopp med justerade avgångstider (figur 4.27):** beställaren tillåter att avgångstiderna ändras för att minimera
  antalet bussar (2026-12-08). Norra/Södra följer dagens omlopp med minst 2 minuters vändtid, och blocket mitt på
  dagen behålls (ett omlopp kör Norra/Södra samlat, det andra får ett långt uppehåll). Södra avgår 3–5 minuter efter
  Norra. Västra/Östra får avgå högst 15 minuter senare än i dag, och omloppen byggs om med minsta antal bussar.
  En lösning där förskjutningen växer under dagen godtas inte.
  - **Kjell 1 och 2 kräver 6 bussar (+1).** Västra (27–29 min) plus Östra (31 min, skolturer 35 min) blir längre
    än en timme, så paret behöver en tredje buss.
  - **Kjell 3 ryms med 5 bussar**, eftersom skolturerna inte förlängs. Det är dock mycket tätt: Västra och Östra
    förskjuts i medel 3–6 minuter (högst cirka 14), och 18 vändningar blir kortare än rekommenderat.
  - Med beställarens körtider ryms alla tre med 5 bussar och högst 4 minuters förskjutning.
- **Kostnad:** +135 (Kjell 1), +139 (Kjell 2) och +123 (Kjell 3) fordonskm per vardag, cirka +35 400, +36 400
  respektive +32 600 per år.
- **Restid för dagens resenärer:** +524, +562 respektive +392 resenärsminuter per vardag. Den största förlusten är
  Centrum – Maxinge, som tar 15–17 i stället för 8 minuter, eftersom bussen kör via kyrkbyn först. Centrum – Jomala
  kyrka tar 10–11 minuter. Resor till och från kyrkbyn finns inte i stadstrafikens data och ingår inte.
- **Turtäthet:** ingen förlorar hållplatsen inom 400 m.
  - Kjell 1: cirka 890 invånare får bättre och 440 sämre turtäthetsklass.
  - Kjell 2 och 3: cirka 1 050 bättre och 450 sämre. Sämre får bland andra boende vid Hindersböle (Östra i stället
    för Norra och Östra, i Kjell 3 bara 15 turer) och längs Västra utfarten (bara södergående stadstrafik).

*Tabell. UA Kjell 1, 2 och 3 (typvardag, våra körtider).*

| | UA Kjell 1 | UA Kjell 2 | UA Kjell 3 |
|---|---|---|---|
| Norra / Östra / Västra, min per varv | 32,8 / 30,6 / 27 | 30,8 / 30,6 / 29,2 | 30,8 / 30,6 (skolturer 28) / 29,2 |
| Fordon, dagens avgångstider | 7 (+2) | 7 (+2) | 7 (+2) |
| Fordon, justerade avgångstider | **6 (+1)** | **6 (+1)** | **5 (±0)** |
| Fordon med beställarens körtider (dagens / justerade avgångstider) | 7 / 5 | 6 / 5 | 5 / 5 |
| Fordonskm per vardag / år | +135 / cirka +35 400 | +139 / cirka +36 400 | +123 / cirka +32 600 |
| Centrum – Jomala kyrka / Centrum – Maxinge | 11 / 17 min | 10 / 15 min | 10 / 15 min |
| Restid dagens resenärer, resenärsminuter per vardag | +524 | +562 | +392 |
| Invånare med bättre / sämre turtäthetsklass | 885 / 438 | 1 065 / 451 | 1 021 / 451 |

**Bedömning.** Beställarens körtidsbedömningar stämmer i storleksordning med våra, men är 2–3 minuter för låga för
Norra och Östra. Det avgör om förslagen ryms i dagens halvtimmespuls. Kjell 3 är det mest genomarbetade förslaget:
kortast körtider, minst fordonskm och minst restidsförlust, och det är det enda som ryms med dagens fem bussar även
med våra körtider – men bara med justerade avgångstider och mycket korta vändningar på Västra/Östra. Det behöver
verifieras med provkörning eller restidsmätning av Godbyvägen – kyrkbyn och Hindersböleslingan innan förslaget kan
sägas rymmas. Faller körtiderna ut som i vår beräkning är en sjätte buss den robusta lösningen. Nackdelarna är
desamma i alla tre: Centrum – Maxinge blir 7–9 minuter längre, och Hindersböle och Västra utfarten får färre turer.

![Figur 4.27](../output/kartor/kjell_omlopp.png)

*Figur 4.27. Omlopp i dag och med UA Kjell 1, 2 och 3 med justerade avgångstider (våra körtider). Skrafferat:
förlängd körtid; prickad ram: avgår senare än i dag.*

## 4.12 Systemeffekter per UA

Varje UA har prövats för sig mot dagens nät (figur 4.13 och 4.14). Täckningen gäller invånarna i
Mariehamn (14 821). UA 4 redovisas i tabell 4.4 och UA 5 i tabell 4.6 och 4.7.

*Tabell 4.3. Systemeffekter, i dag och med UA 1–3 för sig (★ = huvudalternativ). UA 4 redovisas i tabell 4.4.*

| | I dag | UA 1a alla turer (utesluten) | UA 1a dagens tidtabell | UA 1a ★ Västra och Östra sammanslagna | UA 1b ★ Västra och Östra sammanslagna | UA 2 ★ N2 | UA 3 ★ Bo-Bil |
|---|---|---|---|---|---|---|---|
| Turer via alternativet | – | 20 av 20 | 8 av 20 | 16 av 20 | 16 av 20 | 20 av 20 | 22 av 22 |
| Hållplats inom 400 m | 83,6 % | 84,8 % | 84,8 % | 84,8 % | 84,8 % | 84,0 % | 83,4 % |
| Minst 15 avgångar per vardag | 81,0 % | 82,2 % | 81,0 % | 82,2 % | 82,2 % | 81,4 % | 80,8 % |
| Minst 30 avgångar per vardag | 55,6 % | 55,6 % | 55,6 % | 55,6 % | 55,6 % | 55,6 % | 55,9 % |
| Svag tillgänglighet (1–29 avg.) | 28,0 % | 29,2 % | 29,2 % | 29,2 % | 29,2 % | 28,4 % | 27,6 % |
| Invånare med bättre / sämre turtäthetsklass | – | 178 / 0 | 178 / 0 | 178 / 0 | 178 / 0 | 58 / 0 | 44 / 24 |
| **Invånare med fler / färre avgångar inom 400 m** (avgångar per vardag) | – | **178 (+20) / 0** | **178 (+8) / 0** | **178 (+16) / 0** | **178 (+16) / 0** | **58 (+20) / 0** | **44 (+22) / 24 (−22)** |
| Invånare × avgångar per vardag, netto | – | +3 557 | +1 423 | +2 846 | +2 846 | +1 164 | +444 |
| Fordon | 5 | **6** | 5 | 5 | 5 | 5 | 5 |
| Fordonskilometer per vardag | 1 287 | 1 342 | 1 309 | 1 331 | 1 312 | 1 287 | 1 279 |
| Varv Västra + Östra med < 5 min i centrum | 1 | 1 | 1 | 1 | 1 | 3 | 1 |
| Längre restid, befintliga resenärer (resenärsmin. per vardag) | – | 35 | 14 | 25 | 12 | 8 | 181 |

Restiden för UA 1a och 1b med Västra och Östra sammanslagna är netto, efter vinsten för resor mellan Västra och Östra som slipper
bytet. Det varv som redan i dag har under 5 minuter i centrum är Västra 07:50 med Östras skoltur 08:20 (4 minuter).

**Effekt: fler och färre avgångar × befolkning.** Turtäthetsklassen visar bara när invånarna byter klass.
Därför redovisas också effekten, dvs. hur antalet avgångar per vardag inom 400 m ändras för varje invånare:

> effekt = (avgångar efter − avgångar i dag) × invånare

Effekten räknas per 50 m-punkt och läggs ut som en utjämnad yta (gaussisk utjämning, 150 m), så att man ser
var vinnarna (grönt) och förlorarna (rött) bor. Hållplatserna färgas efter hur mycket antalet avgångar ändras i
procent (figur 4.16). Antalet avgångar är antalet unika turer som stannar inom 400 m.

- **Fler avgångar:** i UA 1a och 1b får 178 invånare vid Möckelö Strand ny 16 avgångar mer per vardag. I UA 2
  får 58 invånare vid N2 20 mer, och i UA 4 får 22 invånare vid flygplatsen 16 mer (UA 4Y 3 mer).
- **Färre avgångar i UA 3:** 24 invånare vid Vikingagränd får 22 avgångar färre. Samtidigt får 44 invånare vid
  Bo-Bil 22 fler, så att nettot blir positivt (+444 invånare × avgångar per vardag).
- **Solberget indragen (variant av UA 4):** 49 invånare får 20 avgångar färre, mot 22 invånare med 16 fler vid
  flygplatsen. Nettot blir negativt (−631 invånare × avgångar per vardag).
- **UA 5:** 125 invånare får fler avgångar, upp till 22 per vardag, och 11 invånare väster om Västra macken får
  17 färre. Nettot blir +1 837 invånare × avgångar per vardag. Med bara linje Norra rakt på får 28 invånare fler
  (+607) och ingen färre.

*Tabell 4.7. Systemeffekter av UA 5 (Mariehamn).*

| | I dag | UA 5 ★ Västra och Östra sammanslagna | UA 5 dagens drift | UA 5 variant: bara Norra rakt på |
|---|---|---|---|---|
| Västra-turer via svängen | – | 17 av 20 | 16 av 20 | 0 |
| Hållplats inom 400 m | 83,6 % | 83,6 % | 83,6 % | 83,6 % |
| Minst 30 avgångar per vardag | 55,6 % | 56,0 % | 56,0 % | 55,6 % |
| Svag tillgänglighet (1–29 avg.) | 28,0 % | 27,6 % | 27,6 % | 28,0 % |
| Invånare med fler / färre avgångar inom 400 m | – | 125 (+22) / 11 (−17) | 125 (+22) / 11 (−16) | 28 (+22) / 0 |
| Invånare × avgångar per vardag, netto | – | +1 837 | +1 765 | +607 |
| Fordon | 5 | 5 | 5 | 5 |
| Fordonskilometer per vardag | 1 287 | 1 286 | 1 286 | 1 283 |
| Restid befintliga resenärer (resenärsmin. per vardag) | – | −9 | −8 | −21 |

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

- **Möckelö Strand ny:** 178 invånare som i dag saknar hållplats får en med 16 avgångar per vardag. Med
  dagens tidtabell blir det 8 avgångar. Andelen med svag tillgänglighet ökar därför. Det är en förbättring:
  invånarna flyttar från *ingen hållplats* till *svag tillgänglighet*.
- **N2:** 58 invånare får en hållplats inom 400 m med 20 avgångar.
- **Bo-Bil:** 44 invånare lyfts till minst 30 avgångar per vardag, medan 23 invånare vid Vikingagränd förlorar
  hållplatsen inom 400 m.
- **Flygplatsen:** 21 invånare nära terminalen får en hållplats inom 400 m. Nyttan för flygresenärerna ingår
  inte, eftersom OD-matrisen saknar flygplatsen som målpunkt.
- **Solberget indragen (bara en variant av UA 4):** 42 invånare skulle förlora sin hållplats inom 400 m och 7
  få färre avgångar, sammanlagt 49 med 20 avgångar färre per vardag.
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

1. **Västra och Östra sammanslagna.** Pröva tidtabellen mot verkliga körtider, särskilt Östras skolturer, som avgör vilka
   Västra-turer som ryms. Pröva Östras senare start (0–2,5 minuter efter pulsen) mot bytena i centrum, och undersök vändmöjligheten
   vid den nya hållplatsen (1a).
2. **Paret Norra ↔ Södra.** Reglering vid bytet Norra → Södra, med Södra som startar senare än pulsen, ger utrymme för linje Norra
   att nå Örtvägen. Pröva det tillsammans med Bo-Bil (3), alternativt i kombination med indragning av
   hållplatser på linje Södra enligt kapitel 3.
3. **Nordost.** En omläggning av linje Norra och Östra norr och nordost om centrum prövas för Lillåkersvägen,
   Solberget och Österkalmare, med och utan bibehållen puls.
4. **Dalkullavägen** på linje Västra ryms enligt screeningen i vanliga varv om Östra avgår efter pulsen, men konkurrerar
   om samma utrymme som Möckelö Strand och flygplatsen.
5. **Flygplatsen.** Kontrollera körtiden Posten – terminalen (restidsdata eller
   provkörning). Den avgör om Solberget behöver dras in på flygturerna (tabell 4.5). Stäm av de extra turerna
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
  beställarens skiss, och bussens verkliga körtid är inte mätt. Den beräknade omvägen (5 minuter) ligger precis
  på gränsen för kravet på 5 minuter i centrum. Flygtiderna
  gäller vardagar i november 2026 och antas vara desamma alla vardagar; de ändras med flygbolagets
  tidtabell.
- **Svängen (UA 5):** körtidsvinsten är operatörens uppgift (2 minuter). Tidtabellen ger cirka 0,6 minuter, och
  med 1 minut blir effekten för resenärerna i stort sett noll. Antalet turer som ryms ändras inte.
- **Östra efter pulsen (1a och 4 med Västra och Östra sammanslagna)** förutsätter att resenärer som byter till Östra kan vänta
  1,5–2 minuter längre. Effekten på bytesresor ingår inte i nätverksmodellen.
- **Kravet på varvet** (≤ 55 minuter, helst ≤ 50) är beställarens riktvärde. I UA 1a ändras antalet turer
  inte om marginalen ligger mellan 3 och 5,5 minuter: varven med Östras skolturer får 0,5–2,5 minuter och de
  ändrade varven minst 5,5 minuter. I UA 1b ryms Västra 08:20 om kravet sänks till 4,5 minuter. Nivån 50 minuter (10 minuter i centrum) nås inte med någon av förlängningarna av Västra,
  eftersom dagens vanliga varv redan ligger på exakt 50 minuter.
- **Normen för linjebyten** (Södra ↔ Norra, Östra ↔ Västra) bygger på beställarens uppgift och bör stämmas av mot
  operatörens omloppsplaner.
- **Påstigande och restider** bygger på den tvättade höstdatan (kapitel 1), som avser terminstid. Linje Järsö
  bygger på sommardata, men berörs inte av utredningsalternativen. Ingen data har korrigerats.
- **Hållplatslägena** för Möckelö Strand och N2 är indikativa. Befolkningen är jämnt fördelad inom varje
  1 km-ruta, så antalet invånare som får täckning beror på det exakta läget.
