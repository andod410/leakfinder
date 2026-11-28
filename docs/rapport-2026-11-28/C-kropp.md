# Agent C – Kropp, hjärna och prestation

Datakälla för alla egna siffror nedan: programmets faktatabell byggd ur en kopia av `/tmp/tod/f.db` (253 354 händer, 290 pass, 1 juni–23 nov 2026; pass = ny start efter mer än 30 min paus). "Regelbrott" = brott mot de 4 sparade preflopreglerna i `/tmp/dj24b/rules.json` (alla nivå "trolig"). "VPIP-avvikelse" = VPIP minus hans eget snitt i samma position, antal spelare, nivå och bordstyp (programmets `fatigue._vpip_dev`). "Inom pass" = varje pass jämförs med sig självt (fixed effects, kluster-SE per pass), med kontroll för halvtimme i passet där det står.

## 1. Sammanfattning

- Passlängden är den tydligaste mätbara faktorn: inom samma pass stiger VPIP-avvikelsen +1,25 procentenheter per timme (SE 0,27) och regelbrotten +0,22 per 100 händer per timme (SE 0,07) (databasen, n=253 354). Rå VPIP: 34,0 % första timmen, 42,6 % efter 4 h.
- Efter en förlorad pott > 175 bb ökar regelbrotten med +1,24 per 100 händer under de nästa 50 händerna (SE 0,38), inom passet och med kontroll för tid (databasen, 105 förluster). Pausregeln på 15 min följdes 2 av 105 gånger, och 0 av 6 gånger sedan 14 nov.
- Mönster som liknar "chasing": pass som ligger mer än 300 bb back efter 2 h fortsätter i snitt 2,61 h till, mot 1,60 h när han ligger mer än 300 bb plus (databasen, 161 pass). 86 pass nådde −500 bb, och 81 736 händer (32 % av alla) spelades efter den gränsen.
- Att ligga back i passet (utan en enskild stor pott) ändrar inte VPIP eller regelbrott på något mätbart sätt. Det som utlöser förändringen är en kort reaktion på en stor pott, plus tröttheten över tid.
- Ingen effekt i $ eller all-in EV kan visas: programmets försiktiga kostnad per regelbrott är 0 för alla 4 reglerna, och all-in EV blir inte mätbart sämre senare i passet. Effekten i $/h är därför **okänd**.
- Sömn, mat, koffein, alkohol, motion och ekonomisk stress finns inte i datan. Här finns bara forskning, plus förslag på en daglig logg på 30 sekunder.

## 2. Åtgärder

**A1. Passtak på 2 h, sedan minst 30 min paus (ny session)**
- **Vad:** Bryt efter 2 h, det programmets STOP_H redan anger. Lägg den totala dagen i block om 2 h med riktiga pauser emellan, i stället för att spela 3–10 h i sträck.
- **Varför:** VPIP-avvikelsen per timme i passet ser ut så här: 0–1 h −4,2; 1–2 h −0,8; 2–3 h +1,9; 3–4 h +4,5; 4 h+ +3,8 pp. Regelbrotten per 100 händer: 2,56 / 3,02 / 3,52 / 4,08 / 4,29 (databasen, n=78 741 / 59 714 / 41 721 / 27 053 / 46 125). Programmet bedömer redan 1–2 h som tydligt sämre än första timmen. Ett nytt pass börjar tight igen: första timmen ligger på −3,3 till −5,4 pp i alla klockslagsblock (databasen). Forskningen säger att vakenhet/uppmärksamhet är det kognitiva område som påverkas mest av trötthet (g = 0,76 för lapses; webbkälla: https://www.med.upenn.edu/uep/assets/user-content/documents/LimDinges2010MetaAnalysis.pdf). Mikropauser ger mindre trötthet (d = 0,35), men ingen säker förbättring av prestationen vid krävande kognitiva uppgifter (d = −0,09). Längre pauser gav mer (webbkälla: https://pmc.ncbi.nlm.nih.gov/articles/PMC9432722/). Teorin om "viljestyrka som tar slut" (ego depletion) replikerades inte: d = 0,04 i 23 labb (webbkälla: https://research-portal.uu.nl/en/publications/a-multilab-preregistered-replication-of-the-ego-depletion-effect/). Därför är det mätbara VPIP-glidet i hans data ett bättre stöd än den teorin.
- **Effekt:** okänd i bb/100. All-in EV inom pass ändras +2,86 bb/100 per timme (SE 1,93), alltså ingen säker försämring (databasen). Postflop mot bet blir resultatet per beslut till och med +0,34 bb bättre per timme (SE 0,12) (allp.pkl, n=64 159). Det är VPIP och regelbrott som glider, inte bevisat pengarna.
- **Säkerhet:** facit på att VPIP och regelbrott glider. Hypotes på att det kostar pengar.
- **Hur effekten mäts:** andel händer efter 2 h i passet. Den har sjunkit från 45,4 % (hela perioden) till 29,5 % sedan 14 nov (17 pass) (databasen). Följ också VPIP-avvikelse och regelbrott per passtimme varje vecka.

**A2. Pausen efter en förlorad pott > 175 bb måste faktiskt tas**
- **Vad:** Efter en förlorad pott > 175 bb: sitt ut på alla bord (sit out next BB), res dig, 15 min. Gör det mekaniskt med en timer på telefonen, utan att först bedöma om du "är okej".
- **Varför:** Inom passet, de nästa 50 händerna: regelbrott +1,24/100 (SE 0,38, z 3,2) och VPIP-avvikelse +1,88 pp (SE 0,94, z 2,0). Efter 100 händer: +0,85 (SE 0,29). Efter 200 händer: +0,51 (SE 0,23) (databasen, 105 förluster). Effekten klingar alltså av, och det är de första ~50 händerna som är mest utsatta. Pausen togs 2 av 105 gånger (programmets definition: ingen ny hand inom 15 min) (databasen). Smith m.fl. fann i online-poker att erfarna spelare spelar mindre försiktigt efter en stor förlust, och kopplar det till "break-even"-effekten i prospektteorin. De föreslår just paus eller bevakning (webbkälla: https://pubsonline.informs.org/doi/pdf/10.1287/mnsc.1090.1044). Högre känslighet för förluster hängde ihop med svårare tilt (n=417), och mer erfarenhet gav inte mindre tilt (webbkälla: https://link.springer.com/doi/10.1007/s10899-012-9339-4).
- **Effekt:** okänd i $. All-in EV under de 50 händerna efteråt: −14,0 bb/100 (SE 21,8), alltså inte säkerställt (databasen). Programmets regelkostnad är 0.
- **Säkerhet:** trolig (z 3,2 på regelbrott, men det är bara 4 preflopregler).
- **Hur effekten mäts:** programmets `_pause_check` (pauser tagna/stora förluster) varje vecka, och regelbrott under 50 händer efter förlusten.

**A3. Stoppgränsen −500 bb och "spela inte längre när du är back"**
- **Vad:** Bestäm passets längd innan passet börjar. Förläng aldrig passet för att "ta igen".
- **Varför:** Pass som är back mer än 300 bb efter 2 h varar 2,61 h till (n=50), mot 1,60 h när de är plus mer än 300 bb (n=34). Korrelationen mellan resultatet efter 2 h och den återstående speltiden är r = −0,18 (databasen, 161 pass ≥ 2 h). 86 pass nådde −500 bb, och 81 736 händer spelades efter gränsen (databasen). Själva spelet blev inte lösare efter −500 bb (VPIP-avvikelse −1,76 pp, SE 0,86, inom pass) (databasen). Risken ligger alltså i att passen blir längre, och det leder till A1-glidet. Tilt hängde starkast ihop med spelproblem i en studie med 291 onlinespelare (r = 0,49). Spelarna själva angav att det enda försvaret var att avsluta passet (webbkälla: https://mdpi.com/1660-4601/17/14/5013).
- **Effekt:** okänd. Det går inte att räkna all-in EV efter −500 bb rättvist, eftersom urvalet bygger på ett dåligt utfall före gränsen.
- **Säkerhet:** trolig när det gäller beteendet (förlängda pass), hypotes när det gäller kostnaden.
- **Hur effekten mäts:** antal händer efter −500 bb per vecka (ska vara 0), och passlängd mot resultatet efter 2 h.

**A4. Sömn: regelbundenhet och minst 7–8 h, särskilt inga perioder med ≤ 6 h**
- **Vad:** Fasta tider för läggning och uppvaknande, och inga nattpass som flyttar dygnet. Passen startar mellan 00 och 06 i 34 av 290 fall (databasen; klockslagen är handhistorikens tid, och tidszonen är inte kontrollerad).
- **Varför:** 14 nätter med ≤ 6 h sömn gav kognitiva brister i nivå med upp till 2 nätter utan sömn, och deltagarna märkte det inte själva (webbkälla: https://academic.oup.com/sleep/article/26/2/117/2709164). Oregelbunden sömn hängde ihop med sämre prestation (r = 0,37) och med en dygnsrytm som låg 2,5 h senare (webbkälla: https://doaj.org/article/98978c03a4da4abb894c69dbfb834eb9).
- **Propavan:** enligt bipacksedeln kan dåsighet och yrsel "påverka reaktionsförmågan" och dagtrötthet nämns, alkohol ska inte kombineras med preparatet, och det är avsett för kortast möjliga behandlingstid (webbkälla: https://docetp.mpa.se/LMF/Propavan%20tablet%20PL_09001bee807a7a10.pdf, https://fass.se/product/19600628000017/pl). Om han tar det regelbundet, eller känner sig seg morgonen efter, ska han ta upp det med sin läkare. Inga råd om dos här.
- **Effekt:** okänd. Den egna närmaste mätningen (timmar sedan förra passet, som inte är sömn) visade inget: efter 4–8 h vila var VPIP-avvikelsen −4,7 pp, efter mer än 14 h −2,0 pp (databasen, 159 pass).
- **Säkerhet:** trolig enligt forskningen, omätt för honom.
- **Hur effekten mäts:** logga sömn och Propavan (se avsnitt 4) och jämför med VPIP-avvikelse och regelbrott under passets första 2 h.

**A5. Koffein, alkohol, mat och vätska**
- **Vad:** Inget koffein senare än ca 6 h före läggning. Ingen alkohol kvällen före ett pass (och aldrig tillsammans med Propavan). Ät före passet och i pauserna. Ha vatten vid datorn.
- **Varför:** 400 mg koffein 6 h före läggning minskade den uppmätta sömnen med ca 1 h, utan att personerna märkte det (n=12; webbkälla: https://pmc.ncbi.nlm.nih.gov/articles/PMC3805807). Dagen efter mycket alkohol var uthållig uppmärksamhet och psykomotorisk snabbhet sämre (19 studier; webbkälla: https://pubmed.ncbi.nlm.nih.gov/30144191/). Hunger förklarade 56 % av variationen i irritation inom personer (n=64, 9 142 mätningar; webbkälla: https://pmc.ncbi.nlm.nih.gov/articles/PMC9258883). Vätskeförlust ≥ 2 % av kroppsvikten försämrade uppmärksamhetskrävande uppgifter (33 studier; webbkälla, pressmeddelande: https://news.gatech.edu/news/2018/07/16/we-get-parched-cognition-can-sputter-dehydration-study-says).
- **Effekt:** okänd. **Säkerhet:** trolig enligt forskningen, omätt för honom. **Mätning:** loggen.

**A6. Rörelse i pauserna**
- **Vad:** 10–20 min promenad eller lätt träning i varje paus mellan blocken.
- **Varför:** Akut träning ger en liten positiv effekt på kognitionen (g ≈ 0,10, 79 studier; webbkälla: https://scholar.lib.ntnu.edu.tw/en/publications/the-effects-of-acute-exercise-on-cognitive-performance-a-meta-ana-2/). Pausen behövs ändå (A1, A2), så att röra sig i den kostar ingen speltid.
- **Effekt:** okänd. **Säkerhet:** gränsfall (liten effekt). **Mätning:** loggen.

**A7. Ekonomisk press: frikoppla räkningarna från dagens resultat**
- **Vad:** En separat buffert för levnadskostnader (t.ex. några månaders räkningar) utanför pokerrullen, och en fast "lön" från rullen en gång i månaden. Då betyder ett förlorat pass inte att en räkning hotas.
- **Varför:** Ekonomiska bekymmer sänkte den kognitiva prestationen hos personer med ont om pengar (webbkälla: https://collaborate.princeton.edu/en/publications/poverty-impedes-cognitive-function/). Senare replikeringar av "scarcity"-priming fann däremot minimal effekt på kognitiv förmåga (webbkälla: https://pmc.ncbi.nlm.nih.gov/articles/PMC8612349). Förlustkänslighet hänger ihop med tilt (Palomäki, ovan).
- **Effekt:** okänd. **Säkerhet:** hypotes. **Mätning:** logga stress (0–10) och jämför den med regelbrott efter stora förluster.

## 3. Undersökt utan resultat

- **Fler bord/händer per timme som orsak till fler fel:** det motsatta. Fler händer/h (±15 min) ger lägre VPIP-avvikelse: −3,50 pp per 100 händer/h (SE 0,27), och färre regelbrott: −0,76 (SE 0,08). All-in EV ändras inte (−0,08, SE 4,13) (databasen). Det kan bero på att han spelar färre bord när han redan är ur balans, men det är inte uträknat. Att minska antalet bord har inget stöd i datan.
- **Klockslag:** inget block avviker säkert när man bara tittar på passets första timme (VPIP-avvikelse −3,3 till −5,4 pp, regelbrott 2,15–3,19/100, överlappande felmarginaler) (databasen). Råa skillnader mellan blocken följer passlängden: 00–06 har snitt 3,0–3,4 h in i passet, 06–12 har 1,5–1,7 h.
- **Att ligga back i passet:** > 150 bb ger VPIP +0,43 (SE 0,50) och regelbrott +0,25 (SE 0,14). > 300 och > 500 bb ger ingen effekt (databasen).
- **Postflop-tilt:** efter en förlust > 175 bb ändras andelen syn/höjningar mot bet +0,48 pp (SE 0,94), och resultatet per beslut +1,53 bb (SE 0,82). Ingen försämring (allp.pkl, 2 637 beslut i fönstret).
- **Vila före passet som ersättning för sömn:** ingen koppling (r = 0,13 mot VPIP-avvikelse, k=139 pass).

## 4. Blinda fläckar och enkel logg

- **Saknas helt:** sömnlängd och tider, Propavan (dag/dos), koffein, alkohol, måltider, träning, dagsljus, vätska, stress/räkningar, humör. Ljus och vätska har dessutom bara svagt eller pressmeddelandebaserat stöd i forskningen här.
- **Begränsningar i datan:** regelbrotten bygger bara på 4 preflopregler med försiktig kostnad 0, så pengaeffekten går inte att räkna. Handhistoriken har bara starttider, så pauser och bordsantal är uppskattningar. Klockslagens tidszon är inte verifierad. Regelfilen är från 24 nov och kan skilja sig från den han använder nu.
- **Logg (30 s före passet, i ett kalkylark):** datum · läggtid och uppvaknande · sömnkvalitet 1–5 · Propavan ja/nej · alkohol kvällen före (antal glas) · koffein (antal koppar, sista klockslag) · åt inom 2 h före passet ja/nej · träning ja/nej · stress/ekonomi 0–10 · humör 1–5. Efter passet: tog pausen efter stor förlust ja/nej. Efter 6–8 veckor (cirka 40+ pass) kan varje faktor kopplas mot VPIP-avvikelse och regelbrott under passets första 2 h, med samma metod som ovan.
