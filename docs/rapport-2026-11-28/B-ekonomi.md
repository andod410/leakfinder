# Agent B – Ekonomin och strukturen i spelet ($/h och risk)

Underlag: databasen `/tmp/tod/d.pkl` + `f.db` (PLO6, 1 juni–23 nov 2026, n=252 843 händer på 0.5/1 och 1/2, 821 speltimmar, 151 speldagar), rakebackfilen `/home/claude/out/rakeback_steg1_2026-11-15.xlsx` + `/home/claude/rb/D.pkl` (utbetalningar 1 juni–15 nov). Felmarginaler = 95 %, klustrade per speldag. "RB" = uppmätt rakeback 28,4 % av egen bidragen rake (leaderboard 12,6 % + Ocean 15,8 %, se block 3). Projektdokumenten kunde jag inte läsa härifrån (inget Projects-verktyg i den här sessionen), så tidigare analyser är kontrollerade mot rådata, inte mot dokumenten.

## 1. Sammanfattning

1. Över hela perioden är all-in EV **−10,5 ± 5,9 bb/100** (databasen, n=252 843). Med RB blir det **−$30/h** (EV) och −$19/h (faktiskt netto). Netto + RB på sex månader: **−$15 332**; största nedgång −$29 970.
2. **1/2 är tydligt förlustbringande**: −17,3 ± 8,3 bb/100, negativt i alla sex månader. Med RB: −11,2 bb/100 ≈ −$69/h. **0.5/1: −4,4 ± 8,3 bb/100**, med RB +1,4 bb/100 ≈ **+$4,5 ± 25,6/h**.
3. Att spela 0.5/1 i stället för 1/2 hade gett **+$74 ± 57/h** på 1/2-timmarna. Det är det största beslut han kan påverka, och resultatet är statistiskt säkert.
4. Fler än ~300 händer/h går ihop med sämre EV (gränsfall). Det gör även timme 4+ i ett pass och spel utanför 06–12 (trolig/gränsfall).
5. Rake är $95,6/h, alltså 21 bb/100. Varje procentenhet rakeback är värd $0,96/h. Att växla GEMs i stora poster hade gett $782–1 593 mer (facit, enligt prislistan).
6. Bankrulle: vid uppmätt 0.5/1-takt (+1,45 bb/100) krävs ~$42 000 för 5 % risk för ruin. Var fjärde månad blir sämre än −$4 400 (uträknat nedan).
7. Från 1 dec 2026 måste Leakfinder (även webbservern) vara helt stängd när GG-klienten är igång. Annars riskerar han kontot.

## 2. Åtgärder

### Block A – Sluta spela 1/2 tills 0.5/1 bevisligen vinner
- **Vad:** Spela bara 0.5/1. Gå upp först när 0.5/1 visar EV + RB ≥ +5 bb/100 med felmarginalen helt över 0, på minst ~60 000 nya händer.
- **Varför:** 1/2 EV −17,3 ± 8,3 bb/100 (databasen, n=119 277, 90 dagar), per månad juni–nov −19,3/−16,1/−19,6/−47,9/−33,8/−6,7 (databasen). 0.5/1 EV −4,4 ± 8,3 (n=133 566, 123 dagar). Skillnaden 12,9 ± 11,7 bb/100 är signifikant (z ≈ 2,2). Programmet räknar fram samma sak: −4,17 mot −17,21, där 1/2 bedöms "tydligt sämre" (`/tmp/dj24b/stakes.csv`). Rake per 100 händer är nästan lika på båda nivåerna: 20,6 mot 21,4 bb/100 (databasen, egen bidragen rake). Uppmätt LB-rakeback är också lika: 11,1 % mot 11,8 % på dagar med bara en nivå och utan PLO4 (rakebackfilen, 55 resp. 28 dagar). Att samla volymen på 0.5/1 kostar alltså ingen rakeback.
- **Effekt:** **+$23,9 ± 18,6 per 100 händer**, vid 308 händer/h **≈ +$74 ± 57 per timme** som annars hade spelats på 1/2 (uträknat: 0.5/1 +1,45 $/100 mot 1/2 −22,4 $/100, båda med RB 28,4 %). På perioden: 1/2 EV −$41 262 (databasen).
- **Säkerhet:** facit för det historiska utfallet. Trolig för framtiden, eftersom det inte går att skilja tuffare motstånd från sämre eget spel på 1/2.
- **Mäts:** EV + RB i bb/100 per nivå, löpande per 20 000 händer, med dagsklustrad felmarginal.

### Block B – Max ~300 händer/h (≈4–5 bord)
- **Vad:** Håll volymen kring 200–300 händer/h, alltså de 4–5 bord där datan visar bäst EV. Lägg inte till bord över ~350 händer/h.
- **Varför (0.5/1, EV + RB i $/h, databasen):** 200–300 h/h **+$46 ± 42/h** (n=33 743); 300–400 −$10 ± 30 (n=43 616); 400–500 −$5 ± 62 (n=36 475); 500+ −$151 ± 167 (n=6 213). Alla nivåer i bb/100: 200–300 +1,6 ± 11,7; 350–400 −14,7 ± 9,6; 500–600 −32,4 ± 19,0. Inom samma dag: ≥450 mot <350 h/h **−20,5 ± 19,9 bb/100** (54 dagar), 500+ mot 200–300 −28,8 ± 31,3 (20 dagar), ≥400 mot <400 −5,2 ± 13,9 (71 dagar, inte signifikant). Jag kunde inte koppla regelbrott till antal bord, eftersom regelbrott per hand bara finns för 24 nov (`/tmp/dj24b`).
- **Effekt:** okänd som säker siffra. Punktskattningen är +$46/h mot −$5 till −$10/h, men intervallen överlappar.
- **Säkerhet:** gränsfall.
- **Mäts:** kolumnen `hands_per_hour_now` (finns redan i djupanalysen). Jämför EV/100 under och över 300 h/h framåt.

### Block C – Bryt passet efter ~4 timmar (paus ≥30 min) och lägg passen tidigt på dagen
- **Vad:** Ta minst 30 minuters paus efter 4 timmar. Lägg helst huvudpasset mellan kl 06 och 12 (tid enligt handhistoriken).
- **Varför:** Timme 4+ i ett pass gav −26,4 bb/100 mot −7,0 för timme 0–4, skillnad **+19,5 ± 15,2** (databasen, alla nivåer; 18 % av händerna). Jämfört inom samma dag var timme ≥4 mot <4 −9,2 ± 16,8 (52 dagar), alltså inte signifikant. Kl 06–12: +0,4 mot −14,5 för övriga tider, skillnad **+14,8 ± 12,3** (databasen, 27 % av händerna). Sämst var kl 15–18 med −24,6 ± 17,2. Det är många jämförelser (8 tidsblock, 7 veckodagar), så risken för slumpträffar är stor.
- **Effekt:** inte uträknad i $/h. Om de sena händerna i passet hade spelats i de tidiga timmarnas takt: +3,5 bb/100 på all volym (0,18 × 19,5), och det är en övre gräns.
- **Säkerhet:** trolig för passlängden, gränsfall för tid på dygnet.
- **Mäts:** EV/100 per timme i passet och per tidsblock, bara på händer spelade efter ändringen.

### Block D – Rakeback: växla GEMs i stora poster och kontrollera nivån i Ocean
- **Vad:** (1) Spara GEMs och växla i poster om ≥3,8 M GEMs ($5 000-posten) eller större. (2) Kontrollera GEM-saldo och Ocean-nivå i klienten. (3) Kräv in eller omförhandla agentavtalet.
- **Varför:** Han har växlat 11 097 500 GEMs till $13 820, ofta i poster om $5–500 (rakebackfilen, 30 köp). Prislistan ger 1 000 GEMs/$ vid $5 och 720 GEMs/$ vid $25 000 (rakebackfilen, blad GEM-prislista). Samma GEMs hade blivit $14 602 i $5 000-poster och $15 413 i $25 000-poster. Uppmätt rakeback: LB 12,6 % (alla PLO6-dagar utan PLO4, 132 dagar) + Ocean 15,8 % av all rake, PLO4 inräknad ($87 555). Inga GEM-köp efter 17 okt (rakebackfilen), så saldot är okänt. Ocean har årsnivåer med 100 Tide Points per $1 rake och nollställs 1 januari (webbkälla: https://pokerfuse.com/latest-news/2026/1/ggpokers-new-ocean-rewards-program-goes-live/ ; https://www.vip-grinders.com/ggpoker-ocean-rewards-2026-rakeback/). Hans rake sedan juni (≈ 8,8 M TP) ligger alltså nära de högsta nivåerna. Den annonserade "cashback"-procenten (24–80 %) går inte att stämma av mot uppmätta 28 %, vilket bör kontrolleras.
- **Effekt:** GEM-posterna ger **+$782 till +$1 593 per 5,5 månader** (+5,7 % till +11,5 % av Ocean-värdet), ≈ +$1–2/h (facit, om prislistan står kvar). Varje procentenhet extra rakeback = **$0,96/h** (rake $78 466 / 821 h). Agentavtalet: okänd effekt. Jag har ingen data om avtalet eller om skulden sedan 2023.
- **Säkerhet:** facit för GEM-posterna, hypotes för Ocean-gapet och agenten.
- **Mäts:** $ per miljon GEMs vid varje växling. Ocean-$ i % av månadens rake.

### Block E – Bankrulle och buffert för räkningar
- **Vad:** Ha pengarna till räkningarna skilda från pokerrullen. Spelrullen för 0.5/1 bör vara ≥$42 000 vid dagens takt.
- **Varför:** SD för faktiskt resultat är 201,6 bb/100 på 0.5/1 och 188,9 på 1/2 (databasen). Netto + RB per vecka: medel −$590, SD $3 340, sämsta vecka −$6 410, 58 % av veckorna negativa (26 veckor). Per månad: sämsta −$14 694 (augusti) (databasen + RB). Uträknat för 0.5/1 med ~43 700 händer per 30 dagar och SD $4 213 per månad:
  - vid +1,45 bb/100 (uppmätt med RB): medel +$633/mån, P(minusmånad) 44 %, 5 %-sämsta månaden −$6 297, risk för ruin 49 % med $10k, 24 % med $20k, 5,8 % med $40k;
  - vid målet +5 bb/100: 5 % ruinrisk kräver $12 175, P(minusmånad) 30 %;
  - vid +10 bb/100: $6 088, P(minusmånad) 15 %.
  - 1/2 med RB: medel −$9 802/mån, SD $7 895. Det finns ingen rulle som klarar ett negativt förväntat resultat.
- **Effekt:** minskar risken att han tvingas ta ut pengar mitt i en nedgång. I $/h: okänd.
- **Säkerhet:** facit för formlerna. Winraten är osäker (±8,3 bb/100).
- **Mäts:** rullen i bb mot kraven ovan varje månad.

### Block F – GG:s regler från 1 december 2026
- **Vad:** Stäng Leakfinder helt, även webbservern och Python-processen, innan GG startas. Starta den först när GG är stängt. Använd bara bordshantering i operativsystemet.
- **Varför:** Från 1 dec får man en varning direkt och måste "completely shut down the prohibited software, including any background processes". Upprepade varningar kan ge "permanent ban". Windows-verktyg som PowerToys/Rectangle är tillåtna. Listan över förbjudna program är inte uttömmande (webbkälla: https://worldpokerdeals.com/blog/ggpoker-third-party-software-ban ; https://www.pokerlistings.com/news/ggpoker-has-tightened-its-policy-on-third-party-software ; https://www.gambling.com/news/ggpoker-bans-all-third-party-poker-software-after-security-incident). Leakfinders nattjobb vägrar redan starta när GG körs, men webbsidorna går att öppna under spel (`/home/claude/leakfinder/PROGRAMBESKRIVNING.md`, avsnitt 0). Ingen av källorna säger något om analys av handhistorik efter spel.
- **Effekt:** okänd i $/h. Utfallet om det går fel är att hela inkomsten försvinner.
- **Säkerhet:** facit för regeltexten, gränsfall för hur GG klassar Leakfinder.
- **Mäts:** noll varningar från klienten.

## 3. Undersökt utan att ge något
- **Antal spelare vid bordet (2–5):** inga säkra skillnader i EV (0.5/1: −14,5/−5,7/−5,8/−3,5, felmarginal ±11–32; databasen).
- **Straddle-bord:** 0.5/1 +55,6 ± 43,3 (n=7 720), 1/2 −21,9 ± 63,8 (n=3 890). Inget tydligt mönster, och raken är högre (30–37 bb/100).
- **Egen stack och motståndarnas stackar** (antal under 60 bb och över 150 bb, snittstack): inga signifikanta skillnader (databasen).
- **Veckodag:** spridning −18,9 till +0,8 bb/100 med många samtidiga tester, inget att bygga på.
- **Leaderboard och volym:** LB-% är platt mot volym per dag (0.5/1: 13,8/9,9/11,2 % vid <1k/1–2k/>2k händer; rakebackfilen). Jag ser inget belägg för att mer volym på en nivå ger högre LB-procent. Dagar med båda nivåerna gav 13,9 % mot 11–12 %, vilket inte är testat för slump.
- **EV Cashout:** bara 33 händer (databasen), alltså ekonomiskt försumbart. EV-värdet för de händerna ser felaktigt ut i programmet (t.ex. OM90341344: ev −$0,96, netto +$91,71), men det påverkar inte helheten.

## 4. Blinda fläckar
- **Projektdokumenten** (t.ex. analys-tid-pa-dygnet-2026-11-23, rakeback-logg) kunde jag inte läsa och därför inte stämma av.
- **Tidszon** i handhistorikens tidsstämplar är okänd.
- **Rakeback efter 15 nov**, aktuellt GEM-saldo, Ocean-nivå och PVI-justering saknas.
- **Agentavtalet** (villkor, belopp, skuld sedan 2023) och **freerolls**: ingen data.
- **PLO4 R&C** (rake $12 153 i okt–nov) finns inte i handdatabasen, så hans totala inkomst är inte fullständig. LB $2 082 föll på dagar helt utan PLO6.
- **Regelbrott per hand** finns bara för 24 nov, så sambandet mellan antal bord och regelbrott är inte mätt.
- **Månadsutgifter för räkningar** är okända, så bufferten utöver spelrullen är inte uträknad.
- **Bordsval** (väntelistor, poolens sammansättning per bord) finns inte i handhistoriken, eftersom GG anonymiserar spelarna.
