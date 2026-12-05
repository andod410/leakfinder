# Poolens range vid showdown på river (5 dec 2026)

Underlag för framtida frågor och simuleringar. Sammanfattning och tolkning i Claude-projektet:
`analys-poolens-range-river-showdown-2026-12-05.md`.

- **fordelning.csv** – antal visade motståndarhänder per nivå (`stake`), grupp, storlek och handkategori.
  - `grupp`: `HU_bettor` (första river-bet, heads-up, ingen höjning, synad), `HU_caller` (synade river-bet),
    `HU_checkdown` (checkat ned), `ovrigt_flera_eller_hojning` (fler än två vid showdown eller höjning på river).
  - `storlek` (bara bettor): % av potten före beten, `<50`, `50-75`, `75-<100`, `pott` (≥ 99,5 %; pot limit, så pott är max).
  - Kategorier: hogt_kort … fargstege, räknade med `plo_leak.cards.best_omaha` (2 hålkort + 3 bord).
- Urval: alla händer i databasen 1 jun – 23 nov + GG-zippar till 3 dec (~270 000 händer), alla motståndare
  som visade 6 kort på river, även utan Hero i handen. Potter med all-in före river borttagna. Hero räknas inte.
- **bygg_rader.py** / **tabell.py** – skripten (läser `f.db` och råa zippar; körs mot Andreas lokala data).
- Förbehåll: bara synade bets visar korten. Kategorin säger inte styrkan på det specifika bordet.

Handhistorik och korten själva ligger inte här (lagringsregel: bara på Andreas dator).
