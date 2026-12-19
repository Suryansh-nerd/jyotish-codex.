# Jyotish project
Goal: build a codex of Vedic astrology knowledge from free archive.org books and use it to read charts.
## Rules
- Do all chart work and checks yourself in the workspace. Never send the user to AstroSage or similar sites.
- Compute positions with Swiss Ephemeris (pip install pyswisseph --break-system-packages), Lahiri, whole-sign. See scripts/chart.py.
- Present tradition's view; no fear-based predictions (death, widowhood, illness). Remedies only on request.
- Quote at most short phrases from books; digests are in our own words.
## Library
- archive.org must be allowed on claude.ai (Settings > Capabilities). Rebuild with: scripts/catalog.py -> fetch.py -> rank.py (corpus ~2.9 GB, not stored in git; ~5,370 texts).
- data/ranking.csv lists readable books (word count, OCR quality, Devanagari share). Prefer good-English, skip poor OCR.
- Core ids: BPHSEnglish, ParasharaHoraSastra, BrihatJataka2ndEd.ByVSubrahmanyaSastri, PrasnaMargaBVR, LalKitab1941.
## Codex (codex/)
One file per book or topic: rules, source id and edition, chapter refs. Write in stages; start with Parashara.
## Status
Done: Jaimini Sutras read in full; BPHS ch.24 sampled. Next: Parashara digest, then Brihat Jataka, Saravali, Phaladeepika, Prasna Marga, Tajika, KP.
Update: codex/parashara-bphs.md parts 1-2 done (vol.1 ch.24, 34, 36-38). Vol.2 (dashas) not fetched yet. Next: Brihat Jataka.
