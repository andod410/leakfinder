# Ändringar i 2.90 (2026-12-03)

1. **Preflop mot solvern per session (nytt, Andreas 3 dec).** På sidan Sessioner (en session) och i sessionsfilen:
   - **Per läge:** fold / syn eller limp / höj – du i passet, solvern (snittet av solverns frekvens för just de
     händer du fick i passet) och ditt snitt i hela urvalet.
   - **Avvikelser i passet:** spelade händer som solvern spelar handlingen < 10 % (klart fel < 1 % markerat) och
     foldade händer som solvern spelar > 70 %. Per hand: kort, läge, grupp, solverns fold/syn/höj, din handling och
     resultat mot fold (all-in EV + insatt före beslutet, samma mått som Solver-sidan). Summa för de spelade.
   - **Blandning per handgrupp:** grupper med minst 20 beslut i ett läge (hela urvalet, grupper du fick i passet):
     din fördelning mot solverns snitt; ⚠ när någon handling skiljer mer än 30 procentenheter. Fångar t.ex. att
     solvern 3-bettar en grupp 10 % och synar 90 % men du alltid 3-bettar – varje enskild hand bedöms annars "ok".
     (Efter granskningen: grövre grupper, senaste 60 dagarna och flagga med 95 %-intervall – se punkt 6.)
   - **Per vecka (8 veckor):** avvikelser och klara fel per 100 händer, resultat mot fold för spelade avvikelser.
   - Solversiffrorna visas bara när GG är stängt (samma solvergrind som Solver-sidan). Ny modul `solversession.py`.
2. **Bordet i sessionsfilen visas i spelordning:** "flop · turn · river" (tidigare sorterat efter valör, hittat 24 nov,
   OM118118031).
3. **Timme för timme summerar till samma kostnad som tabellen per regel.** Timtabellen använde den krympta
   ("försiktiga") kostnaden per regel, sessionen och tabellen per regel regelns kostnad – passet 1 dec visade −1,2 bb
   mot −29,0 bb för samma 36 brott. Nu används regelns kostnad och samma urval (första beslut där en regel gäller,
   sedan brott) i timtabellen. Fokuspunkten för sessionslängd använder fortfarande den krympta kostnaden.
4. **GG-spärren aktiv igen (Andreas 3 dec: "GG-spärren kan du aktivera").** Körs GG när programmet startas vägrar det
   starta (ingen j/n-fråga längre), och programmet stänger sig om GG startas medan det körs. GG förbjuder
   tredjepartsprogram som körs samtidigt från 1 dec 2026.
6. **Rättat efter den oberoende granskningen (3 dec):**
   - GG-stängningen dödar nu också arbetsprocesserna (natt- och förberäkning) innan programmet avslutas. Tidigare
     levde de kvar och räknade klart medan GG körde. Kommandoradsversionen stänger sig också om GG startas.
   - "Klart fel" har samma definition överallt: solvern gör din handling < 1 %, spelad eller foldad. Tidigare visade
     avsnittet bara spelade (t.ex. 6 mot 8 överst för passet 1 dec; AAKK foldad i SB räknades inte).
   - Resultatet mot fold för passets spelade avvikelser visas med 95 %-felmarginal och en förklaring att det är mot
     fold och säger lite i ett enskilt pass (passet 1 dec: 39 händer gav +32,0 bb ± 212 bb).
   - Blandning per handgrupp: grövre grupper (de fina nådde 20 beslut i bara 4,6 % av besluten), senaste 60 dagarna,
     och flagga när ditt 95 %-intervall (Wilson) ligger helt utanför solverns snitt ± 10 procentenheter (en fast
     gräns på 30 procentenheter missade säkra skillnader vid stort n och flaggade brus vid litet n).
   - Veckotabellen visar perioder utan solverbeslut och etiketter från första till sista hand (ofullständig vecka syns).
   - Run-it-twice markeras på bordsraden. GG-sidan för nedladdning säger "körs eller okänt". Inaktuella kommentarer och
     PROGRAMBESKRIVNING (ny 7.5) uppdaterade.
5. Tester: `tests/test_v290.py` (avvikelsegränserna, blandningen 10/90, sessionsfönster och delpass, summor, bordet,
   timtabellen mot sessionens kostnad på riktiga händer, GG-spärren, sidan och filen med och utan GG, klara fel
   bland foldar, Wilson-flaggan, veckor utan beslut, pass utan beslut, arbetsprocesserna). Hela sviten för 2.90: 342 godkända.
