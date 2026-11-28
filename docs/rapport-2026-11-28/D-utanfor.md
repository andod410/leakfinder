# Agent D – djävulens advokat och allt utanför ramen (2026-11-28)

Underlag: d.pkl (253 354 händer), f.db (bord, stackar, VPIP, utdraget till /tmp/dagent/x.pkl), allp.pkl. **Projektdokumenten kunde jag inte läsa** (inget Projects-verktyg här). Jag använde lokala arbetskopior: `/home/claude/work/projektlogg.md` (t.o.m. 16 nov), `/home/claude/work/coach/*` (= coachgranskningen 15 nov) och dokumentlistans titlar. Alla bb/100 är all-in EV, felmarginal = 1 SE klustrad per pass (eller per dag där det står).

## 1. Sammanfattning
1. Det mest robusta fyndet utanför ramen gäller **dagen, inte passet**. VPIP stiger med 6,0 procentenheter från dagens första 2 h till efter 4 h, jämfört inom samma dag och nivå (databasen, 72 dagar). EV-skillnaden är −8,8 ± 9,2 bb/100, alltså inte säker.
2. **Dagslängden styrs av resultatet.** Dagar som börjar med minst +$500 de första 2 h blir 5,1 h långa, övriga 6,5–6,7 h (databasen, 147 dagar). Han slutar när det går bra och fortsätter när det går dåligt.
3. **"Färre bord" stöds inte av datan.** Jämfört inom samma pass ger 6+ bord mot färre +0,6 ± 13,7 bb/100 på $0.5/$1 och +1,3 ± 12,1 på $1/$2 (49 pass var). VPIP är 4–6 procentenheter lägre vid fler bord.
4. **Antagande som inte håller:** solvern och fuskbladet gäller 100 bb, men 27 % av händerna spelas med över 150 bb mot den djupaste motståndaren. På floppen är effektiv stack över 150 bb i 14,6 % av fallen.
5. **Pengar utanför bordet:** agentbonusen ($4 100–11 200 skattat för juni–nov) var obetald enligt loggen 15 nov. Skatten är okänd: 30 % på årets nettovinst om kontot inte har svensk licens.
6. **Fokus:** efter coachgranskningen ("underhållsläge, 1–3 h/vecka") kom cirka 25 programversioner på 11 dagar. Av de 50 synliga dokumenttitlarna gäller ingen hälsa, mental träning, coach eller miljö.
7. Det som aldrig mäts: sömn, mat/hunger, motion, alkohol/koffein, vilodagar, studietimmar, arbetsplats och skärm. Billigast att börja med är en dagslogg med 5 fält.

## 2. Åtgärder

**Min fullständiga lista över påverkbara faktorer och vad projektet täcker** (täckningen bedömd från lokala dokument och titlar):
| Faktor | Täckt? |
|---|---|
| Preflop, postflop, betstorlek, solver | Ja, tungt (cirka 21 av 50 titlar) |
| Nivåval, rake, rakeback, GEM-växling | Ja |
| Passlängd, tid på dygnet, stoppregel | Ja |
| **Dagslängd, vilodagar, svitlängd** | Nej |
| **Antal bord, effektiv stackdjup, bordsval** | Delvis (åsikter, ingen mätning inom pass) |
| **Agentbonus, skatt, licens/konto** | Noterat 15 nov, inte avslutat |
| **Sömn, mat, motion, koffein/alkohol** | Nej (sömn bara som "utvilad ≥ 8 h" i 2.72) |
| **Studietid/praktik, mänsklig coach, studiegrupp** | Rekommenderat 15 nov, genomförande okänt |
| **Arbetsplats, skärm, bordsuppställning, felklick** | Nej |
| **Ekonomisk press (leva på vinsten), buffert** | Nej |
| **Socialt/isolering, motivation, utbrändhet** | Nej |
| **GG:s regler och verktyg** (tredjepartsverktyg, återinköp) | Delvis (RTA-spärr finns) |

### A. Bestäm dagslängden i förväg, oberoende av resultatet
- **Vad:** innan dagen börjar bestämmer han antalet timmar, till exempel 6. Han förlänger inte för att han ligger back. När han passerar dagens fjärde timme tittar han på sin VPIP.
- **Varför:**
  - VPIP inom samma dag och nivå: +6,0 procentenheter efter 4 h jämfört med de första 2 h (databasen, 72 dagar).
  - Utan att jämföra inom dagen: 0–2 h −1,5 ± 4,5, 2–4 h −10,0 ± 5,7, 4–6 h −20,5 ± 6,9 bb/100 (databasen, 80k/65k/47k händer). Den här jämförelsen är förväxlad med vilka dagar som blir långa.
  - Dagslängd efter de första 2 h: ≥ +$500 ger 5,07 h (33 dagar), annars 6,51–6,65 h (114 dagar) (databasen).
  - Sömnbrist ökar förväntan på vinst och dämpar reaktionen på förlust i riskbeslut ([PubMed 17552375](https://pubmed.ncbi.nlm.nih.gov/17552375)).
- **Effekt:** okänd, eftersom EV-skillnaden inom dagen är −8,8 ± 9,2 bb/100 och inte säker.
- **Säkerhet:** facit för beteendet (VPIP och dagslängd), hypotes för EV.
- **Mätning:** VPIP efter dagstimme inom dagen, och dagslängd mot resultatet de första 2 h, före och efter regeln. Om EV-skillnaden är verklig syns den efter cirka 150 dagar.

### B. Logga kropp och dag, 5 fält, 30 sekunder
- **Vad:** före första passet loggar han sömn i timmar, när han senast åt, planerade timmar och träning (ja/nej). Efter varje pass loggar han hunger och trötthet (1–5) och alkohol eller koffein.
- **Varför:**
  - Hunger ändrar riskpreferensen i ekonomiska beslut ([PubMed 20585383](https://pubmed.ncbi.nlm.nih.gov/20585383/)).
  - Mikropauser ökar orken och minskar tröttheten ([PubMed 36044424](https://pubmed.ncbi.nlm.nih.gov/36044424/)).
  - Projektets "utvilad"-markering är en tidsproxy och mäter inte sömn (projektlogg, 2.72).
  - Hunger finns inte i någon data.
- **Effekt:** okänd.
- **Säkerhet:** hypotes.
- **Mätning:** efter cirka 60 dagar kopplas loggen till VPIP och regelbrott per pass. De måtten reagerar snabbare än EV, som kräver 0,7–1,25 M händer (coachgranskning 15 nov).

### C. Testa antalet bord i stället för att skära ner på känsla
- **Vad:** behåll 5–7 bord tills ett test visar något annat. Ett billigt test är att lotta antalet bord per pass (till exempel 4 eller 7 efter tärning).
- **Varför:**
  - Inom samma pass ger 6+ bord mot färre +0,6 ± 13,7 ($0.5/$1) och +1,3 ± 12,1 bb/100 ($1/$2) (databasen, 49 pass per nivå). VPIP är −4,2 respektive −6,1 procentenheter vid fler bord.
  - Speltakten på $0.5/$1 är 244 händer/h vid 4 bord och 400 vid 7 (databasen, 15-minutersblock).
  - Med rake på cirka 21,5 bb/100 och 24 % rakeback på $0.5/$1 (projektlogg 15 nov) blir rakebacken cirka $12,7/h vid 4 bord och $20,8/h vid 7.
  - Coachgranskningens rekommendation om 3–4 bord vilade inte på någon mätning.
- **Effekt:** rakebacken ger +$8/h med 7 bord i stället för 4 (uträknat ovan). Effekten på EV är okänd.
- **Säkerhet:** gränsfall.
- **Mätning:** EV och regelbrott per lottat pass, jämfört efter cirka 40 pass per arm.

### D. Spela inte djupa stackar med 100 bb-facit
- **Vad:** när den effektiva stacken är över 150 bb ska han inte lita på fuskbladet eller solvern (de gäller 100 bb). Ett alternativ är att lämna bordet och sätta sig på nytt med 100 bb. Kontrollera först GG:s regler för att återvända till samma bord.
- **Varför:**
  - Hero mot den djupaste motståndaren: 27 % av händerna är över 150 bb, och VPIP ökar med djupet: 36,8 % (80–120 bb), 40,0 % (150–200 bb), 42,2 % (200–300 bb), 44,8 % (över 300 bb) (databasen).
  - Medianstacken är 127 bb och 75:e percentilen 200 bb (databasen).
  - Solvern är byggd för "100bb" (agentctx/projektlogg 16 nov).
- **Effekt:** okänd. Över 150 bb ger −10,7 ± 8,0 och −8,3 ± 12,6 bb/100 mot −12,1 ± 3,4 vid 80–120 bb, vilket inte är en säker skillnad.
- **Säkerhet:** facit att facit inte täcker de här händerna, hypotes om kostnaden.
- **Mätning:** regelbrott och avvikelser från solvern uppdelat efter effektiv stack. Programmet har redan `eff_stack_bb`.

### E. Driv in agentbonusen och få skatten skriftligt utredd
- **Vad:** begär veckoredovisning av netrake från agenten sedan 2023, med en tidsgräns. Ta reda på vilket bolag och vilken licens kontot har (.se eller .com).
- **Varför:**
  - Agentbonusen är skattad till $4 100–11 200 för juni–nov, men ingen utbetalning har gjorts sedan 2023 (projektlogg 15 nov). Det motsvarar $5–14/h på cirka 800 timmar (253k händer / 317 händer per h, projektlogg).
  - Skatteverket: spelvinster är skattefria om spelet har svensk licens eller riktar sig till en EES-marknad. Annars är skatten 30 % på nettovinsten per anordnare och kalenderår, och förluster får inte dras av ([Skatteverket](https://skatteverket.se/privat/etjansterochblanketter/svarpavanligafragor/ehandel/privatehandelspel/jagharvunnitpengarnarjagharspelatpokerpainternetbehoverjagbetalaskattpadetsomjagharvunnit.5.dfe345a107ebcc9baf80007930.html)).
  - Vid målet 5 bb/100 på $0.5/$1 och 317 händer/h blir det $15,9/h, varav 30 % skatt = $4,8/h (uträknat, om skatteplikt gäller).
- **Effekt:** bonusen +$5–14/h (skattat i projektet), skatten 0 eller −30 % av en vinst.
- **Säkerhet:** facit för reglerna, okänt vad som gäller hans konto. Status efter 15 nov kunde jag inte se, eftersom rakeback-loggen inte gick att läsa.
- **Mätning:** belopp som betalats in på kontot och ett skriftligt svar från GG eller Skatteverket.

### F. Lägg tiden på avsiktlig träning, inte på verktyget
- **Vad:** sätt ett tak för programmet (coachgranskningens förslag var 1–3 h/vecka) och logga timmar för spel, studier och kod.
- **Varför:**
  - Det kom cirka 25 programversioner mellan 2.76 (16 nov) och 2.89.2 (27 nov) (versionsmappar och ANDRINGAR-filer), efter att alla fyra coachagenter sagt "underhållsläge" (coachgranskning 15 nov).
  - 11 av de 50 synliga titlarna är granskningen av 2.86, och cirka 19 handlar om programmet eller solverflödet.
  - Expertis kommer av avsiktlig träning med återkoppling, inte av volym ([Ericsson m.fl. 1993, Lirias](https://lirias.kuleuven.be/316700)).
- **Effekt:** okänd.
- **Säkerhet:** facit för tidsfördelningen i projektet, hypotes för effekten.
- **Mätning:** timlogg per vecka. Studietimmar ska vara fler än kodtimmar.

### G. Mänsklig återkoppling: coach eller studiegrupp
- **Vad:** en handgenomgång i månaden med en PLO6-spelare som vinner på $1/$2 eller högre, eller en studiegrupp på 3–4 personer.
- **Varför:**
  - Alla fyra coachagenter föreslog det och kunde inte själva svara på postflopfrågorna (coachgranskning 15 nov).
  - Solvern täcker bara preflop vid 100 bb (agentctx).
  - Att det har gjorts syns inte i något dokument jag kunde läsa.
- **Effekt:** okänd.
- **Säkerhet:** hypotes.
- **Mätning:** regelbrott och avvikelse från solvern före och efter, och antal genomgångna händer per månad.

### H. Vilodagar och sviter
- **Vad:** planera minst 1 vilodag i veckan.
- **Varför:**
  - 151 speldagar av 176, i snitt 5,8 dagar och 36,7 h per vecka (databasen, 26 veckor).
  - 56 dagar låg i sviter på över 10 dagar i rad, med −16,7 ± 4,8 bb/100. Sviter på 5–10 dagar gav +0,8 ± 7,3 och 1–2 dagar −8,4 ± 6,5 (databasen, klustrat per dag).
  - Mönstret är inte monotont.
- **Effekt:** okänd.
- **Säkerhet:** hypotes.
- **Mätning:** VPIP och regelbrott per dag efter svitlängd, med fler månader data.

### I. Dagen efter en stor förlustdag
- **Vad:** dagen efter −$1 000 eller sämre: färre bord eller bara $0.5/$1 de första timmarna, eller uttalad A-game-kontroll.
- **Varför:** efter en dag på ≤ −$1 000 blev nästa dag −15,7 ± 5,2 bb/100 (32 dagar). Efter +$300 eller bättre blev den −4,5 ± 6,2 (42 dagar) och −3,6 ± 10,0 (15 dagar) (databasen). Skillnaden är cirka 1,4 SE.
- **Effekt:** okänd.
- **Säkerhet:** hypotes.
- **Mätning:** samma uppdelning varje månad.

### J. Arbetsplats och ekonomisk press (inte mätt)
- **Vad:**
  - Fast bordsuppställning och skärmstorlek.
  - Logga felklick.
  - Ta ut en fast månadslön från rullen, så att räkningarna inte hänger på dagens resultat.
- **Varför:**
  - Hälften av händerna spelas på 6+ bord (databasen).
  - Rullen är cirka $20k och nedgången under EV på två veckor cirka $6 300 (GEMENSAMT).
- **Effekt:** okänd.
- **Säkerhet:** hypotes.
- **Mätning:** felklick per pass. Rullen i bb, uttag och dagslängd per månad.

**Ett antagande att testa (en gång):** "han utvecklas mer mot den svårare poolen". $1/$2 per månad: −19,3, −16,1, −19,6, −47,9, −33,8, −6,7 bb/100 (databasen, nov ±9,5). Datan kan inte skilja mellan utveckling och de stramare reglerna, så antagandet är inte uträknat och inte heller motbevisat.

## 3. Undersökt utan resultat
- **Veckodag:** −18,9 till +0,8 bb/100 med SE 6–10, klustrat per dag. Inget mönster.
- **Antal spelare vid bordet:** 2–5 spelare ger −18,2 ± 11,4 till −7,4 ± 5,2. Ingen säker skillnad.
- **Paus sedan förra passet:** 15 min–1 h −14,3 ± 12,3, mer än 10 h −9,7 ± 5,3. Inget.
- **Vilodag före:** bara 13 sådana dagar, inget.
- **GG:s PVI (värdeindex):** hans egna 107,8 GEMs per $ rake (projektlogg 15 nov) talar inte för att belöningarna har kapats ([VIP-Grinders](https://www.vip-grinders.com/ggpoker-pvi-rake-explained)).
- **Tid på dygnet och passlängd** har projektet redan analyserat (titlarna 23 och 19 nov), så jag gjorde om inget av det.

## 4. Blinda fläckar
- START-HAR, strategin, arbetsreglerna, rakeback-loggen och analyserna 19–24 nov kunde jag inte läsa. Täckningen ovan bygger på titlar och lokala kopior till och med 16 nov. Det som har hänt efter det (agentbonus, coach, timlogg) är okänt.
- Följande finns inte i någon data: sömn, mat, motion, alkohol/koffein, studietimmar, felklick, tidsbank och beslutstid (GG-historiken har bara starttiden för handen), uttag och privatekonomi, skattestatus, leaderboard per dag.
- Antalet bord räknas som bord med en hand inom ±5 min. Det överskattar vid bordsbyten.
- Alla jämförelser är observationella. Bara lottning (C) eller loggning framåt (A, B) kan ge orsaken.
