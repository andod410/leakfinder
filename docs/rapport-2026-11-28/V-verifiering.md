# V – Oberoende verifiering av rapporterna A–D (2026-11-28)

Egna skript: `/tmp/ver/` (niva.py, rake.py, a1chk.py, a1b.py, a2.py, bord.py, vpip.py, c7.py, c7b.py, d8.py, d8b.py, stk.py, gem.py, tim.py). Datan har bara lästs. Felmarginaler är 95 % och klustrade (dag eller pass, det står vid varje siffra) om inget annat anges.

## 1. GG:s regler från 1 december 2026 (B, block F): **Nedgraderad**
- **GG:s egen text gick inte att läsa.** Källan är GG-bloggen `legal.ggpoker.com/blog/new-security-measures-at-ggpoker/`, länkad från gambling.com, men adressen var blockerad här. Alla citat nedan kommer därför från andrahandskällor, inte från GG. B:s märkning "facit för regeltexten" är för stark.
- **Vad andrahandskällorna faktiskt säger:**
  - worldpokerdeals (17 okt 2026): "the player will then be required to completely shut down the prohibited software, including any background processes" och "Simply disabling a HUD or stopping hand-history imports is not enough if the software continues running in the background". Om straff: "If a player receives multiple warnings without providing an explanation … account restrictions may be imposed, up to and including a permanent ban". Undantag: "the ban does not apply to operating system-level window management tools" (PowerToys, Rectangle) och fristående RNG.
  - Sidan säger själv att meningarna om varning och bannlysning är skribentens återgivning av GG:s plan, inte GG:s ord. Villkoret är dessutom "utan förklaring", inte bara "upprepade varningar" som B skriver.
  - VIP-Grinders citerar GG: "the use of all restricted third-party poker tools will be strictly prohibited" från 1 dec.
  - Pokerlistings citerar GG: "Please fully close these applications before launching GGPoker" och att listan "include, but are not limited to".
  - En liten felskrivning hos B: Rectangle är ett macOS-program, inte ett Windows-verktyg.
- **Vad som inte går att avgöra:** om ett eget program som bara läser handhistorik och inte visar något vid bordet omfattas. Ingen källa tar upp det. VIP-Grinders skriver uttryckligen att GG inte svarat på om import av PokerCraft-filer till en tracker räknas.
- **Vad som talar för att det omfattas:**
  - Förbudslistan innehåller rena databas- och analysprogram (PokerTracker 4, HM3, Equilab). SCCG skriver att förbudet "extends beyond HUD functions to include hand history collation".
  - Leakfinder är en Flask-server som körs i bakgrunden, och det är exakt den kategori texten nämner.
- **Krock med projektets regler:** B:s råd ("stäng Leakfinder helt") går emot Andreas val i 2.87.1, att programmet ska kunna startas när GG körs. Den krocken måste sägas uttryckligen.

## 2. Skatt i Sverige (D, block E): **Nedgraderad (regeln är fel återgiven, licensen är okänd för hans konto)**
- **Skatteverket:** spelvinsten är skattefri om spelet kräver svensk licens och har det, eller om det inte kräver svensk licens och riktar sig till Sverige eller en EES-marknad. Den är skattepliktig med 30 % om spelet riktar sig till Sverige och kräver svensk licens men saknar den. Skatteverkets exempel är just en pokersajt baserad på Malta ("Kalle"). Underlaget är nettovinsten per anordnare och kalenderår, och förluster får inte dras av (Skatteverket, D:s URL). Om yrkesmässigt spel nämns inget.
- **Var D har fel:** D skriver "skattefria om spelet har svensk licens eller riktar sig till en EES-marknad". Det missar fallet som är avgörande här: en sajt inom EES som riktar sig till svenskar utan svensk licens är skattepliktig.
- **Licensen:** enligt worldpokerdeals (19 jun 2026) har GGPoker.se en licens från Spelinspektionen via **NSUS Malta Ltd**. Svenska spelare måste skapa ett nytt konto som inte är kopplat till det globala kontot, och spelarpoolen är gemensam. Jag hittade ingen primärkälla i Spelinspektionens register.
- **Går inte att avgöra:** om Andreas spelar på .se eller .com. Handhistoriken visar bara "Poker Hand #OM…" i $ (`/tmp/z1624`). Spelar han på .com som svensk är Skatteverkets "Kalle"-fall det närmaste, och då är det troligen skattepliktigt med 30 %. Det måste utredas skriftligt.

## 3. Nivå (B, block A): **Bekräftad**
- **All-in EV per nivå** (niva.py, klustrat per kalenderdag): 0.5/1 −4,43 ± 8,32 (n=133 566, 123 dagar) och 1/2 −17,30 ± 8,33 (n=119 277, 90 dagar).
- **Enheterna:** ev är i bb, alltså ev × 2 = $ på 1/2. Medianen av ev − money/2 är 0. 1/2 summerar till −20 631 bb = −$41 262, samma som B.
- **Rake:** 21,18 respektive 21,41 bb/100 (B: 20,6/21,4).
- **EV + RB 28,4 %:** +$1,58 respektive −$22,43 per 100 händer. Skillnaden är $24,0/100, och vid 310 händer/h (815,7 passtimmar, båda nivåerna) blir det **+$74/h**. Felmarginalen ±57 följer av ±8,3 och ±16,7 $/100.
- **Vad det inte visar:** 0.5/1 är inte i sig vinnande före rakeback.

## 4. A1, "svag struktur"-öppningar på 1/2: **Bekräftad (siffran reproduceras), säkerhet "trolig" är rimlig**
- **Δ är resultatet i all-in EV efter rake** (korrelation 0,99997 med ev). Fold = 0 är korrekt för HJ/CO/BTN.
- **Egen omräkning** (a1b.py): −0,743 ± 0,427 bb per öppning (n=5 019, 85 GG-dygn) och −3,13 bb/100.
- **Jämfört med övriga 1/2-öppningar:** +0,40 ± 0,29, och bara 5 grupper testades, så risken för slumpträff från många jämförelser är liten.
- **Per månad:** negativt i alla sex.
- **Förbehåll:** rådet gäller bara 1/2, som B block A och prio 0 säger att han inte ska spela. Rådet överlappar dessutom prio 2.

## 5. A2 mot prio 5: **Nedgraderad till förregistrerat test, inget råd**
- **Krocken:** för bets på 67–85 % av potten och pottstora bets säger prio 5 "folda", medan A2 säger "syna".
- **Hur stor krocken är** (a2.py):
  - Av A2:s folder med bf 0,25–0,45 mot bets ≤85 % (n=573) var 247 mot ≥⅔ pott.
  - 74 av dem är prio-5-klasser (färg på parat bord, två par på oparat, kåk). Mot pottstorlek med bf 0,25–0,35 tillkommer 46.
- **Modellen stämmer inte där krocken finns:** hans egna syner i just den zonen gav **−3,2 ± 9,4 bb** mot modellens +4,7 (n=110).
- **Övriga svagheter:**
  - Ingen felmarginal på effekten.
  - Linjen på tidigare gator ignoreras.
  - Poolen har mer luft mot Hero vid 60–110 % (20–21 % mot 17 %). Med den rangen blir effekten 1,29 i stället för 0,91 bb/100. Siffran är alltså känslig för vilken range man väljer.
- **Bedömning:** A2 bryter mot arbetsregel 5–7 (snabbkörning → råd) och mot prio 5 utan att säga det. Det duger som test, inte som råd.

## 6. Antal bord: **B nedgraderad, C:s VPIP-fynd bekräftat, ingen EV-effekt bevisad**
- **Egen omräkning** (bord.py, händer/h ±15 min):
  - Inom dag: ≥450 mot <350 = **−17,6 ± 18,2** bb/100 (149 dagar). Det är i nivå med B:s −20,5 ± 19,9, men gränsen är vald i efterhand.
  - Inom pass: −11,8 ± 18,9. Linjärt −3,9 ± 6,5 per +100 h/h inom dag och +0,4 ± 8,1 inom pass, inget signifikant.
  - **B:s "200–300 bäst" motsägs:** ≥300 mot <300 ger +1,6 ± 12,2 inom dag och +9,4 ± 14,9 inom pass.
- **C:s VPIP-fynd** (vpip.py): VPIP-avvikelsen inom pass är −3,35 procentenheter per +100 h/h (SE 0,26), mot C:s −3,50. Regelbrotten har jag inte räknat om.
- **Bedömning:** datan stöder varken att han ska dra ner på bord eller att fler bord är bättre. Lägre VPIP vid fler bord är inte i sig bättre spel.
- **Vad som är uträknat:** bara D:s rakebackskillnad (≈ +$8/h vid 7 bord mot 4, med 24 % RB och oförändrat EV). D:s förslag om ett lottat test är det enda som kan ge ett svar.

## 7. C: tilt och "chasing": **Bekräftad i sak, regelbrott ej omräknat**
- **105 förluster:** jag hittar också 105 händer med net < −175 bb (60 på 0.5/1, 45 på 1/2).
- **Pausen:** med en strikt definition (ingen hand inom 15 min från förlusthandens start) togs den **0 av 105** gånger, och 0 av 6 sedan 14 nov. Programmets fönster (`fatigue._pause_check`) ger 2.
- **VPIP efter förlust** (c7b.py, inom pass och med halvtimmeskontroll): VPIP-avvikelse de nästa 50 händerna +1,62 pp (SE 0,93), mot C:s +1,88. EV −5,1 (SE 21,1), inte signifikant.
- **Regelbrotten:** +1,24/100 (z 3,2) har jag inte räknat om, eftersom det kräver programmets regelpipeline. Metoden (FE inom pass) är rimlig.
- **Chasing** (c7.py): 161 pass ≥ 2 h. Back > 300 bb gav 2,66 h kvar (n=48), plus > 300 bb gav 1,60 h (n=34). Skillnaden är 1,07 h, bootstrap 95 % [0,30; 1,82], r = −0,18.

## 8. D: dagslängd och djupa stackar
- **Dagslängden: Nedgraderad (beteendet trolig, inte "facit")**
  - Med D:s definition (kalenderdag, summerade passtimmar) reproducerar jag 5,07 h (n=33) mot 6,66 h (n=118).
  - Diffen är −1,47 h [−2,66; −0,22].
  - En del är mekanisk: 18 % av "+500-dagarna" är ≤2 h långa, mot 11 % av de övriga. Med bara dagar > 2 h blir det 5,85 mot 7,29 h, diff −1,33 [−2,57; −0,09].
  - Med GG-dygn (08 UTC) och aktiv tid försvinner signifikansen: −1,12 [−2,66; +0,56].
- **27 % djupa stackar: Bekräftad**
  - Egen extraktion ur f.db (stk.py): min(Hero, djupaste motståndare) > 150 bb i **26,9 %** av händerna (28,4 % på 0.5/1, 25,2 % på 1/2).
  - Medianen för Heros stack är 126,6 bb.
  - 26,9 % är en övre gräns för hur ofta stacken är djup mot den som faktiskt är med i potten.

## 9. GEM-växling (B, block D): **Nedgraderad**
- **Indata stämmer:** 30 köp, 11 097 500 GEMs, $13 820. Räknat rakt vid 760 och 720 GEMs/$ blir det +$782 och +$1 593.
- **Men $25 000-posten kräver 18 M GEMs i en växling,** och han hade bara 11,1 M på hela perioden. Inte ens $5 000-posterna går jämnt ut.
- **Optimal uppdelning i hela poster** (gem.py, kappsäcksproblem):
  - Max **$14 550, alltså +$730**, med en $10 000-post plus resten.
  - Med bara poster ≤ $5 000: +$545.
  - Båda kräver att han sparar allt till slutet av perioden.
- **Rättad siffra:** +$545–730 på 5,5 månader, cirka $0,7–0,9/h. Inte $782–1 593.
- **Kolumnen "GEMs (enl. prislista)"** är själv härledd ur prislistan, inte uppmätt.

## 10. Största felet som inte står ovan: **B block C (passlängd) motsägs av C och av datan**
- **B:s siffror:** timme 4+ −26,4 mot −7,0 bb/100, skillnad +19,5 ± 15,2, säkerhet "trolig".
- **Inom samma pass** (tim.py) finns ingen skillnad:
  - timme ≥4 mot <4: **+1,1 (SE 9,9)**;
  - EV-lutning +2,85 bb/100 per timme (SE 1,93), samma som C:s +2,86.
- **Inom dag:** −8,8 (SE 8,7), inte signifikant.
- **Förklaringen:** den råa skillnaden beror på vilka pass och dagar som blir långa. Det hänger ihop med punkt 7: förlustpass förlängs.
- **Bedömning:** B:s "trolig" ska vara "inte belagt". C:s, D:s och B:s råd om passlängd (2 h, 4 h, "bestäm i förväg") krockar dessutom med varandra och med Andreas beslut 18 nov (ingen tidsgräns; 2 h-regeln ska inte tjatas om).
- **Två mindre motsägelser:**
  - **D:s felmarginaler är 1 SE**, alla andras 95 %. Till exempel ska "+0,6 ± 13,7" läsas som ±27 och "sviter −16,7 ± 4,8" som ±9,4. De får inte blandas i sammanställningen.
  - **Rakeback-procenten skiljer sig** mellan rapporterna: B 28,4 % (egen bidragen rake), D 24 %, projektet 27,3 %.

## De 3 viktigaste korrigeringarna för sammanställningen
1. **GEM-vinsten:** skriv +$545–730 (cirka $0,7–0,9/h, efterhandsoptimum), inte $782–1 593, eftersom $25 000-posten var omöjlig med 11,1 M GEMs.
2. **Passlängd och antal bord:** ingen EV-effekt är belagd inom pass (+1,1 ± 19 bb/100 för timme ≥4; ≥300 h/h +9 ± 15). Stryk B:s "trolig" och "200–300 h/h bäst". Behåll beteendefynden (VPIP-glid, chasing 2,66 mot 1,60 h, 0–2 av 105 pauser) och säg uttryckligen att passtak går emot Andreas beslut 18 nov.
3. **A2 blir ett förregistrerat test, inte ett råd.** Säg uttryckligen att det krockar med prio 5 för färg på parat bord, två par på oparat bord och kåk mot ≥⅔ pott, där hans egna syner gav −3,2 ± 9,4 bb mot modellens +4,7.
   - **Skatt och GG-regler:** återge Skatteverkets regel korrekt (sajt på Malta utan svensk licens som riktar sig till svenskar = 30 %), skriv att det är okänt om kontot är .se (NSUS Malta Ltd, svensk licens) eller .com, och märk GG-reglerna som andrahandskällor.
