# Agent A – spelet vid bordet (PLO6, GG, 5-max)

Underlag: d.pkl/f.db-fakta (`/tmp/tod/f_fakta`, 253 354 händer 1 jun–23 nov), allp.pkl (204 520 postflopbeslut, **slutar 19 nov 08:03**, inte 21 nov), poolens visade river-händer ur samma fakta (rsp, n=9 249 synade poolbets HU). Felmarginaler är 95 % klustrade per GG-dygn (08 UTC) om inget annat står. Händer/timme: 300 på $0.5/1 och 322 på $1/2 (sessioner med >30 min uppehåll, d.pkl). Det ger **1 bb/100 = $3,0/h på $0.5/1 och $6,4/h på $1/2**. Skript och mellanfiler: `/tmp/agA/`.

**Projektdokumenten (START-HAR, fuskbladet, strategin, arbetsregler-analys, analyserna 19–24 nov) kunde jag inte läsa.** Jag har inget Projects-verktyg i den här sessionen, och det finns inga lokala kopior. Därför står det "jämförelse med projektdok: inte möjlig" under varje fynd. Någon som når projektet behöver göra den kontrollen.

## 1. Sammanfattning

- Läget totalt, all-in EV före rakeback: $0.5/1 −4,4 ± 8,1 bb/100 (n=133 566), $1/2 −17,3 ± 7,7 bb/100 (n=119 277). Raken är 21 bb/100 på båda nivåerna (d.pkl/fakta).
- Största läckan med stöd i data: **öppningar med "svag struktur" från HJ/CO/BTN på $1/2**. De ger −0,74 ± 0,43 bb per öppning, sammanlagt −3,1 ± 1,8 bb/100, vilket är ungefär $20 ± 12/h på $1/2. Samma händer är positiva på $0.5/1.
- **River-folder med medelstarka händer** (0,25–0,45 av motståndarhänderna slår honom) mot bets ≤85 % av potten. Enligt poolens visade händer är syn lönsam i ungefär hälften till tre fjärdedelar av fallen. Värde ≈ +1,0 bb/100 (modell, kalibrerad mot hans egna syner).
- **River-bluffar.** Poolen foldar 57–72 % mot hans river-bets, långt över break-even (25–51 %). Bet ≥60 % med luft ger +0,19 till +0,26 pott mer än check. Varje 10 procentenheter fler bluffar är värda ≈ +0,6 bb/100.
- **Polariseringen bekräftas inte som läcka.** Han använder färre ½-pottbets än poolen på turn och river (10–14 % mot 20–23 %), men andelen extrema storlekar är lika med poolens eller lägre. Ingen skillnad i EV mellan storlekar kan mätas (flop/turn, alla intervall täcker 0).
- Ingen preflopgrupp och ingen postflopsyn eller -höjning har säkert negativt värde mot fold när jag testar på data som inte användes för att hitta den (jun–sep → okt–nov).

## 2. Åtgärder

### A1. Folda fler "svag struktur"-händer från HJ/CO/BTN på $1/2
- **Vad:** Öppna inte "svag struktur" (fakta-gruppen "Svag struktur", även med högt par) från HJ/CO/BTN på $1/2. Han öppnar i dag 20 % (HJ), 23 % (CO) och 38 % (BTN) av dem. På $0.5/1 är andelarna 15/19/34 %.
- **Varför:** Öppningen värderas mot fold (Δ, all-in EV efter rake, preflop och postflop):
  - $1/2: −0,74 ± 0,43 bb per öppning (n=5 019), summa −3,13 ± 1,80 bb/100 av alla $1/2-händer.
  - Med 0 nötegenskaper: −0,86 (n=2 170). Högt par: −0,65 (n=2 849).
  - Samma grupp på $0.5/1: +0,46 ± 0,52 (n=4 557). Skillnaden mellan nivåerna är 1,2 ± 0,7 bb per öppning.
  - Riktningen håller i alla tre positionerna på $1/2: HJ −0,76 ± 0,99, CO −0,87 ± 0,90, BTN −0,57 ± 0,55.
  - Okt–nov, som inte användes för att hitta fyndet: −0,41 ± 0,97 (n=815). Samma riktning, men inte signifikant.
  - Bakgrund: han spelar fler händer i varje grupp och position på $1/2 än på $0.5/1. Det gäller även inom samma månad: VPIP utanför blindarna i augusti 47,4 % på $1/2 mot 37,1 % på $0.5/1 (n=39 212 / 13 205). Resultatet per position är sämre på $1/2: HJ −11,4 ± 21,5 mot +24,5 ± 18,2, CO +9,2 mot +33,0, BTN +16,4 mot +34,5 bb/100.
- **Effekt:** +3,1 ± 1,8 bb/100 på $1/2 om alla foldas, alltså ≈ $20 ± 12/h på $1/2. Hur mycket av det som finns kvar om bara en del foldas har jag inte räknat ut.
- **Säkerhet:** trolig (signifikant på hela perioden, samma riktning i alla positioner, men inte signifikant på okt–nov ensamt).
- **Hur effekten mäts:** Programmets Δ per öppning för gruppen svag struktur × HJ/CO/BTN × $1/2. Förregistrera före start: positivt eller ≥0 efter cirka 1 000 nya öppningar, eller färre öppningar utan att BTN-steal-resultatet blir sämre.
- **Jämförelse med projektdok:** inte möjlig. Fuskbladet och solvern kan redan ha regler för de här grupperna. Solverfrekvenser visas inte här.

### A2. Syn oftare på river med medelstarka händer mot bets ≤85 % av potten
- **Vad:** Heads-up på river mot en bet:
  - Med en hand som 25–45 % av slumpade motståndarhänder slår: folda inte automatiskt mot <40 %, 40–60 % eller 60–85 % av potten.
  - Mot pottstorlek gäller samma sak bara upp till ungefär 35 %.
- **Varför:**
  - **Poolens visade händer** när den bettar river HU och blir synad (fakta rsp, n=9 249): andelen luft (>75 % slår bettaren) är 9,5 ± 1,1 % vid <40 %, 16,5 ± 1,7 % vid 40–60 %, 18,0 ± 1,7 % vid 60–85 % och 18,3 ± 1,7 % vid pott.
  - Ställs det mot pottoddsen, f/(1+2f), blir syn lönsam upp till hero-bf ≈ 0,50 / 0,50 / 0,45 / 0,35 för de fyra storlekarna.
  - **Modellen kalibrerad mot hans egna syner** (allp.pkl): bf 0,25–0,35 gav modell +5,7 bb mot utfall +7,9 ± 4,9 (n=450). Bf 0,35–0,45 gav +2,0 mot +2,9 ± 4,3 (n=421).
  - **Hans folder** med bf 0,25–0,45: 946. Av dem har 72 % respektive 54 % positiv syn-EV enligt modellen.
  - Modellens värde håller sig stabilt när jag delar upp poolens range på parat/oparat bord och på roll.
- **Effekt:** +0,96 bb/100 sammanlagt (modell). Det är +1,03 bb/100 på $0.5/1 ≈ $3,1/h och +0,87 bb/100 på $1/2 ≈ $5,6/h. Felmarginal: inte uträknad.
  - Folder med bf <0,25 skulle ge ytterligare +1,4 bb/100 enligt modellen. Men modellen överskattar starka händer (bf <0,1: modell 46,8 mot utfall 37,6 ± 7,6), och han har troligen läst linjen. Därför räknas de inte med.
- **Säkerhet:** trolig. Begränsningar: modellen tar inte hänsyn till linjen på tidigare gator, och den gäller bara HU.
- **Hur effekten mäts:** Synfrekvens och utfall för bf 0,25–0,45 mot bets ≤85 %, jämfört med modellens förväntan, efter cirka 400 nya fall.
- **Jämförelse med projektdok:** inte möjlig (gäller analys-poolens-riverbluffar och analys-syn-mot-hojning-allin).

### A3. Bluffa mer på river HU med luft, storlek ≥60 % av potten
- **Vad:** Med en hand som >75 % av motståndarhänderna slår, när ingen har bettat på river, betta ≥60 % oftare. I dag bettar han 25 % av dessa både IP och OOP (allp.pkl, n=2 100 / 2 157).
- **Varför:**
  - **Poolens fold mot hans river-bets HU** (fakta bsz, break-even med 5 % rake i parentes):
    - IP: <40 % 58 ± 4 % (25), 40–60 % 60 ± 4 % (34), 60–85 % 68 ± 3 % (43), pott 72 ± 3 % (51).
    - OOP: 42 / 57 / 64 / 68 %.
  - Poolen mot poolen visar samma mönster (river pott 73 %, n=5 598).
  - **Bet ≥60 % minus check** för samma handklass: IP +0,262 ± 0,084 pott (checkar n=1 571, snittpott 19,2 bb), OOP +0,192 ± 0,091 pott (n=1 625, 22,7 bb).
- **Effekt:** +0,32 (IP) och +0,29 (OOP) bb/100 per 10 procentenheter fler bluffar, alltså ≈ +0,6 bb/100 ≈ $1,8–3,9/h per 10 procentenheter. Hur mycket poolens fold sjunker när han bluffar oftare är inte uträknat. Uppskattningen gäller bara små ökningar.
- **Säkerhet:** trolig för en måttlig ökning. Två svagheter: hans bluffar i dag är troligen utvalda lägen (blockerare, skrämmande kort), och poolens fold är uppmätt mot hans nuvarande range, som är tung på värde.
- **Hur effekten mäts:** Andel bets och Δ (bet minus check i potter) för bf >0,75 på river HU. Följ också poolens fold mot hans bets ≥60 % per vecka.
- **Jämförelse med projektdok:** inte möjlig (river-bluff-test v2, analys-poolens-riverbluffar).

### A4. Polarisering: ingen ändring motiverad av data
- **Vad:** Han behöver inte lägga in fler ½-pottbets för EV:s skull.
- **Varför:**
  - **Andel extrema storlekar** (<45 % eller ≥85 %), Hero mot pool: flop 33 mot 44 %, turn 48 mot 49 %, river 54 mot 52 % (fakta bsz, n=27 809 / 18 068 / 8 831 mot 50 481 / 36 797 / 20 779). Han är alltså inte mer polariserad än poolen.
  - **Mittstorlekar:** han använder 45–55 % mer sällan än poolen på turn och river (10–14 % mot 20–23 %), men 60–70 % mycket oftare (11–14 % mot 3–5 %).
  - **Senaste veckan:** andelen 40–60 % på river har sjunkit till 6,8 % sedan 15 nov (n=397).
  - **EV per storlek** inom samma läge (gata × IP/OOP × HU/MW × PFA × hand × bordtyp × styrka): alla skillnader på flop och turn ligger mellan −0,16 och +0,05 pott, och alla intervall täcker 0.
  - **Bluffar med svag hand och <10 outs** ger ingen skillnad mellan halv pott och pott (turn IP +0,44 mot +0,42 pott).
  - Poolens fold på turn är nästan oberoende av storleken: IP 50 / 50 / 49 %, OOP 44 / 44 / 43 % vid 40–60 / 60–85 / pott.
- **Effekt:** okänd, ingen mätbar skillnad.
- **Säkerhet:** gränsfall. Intervallen i den här jämförelsen är räknade per beslut (iid), inte klustrade per dag. Klustring skulle ge bredare intervall, så slutsatsen "ingen skillnad" ändras inte.
- **Hur effekten mäts:** Samma stratifierade jämförelse när det finns mer data.
- **Jämförelse med projektdok:** inte möjlig (analys-cbet-storlek-ev, analys-turn-storlek).

## 3. Undersökt utan resultat

- **Preflopgrupper:** 4 celler (spot × position × handling × grupp × nötegenskaper) var negativa på jun–sep. På okt–nov var de sammantaget +2,0 ± 4,8 bb per beslut (n=134). Ingen verifierad läcka.
- **Syn och 4-bet mot 3-bet:** genomgående positiva mot fold, till exempel BTN IP-syn $0.5/1 +3,4 ± 1,9 och $1/2 +1,5 ± 1,8. Enda svaga punkten: svag struktur som synar IP på $1/2, −2,0 ± 2,0 (n=685). Den följer samma mönster som A1.
- **Kallsyn mot 3-bet:** alla intervall täcker 0 (BB $1/2 −2,0 ± 5,7, SB −7,5 ± 8,6, n=807).
- **Postflopsyner och -höjningar mot bet eller raise:** 0 av 595 celler hade övre gräns <0 (allp.pkl). Med fold som nollpunkt finns ingen mätbar "syn för mycket"-läcka.
- **Bet mot check på flop och turn:** bet ger +0,1 till +0,27 pott mer i nästan alla lägen. Det kan inte skiljas från urval (han bettar sina bättre lägen), så ingen åtgärd.
- **River OOP, tunt värde (bf 0,25–0,50):** bet <40 % ger +0,42 ± 0,06 pott och check +0,40 ± 0,03. Bet 60–85 % ger +0,62 ± 0,11. Det är en hypotes att små river-bets OOP med medelstarka händer är värdelösa, men den är inte testad på separat data.

## 4. Blinda fläckar

- **Projektdokumenten nås inte här.** Det gäller prio-listan, fuskbladet och reglerna i arbetsregler-analys. Varje fynd behöver stämmas av mot dem.
- **Folder kan inte värderas** ur hans egen data, eftersom fold är satt till 0. River löstes med poolmodellen, men för flop och turn finns ingen motsvarighet.
- **River-modellen** gäller bara HU och tar inte hänsyn till linjen på tidigare gator. Ingen multiway-modell finns.
- **Poolens anpassning** till fler bluffar eller fler syner är okänd.
- **Allp.pkl slutar 19 nov.** Spelet efter det, inklusive 24 nov, ingår inte i postflopdelen.
- **Solvern** användes inte (förbud). A1 bör jämföras med solvern av Andreas själv när GG inte körs.
