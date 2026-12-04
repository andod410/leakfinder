# Ändringar i 2.91 (2026-12-03)

1. **Språkpaket (beställt 23–24 nov, byggt 3 dec).** Språkväljare i menyn (flagga + namn): 🇸🇪 Svenska (standard),
   🇬🇧 English, 🇩🇪 Deutsch, 🇪🇸 Español, 🇫🇷 Français, 🇳🇱 Nederlands. Valet sparas i programmets inställningar
   (nyckeln `lang`).
   - Ny modul `i18n.py`. Programmet skrivs fortfarande på svenska; allt som lämnar programmet översätts efteråt,
     segment för segment: HTML-sidorna (textnoder, title/placeholder/aria-label/alt, strängar i JavaScript),
     JSON till sidorna, sessionsfilen (Markdown: rubriker, tabellceller, rader) och textfilerna i djupanalysens zip
     (LÄS_MIG byter också namn, t.ex. READ_ME.txt).
   - Tal, kort, hand-id, positioner och solverns namn byts mot platshållare före uppslaget – siffrorna ändras aldrig.
   - Handhistorik (<pre>, kodblock i sessionsfilen), formulärvärden, länkar och enstaka ASCII-ord i JavaScript/JSON
     (nycklar som jämförs i logiken) översätts inte.
   - Kataloger `plo_leak/lang/<kod>.json`, cirka 5 700 segment per språk: allt som visades i en genomgång av alla
     sidor med riktiga händer (24 nov – 2 dec) och i hela testsviten, plus texter ur mallar och kod. Saknas ett segment
     visas svenska och segmentet loggas (`i18n.missing`).
   - Nytt språk = ny fil i `lang/` och en rad i `i18n.LANGS`.
   - Svenskt läge: ingen ändring av utdata (förutom språkväljaren och `<html lang>`).
   - **Begränsningar:** tal och datum skrivs som förut (t.ex. "1 315", "2026-12-01") i alla språk. CSV- och
     JSON-filer i djupanalysen är data och översätts inte. Pokertermerna på tyska, spanska, franska och
     nederländska bör granskas av någon som spelar på respektive språk.
2. **Rättat efter den oberoende granskningen av 2.91 (4 dec):**
   - Handhistoriken i sessions-zippen översattes – nu översätts bara LÄS_MIG, METOD och sessionsfilerna (.md, där
     handhistoriken ligger i orörda kodblock). En fil som inte går att översätta behålls på svenska i stället för att
     försvinna. LÄS_MIG får namn efter språket i alla fem (READ_ME, LIESMICH, LEEME, LISEZMOI, LEESMIJ).
   - JavaScript läses nu med en riktig genomgång (kommentarer och regex-literaler hoppas över). Strängar som används
     som nycklar eller jämförs i logiken (`x.status==='väntar'`, kortkommandot `k==='ö'`, getElementById …) översätts
     aldrig, och enstaka ord i JSON (statusvärden) är data. Template-literaler översätts med uttrycken orörda; varje
     skript kontrolleras med `node --check` i alla språk (280 skript, 0 fel).
   - Uppspelaren, Träna, jobbraden, handlistan och rakeback-kalkylatorn: 46 nya texter översatta.
   - LÄS_MIG/METOD: kolumnvärdena i CSV-filerna står inom `…` och översätts inte (så att beskrivningen stämmer med
     filerna). Instruktionen till Claude i sessionsfilen översätts som hela meningar (bröts tidigare mitt i).
   - River-bluff-regeln: "Ny färg kräver ett kort i färgen" = ny *flush* (inte ny *suit*) i en/de/es/nl.
   - Nedladdad export-JSON (bilaga) översätts inte (samma värden som CSV-filerna). PokerStars- m.fl. hand-id och
     positionerna LJ/MP/EP blir platshållare.
3. **Från granskningen av 2.90:** avvikelselistan på sidan Sessioner visar korten; i sessionsfiler med flera pass
   visas veckotabellen bara en gång.
4. Tester: `tests/test_v291.py` (platshållare, tal/kort/hand-id, HTML-attribut och JS-escaping, Markdown-tabeller
   och kodblock, JSON-nycklar, katalogkvalitet för alla fem språk, språkbyte och sidor på engelska, svenskt läge
   oförändrat, handhistorik orörd i zippen i alla språk, jämförelser i JS orörda, giltig JavaScript i alla språk,
   samma siffror på sidorna i alla språk). `tests/conftest.py`: `PLO_I18N_COLLECT=<fil>` samlar textsegment ur testerna (katalogbygget).
   Hela sviten: 372 godkända.
