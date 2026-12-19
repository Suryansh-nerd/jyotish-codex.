# Gap report (digests3) - 19 Dec 2026

Method note: archive.org advancedsearch (python3 -I urllib), metadata API, and `_djvu.txt` downloads into `/home/claude/astro/corpus2/`. Checks for each book: first 2,000 chars, a middle passage, a stop-word/English-ratio test, Devanagari count, and 6-word shingle overlap against the known KP Reader III file (`corpus/JyotishK.P.ProgenyRomance.txt`).

## 1. English Lal Kitab - NOT FOUND (no readable English text available)
Searched: catalog.json and ranking.csv for lal / kitab / lalkitab / varshphal / farmaan / teva / red book; advancedsearch queries on title "lal kitab", "lalkitab", subject, description, language eng, "red book astrology", "farmaan", "teva" (title).
Downloaded and tested (all in corpus2/):
- `LalKitabEdition1952Part1Of3`, `...Part2Of3` (labelled English): OCR is random-character noise; unusable. Part 3 download failed (HTTP 500) and would be the same scan family.
- `LALKITAB1941URDUEDITION`, `LalKitab1942`: Urdu script mis-OCR'd as Latin symbols; unusable.
- `Pt.RoopChandLalKitab.11952`: Hindi scan with garbled OCR; unusable.
Other items seen in the catalog and judged not English: `lal-kitab-amrit-rohit-sharma-2` (Hindi, noisy), `LALKITABUPAYONSAHIT`, `lalkitabist75_gmail*`, `asli-prachin-lal-kitab*`, `lal-kitab-1952-grammer-portion` (Hindi), `lal-kitab-1939_202006` (Urdu), `LalKitab1941` (known unreadable). `my-item_20241217_2346` ("Jyotish lal kitab", Future Point) has clean Devanagari Hindi (about 337k Devanagari characters); it is a possible Hindi source if a Hindi digest is acceptable (not done: task asked for English).
Result: `jyotishlalkitabb.m.gosvami` (already digested) remains the only usable English Lal Kitab. No digest written.

## 2. Other KP books - FOUND (item `kp-readers` on archive.org holds the full set)
Important finding: the earlier corpus files for Readers IV-VI were missing or stubs. The `kp-readers` item contains separate djvu text files for Readers 1-6 and more.
- Reader I (Casting the Horoscope): already in `corpus/kpreader-1-casting-the-horoscopepdf.txt` (300 KB, 0.5% shingle overlap with Reader III - distinct). NOT digested (limit of 3).
- Reader II (Fundamental Principles): already in `corpus/kpreader-2-fundamental-principles-of-astropdf_201602.txt` (756 KB, distinct, 0.5% overlap). NOT digested. (Note: the sibling file `kpreader-2-...astropdf.txt` without _201602 is Reader III, as the earlier digest said.)
- Reader IV (Marriage, Married Life and Children): downloaded `kp-reader-4-marriage.txt` (487 KB; 8.5% overlap, distinct). DIGESTED -> `kp-reader-4-marriage.md`. Old corpus file `kpreader-4-...` is only an 8 KB stub.
- Reader V (Transit - Gocharapala Nirnayam): downloaded `kp-reader-5-transits.txt` (663 KB). 39.8% shingle overlap with Reader III, consistent with the notice inside the file that pages 36-185 repeat Reader III. DIGESTED (transit-specific parts only) -> `kp-reader-5-transits.md`.
- Reader VI (Horary Astrology): downloaded `kp-reader-6-horary.txt` (597 KB; 2.4% overlap, distinct; OCR fair). DIGESTED -> `kp-reader-6-horary.md`.
- Also downloaded, not digested: `in.ernet.dli.2015.128044.txt` ("Krishnamurti Padhdhati Vol-I (Advanced Stellar Astrology)", English, 1.1 MB, 5.1% overlap with Reader III, so distinct). Candidate for a later round.
- Other KP titles listed in items `kp-readers` and `krishnamurti-padhdhati-vol-3-english` but not fetched: "Astro secrets & KP" Parts 1-6, K-P Dynamics, How to Judge Longevity (two versions), Jyotish-KP-the-Times-Horary-Astrology, K-P-basics-of-Nakshatra-Padhathi, K-P-Progeny-Romance (453 KB, a different file from the corpus `JyotishK.P.ProgenyRomance.txt`, which is Reader III), KP Ezines 2007-2021 (the corpus `kp-readers.txt` is just the 2015-2020 Ezine file).
- Not found by search: "Predictive Stellar Astrology" and "Stellar Astrology" as separate titles (Predictive Stellar Astrology is Reader III).

## 3. Other classical texts
- Bhavartha Ratnakara: FOUND clean English (B.V. Raman translation) as `in.ernet.dli.2015.134838` (identical text in `in.ernet.dli.2015.142241`). DIGESTED -> `in.ernet.dli.2015.134838.md`. The older corpus files for this title are Devanagari garbage (`BhavarthaRatnakaraByBVRaman`) or a 37 KB extract (`BhavarthaRatnakara`).
- Hora Ratnam (Bala Bhadra): FOUND English Part One with Santhanam's notes as `Book11.HoraRatnam10NoOCR` (1.3 MB, good OCR). DIGESTED (sampled, about 10% read) -> `Book11.HoraRatnam10NoOCR.md`. Part Two was never translated.
- Sarvartha Chintamani: `in.ernet.dli.2015.241659` is mis-titled (it is the Upakhyanamala story anthology); other copies are Sanskrit/Hindi (`sarvartha-chintamani-mahidhar-sharma`, Panjab Univ. manuscripts). No English text. Not digested.
- Chamatkara Chintamani: only Sanskrit/Hindi items found (`chamatkar-chintamani*`, `chamatkara-chintamani-*`; corpus copies are mostly Devanagari). No English edition located. Not digested. (Hora Ratnam cites Chamatkara Chintamani for Ketu results, so some content is reachable second-hand.)
- Jataka Bharanam: only Sanskrit/Hindi items (`jataka-bharanam`, `jatakabharanaof...`). No English. Not digested.
- Jataka Desh Marga (Jataka Deshmarga): no archive.org title match.
- Limit reached (2 digests) so no further text from this category was taken.

## Files written
/home/claude/digests3/: kp-reader-4-marriage.md, kp-reader-6-horary.md, kp-reader-5-transits.md, in.ernet.dli.2015.134838.md, Book11.HoraRatnam10NoOCR.md, gap-report.md.
Downloads in /home/claude/astro/corpus2/ (text only). Scripts used were in /tmp. No other files touched.
