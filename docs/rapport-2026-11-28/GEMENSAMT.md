# Gemensamt underlag för rapportagenterna (läs först)

**Uppdrag från Andreas (ordagrant):** "Jag vill ha en KOMPLETT rapport på ALLTING jag kan påverka som gör mitt spel bättre."

**Spelaren:** Andreas, svensk, proffs. PLO6 (6-korts Omaha) på GG Poker, 5-max, 100 bb. Mest $0.5/$1 och $1/$2. Pokern är hans levebröd; han betalar räkningar med vinsten. Spelar 6–8 h/dag, ofta flera bord. Mål: maximal $/h, 5–10 bb/100. Senaste två veckorna stor otur i all-ins (≈ $6 300 under all-in EV) och dessutom negativt all-in EV på $1/$2.

**REGEL 0 (gäller allt du skriver, Andreas krav):** "aldrig gissa eller svara sannolikt när det gäller poker". Varje påstående med en siffra eller om range/utfall/beslut ska vara uträknat eller hämtat ur data/källa, med källan på samma rad: (databasen, n=…), (allp.pkl, n=…), (projektdok X), (webbkälla: URL). Det som inte är uträknat skrivs inte, eller märks "inte uträknat". En generell tabell får inte användas för ett specifikt läge. Effekt i $/h eller bb/100 anges bara när du räknat den; annars "okänd".

**Data (bara läsning; kopiera om du ska skriva):**
- `/tmp/tod/d.pkl` – pandas, en rad per hand 1 juni–23 nov 2026 (253k). Kolumner bl.a. t (tid), stake ('0.5/1','1/2','0.25/0.5'), money ($ resultat), ev (all-in EV i **bb**, alltså ×2 för $ på 1/2), id, sess. Kontrollera kolumnerna själv.
- `/tmp/pfall/allp.pkl` – postflop-beslut för Hero (1 juni–21 nov): street, facing, action, hand, players, board_paired, from_here_bb (resultat från beslutet räknat med all-in EV, fold=0), villain_hand, day/ts m.m. Kontrollera kolumnerna.
- `/tmp/tod/f.db` – programmets SQLite (tabell hands: id, blob = zlib+pickle av Hand-objekt, raw). Hand har actions (street, player, kind, added, to, allin), positions, board, hole['Hero'], shown, date, sb, bb. Hero heter 'Hero'.
- `/tmp/dj24b/` – djupanalys 24 nov (hands.csv, preflop.csv m.m.), `/tmp/z1624`, `/tmp/z0911` – råa GG-handhistoriker 24 nov.
- Programkod: `/home/claude/leakfinder` (plo_leak/…). Handvärderare: `from plo_leak.cards import parse_cards, best_omaha`. All-in EV: `plo_leak.ev.allin_ev`. Kör med `sys.path.insert(0,'/home/claude/leakfinder')`.
- Projektdokumenten (Projects-verktyget: project_search / project_read): START-HAR.md, strategi-2026-11-20.md, arbetsregler-analys.md, fuskblad-preflop-2026-11-19.md, rakeback-logg.md, coachgranskning-2026-11-15.md, analyser 19–24 nov m.fl. **Skriv aldrig till projektet.**

**Förbjudet:** visa solverfrekvenser, gå in på solversidor (PLO Mastermind), ladda ner något, ändra kod eller databaser, skriva till projektet. Webbsökning är tillåten för forskning (citera URL).

**Leverans:** skriv din rapport till den fil som står i ditt uppdrag, på svenska. Format:
1. Sammanfattning (högst 10 rader).
2. Åtgärder, en per block: **Vad** han gör annorlunda · **Varför** (belägg med källa) · **Effekt** (uträknad, eller "okänd") · **Säkerhet** (facit/trolig/gränsfall/hypotes) · **Hur effekten mäts**.
3. Det du undersökte och som INTE gav något (så att det syns).
4. Blinda fläckar: vad du inte kunde undersöka och vilken data som saknas.
Håll dig under cirka 1 800 ord. Du har inte sett de andra agenternas arbete och ska inte leta efter det i /tmp/rapport.
