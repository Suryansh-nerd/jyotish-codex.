# KP Reader No. III ("Krishnamurti Padhdhati - Predictive Stellar Astrology") - digest, own words

Source text: `/home/claude/astro/corpus/JyotishK.P.ProgenyRomance.txt` (29,358 lines, ~153k words). Line numbers below (L####) refer to that file.

## IMPORTANT identity note
All four files in this batch are the SAME book: K.S. Krishnamurti's Reader No. III (title page reads "Reader No. Ill", contents list runs from "Krishnamurti System" to "Road to success", Vimshottari/Udu dasa, Hora, Dictionary). I checked: 6-word shingle overlap between the copies is 87-89% (the rest is OCR noise), and anchor passages (sub table entry 1 and 249, "Rule is ever universal to find out the significators", Time of Marriage, Rectification) appear in each. Despite its filename this copy is NOT about progeny/romance, and `kpreader-2-fundamental-principles-of-astropdf` is NOT Reader II. So there is one real digest (this file); the other three get short pointer notes. This copy was chosen as the base because it has the lowest stray-symbol rate (0.02% vs 0.16-0.30%) and an intact contents page.

## Coverage statement (honest)
Method: `sed -n` chunks with a filter that drops lines under 25-40 characters (this removes table debris and page numbers).
- Read in detail (roughly full): L703-1790 (zodiac, 27 stars, sub idea, sub construction); L3560-4420 (what each star-lord gives per lagna, sign/star/sub roles, twin-birth arguments, start of the 249-sub table); L6040-6420 and L6900-8420 (how to use star/sub, benefic vs malefic, cusp sub-lord of ascendant and 2nd cusp tables, worked examples of father/mother/child/marriage/education/first job, longevity method headings); L15574-16130 (marriage, partnership); L16225-16800 (overseas, scholarship, higher studies); L24156-24760 (dasa principles, Phaladeepika quotes, Kendra-adhipathya).
- Read in part (first 30-120 lines of each chapter, plus targeted greps): finance and fortune (L9125-9160), retirement (L10134), lottery/luck (L10166), borrowing and free from debts (L10527, L11175), brothers/mother (L11651, L11860), house to dwell in / purchase (L11980, L12344), conveyance (L12826-12932), education (L13284, L13596), loan/building (L14040), disease/blindness/heart (L14440, L14848, L15171), speech (L15370), profession (L16791-17000, L19213-19420), business (L19488), transfer/promotion (L20505-20560), politics/minister (L21531, L21778), friends/gifts/imprisonment (L22025, L22280, L22304), spiritual life (L22436), query list (L23215-23350), swa-bhukti and progression (L25476, L25772), horary and rectification (L26184, L27165).
- NOT read (skipped on purpose or only seen as headings): the long star-by-star descriptions of body parts/diseases (about L1790-3560), the per-sub delineations of all 249 subs (L4315-6040; only entries 1-17 and 249 seen), the planet-by-planet "lord of constellation in house N" delineations (about L6420-6900), most of the Reader's reader letters and most case-chart tables (L8420-9100, 9900-15500 beyond the samples above), Hora and the dictionary (L27259-29277), ashtakavarga and annual horoscope details (L25824-26184), gem and dress chapters (L22642-23650, only opening lines seen).
- Rough share read: about 25-30% of lines, concentrated on theory and the rule-bearing chapters. Treat the digest as complete for method, partial for the long delineation lists.
- OCR quality: English prose is good. Numeric charts, cusp tables, and many degree figures are scrambled; Tamil/Sanskrit terms are variably spelled (Kethu/Ketu, Sani/Saturn). Book prints a few typos of its own. I give no degree figure that I could not see, except where I recomputed (marked VERIFIED).

---

## 1. Basic KP layout (ch. "Krishnamurti System", "Constellations", "Role of sub")
- Zodiac: 12 signs; 27 stars of 13deg20' each; each star is ruled by a Vimshottari lord in the usual order starting Ketu, Venus, Sun, Moon, Mars, Rahu, Jupiter, Saturn, Mercury, so each planet owns three stars 120deg apart (L703-1100). Each star has four quarters (padas) of 3deg20'.
- KP's key move: each star is cut into 9 subs, in the same order and in the same proportion as the Vimshottari years (L1366-1450). The first sub belongs to the star's own lord and the rest follow in dasha order.
- Sub width: each planet gets (its Vimshottari years) x 6 2/3 minutes of arc inside every star (800' / 120 years). The book lists: Sun 40', Mars and Ketu 46'40", Moon 1deg6'40", Rahu 2deg, Jupiter 1deg46'40", Saturn 2deg6'40", Mercury 1deg53'40", Venus 2deg13'20" (L1420-1440; the Mercury and a few other figures are lightly garbled in OCR but follow from the formula).
- Why 249: 27 x 9 = 243 subs, but some subs straddle a sign boundary, and each piece counts separately because the sign lord changes -> 249 (L1606). VERIFIED: I rebuilt the sub list with a script (`python3 -I`): 243 subs, 249 after splitting at the 12 sign boundaries.
- Reading a position: sign lord / star lord / sub lord. Book's metaphor: planet = the source (the bulb); sign = strength (the reflector); star lord = nature of the result (colored slide); sub lord = whether the result happens, helps or harms (ch. "Role of sub", L3773-4320).
- Table sample given in the book: sub 1 of Aries = Mars/Ketu/Ketu, 0 to 0deg46'40"; sub 2 = Mars/Ketu/Venus, 0deg46'40" to 3deg; ... sub 249 = Jupiter/Mercury/Saturn, 27deg53'20" to 30deg (L4332, L6041). VERIFIED against my rebuilt table: the first Aries subs end at 0deg46'40", 3deg, 3deg40', 4deg46'40", 5deg33'20", 7deg33'20" - the same boundaries the book prints.
- Each of the 249 subs also gets a one-line list of body parts / diseases / occupations (e.g. sub 2 "Service, headache, trance, eye trouble..."). Not digested here beyond noting they exist (L4315-6040).

## 2. What the sub does (the central claim)
- Star lord says WHAT matter a planet or cusp refers to; sub lord decides WHETHER it is favourable, delayed, denied, or turns into the opposite (L3770-4320, L6150-6200). Book's phrase: "it is the sub and sub alone which decides" (about the single sign/star/sub point).
- Twin-birth argument (the book's justification): same planets and signs, but cusps move several degrees in minutes, so the cusp's star/sub changes. Examples: Meridian in Taurus-Rohini with sub of Saturn (petrol trade) vs sub of Mercury (cotton/silk); Meridian in Leo-Purvaphalguni sub Jupiter (law/education) vs 27deg Leo-Uttaraphalguni sub Sun (medicine); Mars-sign Venus-star Jupiter sub (animal husbandry) vs Saturn sub (slaughterhouse), L3900-4010.
- Sub-lord favourability rule (condition -> result):
  - Star lord signifies a good house + sub lord signifies 6/8/12 (or is the lord of the sign's evil houses) -> promise spoilt, loss or disappointment (L6950-7050, L7480-7560). Book example: a planet in the star of Mars (lord 4 and 11) in the sub of Saturn gives a clean gain; in the sub of Jupiter (lord of 12) it gives loss, separation.
  - Star lord signifies unfavourable houses + sub lord a benefic -> only temporary relief.
  - Sub lord signifies 11 or 2 (and not 5/8/12) -> gain/pleasure; signifies 6 -> borrowing; 8/12 -> lending, repayment or loss; 3 -> via brother; 4 -> property bought or sold depending on 11 or 12 link (L7560-7590).
- Stage by stage inside a star (L6060-6140): the book explains how successive subs of one transiting planet in one star show successive phases of an event: e.g. significator of marriage moving through the subs of Venus -> Sun -> Moon -> Mars -> Rahu -> Jupiter -> Saturn -> Mercury -> Ketu in Purvaphalguni gives negotiation, decision, terms, preparations, invitations, wedding, departure of guests, honeymoon, temple visit. Treat as the book's illustration, not a rule table.

## 3. House ownership, occupancy and significators (how a planet "signifies" houses)
Terms used by the book (L7000-7120, L16630-16700):
- "Owner" of a house = lord of the sign in which the cusp falls (if two or three cusps fall in a planet's signs it can own two or three houses).
- "Occupant" = planet inside the bhava as bounded by cusps (the book gives houses as cusp-to-cusp spans, e.g. 9th "extends from 5deg40' Cancer to 8deg40' Leo", L16620).
- A planet is the "significator" of the house(s) occupied or owned by the lord of the star it sits in; the source and strength is not what the planet itself owns or occupies (L6150-6300, L7470). Rahu and Ketu are read as agents of (a) their star lord, (b) their sign lord, (c) planets conjoined with them, and the book says they are stronger than ordinary planets (L6890-7000, L16065, L16000-16030).
- Strength order, as stated in the book (L16640-16650 and L22286-22300 where it is written as a numbered "universal rule"):
  1. Planets in the star of the occupant(s) of the house - strongest.
  2. Occupants of the house.
  3. Planets in the star of the owner(s) of the house.
  4. Owners of the house.
  5. (extra tier in the gift passage and the marriage example) planets conjoined with or aspected by those above, with nodes standing in for what they are conjoined to.
  General line: occupant of a star beats the star lord; star beats sign; occupant of a sign beats the lord of the sign.
  Note: this is the book's four-step order plus an extra fifth tier. The common "four-step KP rule" taught elsewhere matches steps 1-4; I did not find a differently numbered list in the sampled parts.
- A planet with no tenant in its star "gives its own house results" (e.g. Sun with none in its star gives lagna results when it owns the lagna, L7600).
- If the star lord both occupies and owns, the occupied house is predominant over the owned house (L6270-6360 examples: Sun in star of Moon in 9 and owning 12 -> read 9 first, 12 second).
- Planets in the same star are read separately by their subs: the book's own study of conflicting results in one star led it to the sub idea (L8000-8090).

## 4. Cusp sub-lord vs significators (what KP uses cusps for)
- Cusps are placed with Raphael's Table of Houses and Krishnamurti ayanamsa subtracted (ayanamsa given as 22deg40' for one year, 23deg20' for 1969, L20681, L21543). Houses are cusp-to-cusp bhavas from Raphael's Table of Houses (my inference: a Placidus-type table; the word "Placidus" does not occur in the book).
- Cusp analysis recipe given by an editor in the overseas chapter (L16250-16290): note the star and sub of the cusp; the planets in the star of the cusp's star lord are significators; if none, the star lord itself; the sub lord of the cusp is "a very strong significator" if any planet sits in its star.
- The decisive cusp-sub-lord statements in the sampled text (condition -> result):
  - 12th cusp sub lord signifies 3, 9 or 12 (preferably 9) -> foreign travel/going abroad, in conjoined periods of significators of 3, 9, 12 (L16390, L16690).
  - 5th cusp sub lord signifies 2, 5 or 11 -> child promised; signifies 1, 4 or 10 -> no child (the book explains 1/4/10 as the 12th from 2/5/11) (L23335).
  - 2nd cusp sub lord: Mercury = talkative, Mars = blunt, Saturn = slow speech, Jupiter = wise talk, Venus = talk of the other sex or romance, Rahu/Ketu = speech defect (L15385-15395). Also: sub lord of 2nd signifying 1+2 = earns by own effort; 2+6 = service; 1+7+10 = business; 2+8 = legacy/insurance gains (L7300-7350).
  - 10th cusp sub lord (profession): the book has a long Sun-by-house list as a model: Sun significator of 1 = independent, leader; of 2 = bank/cash/auditor; of 3 = journalism, transport, writing; of 4 = property/boarding house; of 5 = speculation, entertainment, children's field; of 6 = labour/public health/service; of 7 = mediator, judge, diplomat; of 8 = tax, insurance, wills; of 9 = export, university, religion; of 10 = management, govt rise; of 11 = politics, clubs; of 12 = prison/hospital/secluded work (L19213-19410). The same method applies to each planet as sub lord. Count claimed: 249 cusps x 9 planets x 12 houses = 26,892 classifications (L19405).
  - 7th cusp sub lord (business/partnership): success or not of business is judged from the significator of 7 and the 7th cusp sub lord; a Saturn sub that is lord/significator of 7 is stated to be unfavourable for business (L19500-19520).
  - 4th cusp sub lord shows the purpose of a building (e.g. Venus sub = cinema/music use, L14052).
  - 6th cusp sub lord gives the kind of disease; 8th cusp sub lord indicates the last/fatal illness and nature of end (the book lists it; not reproduced) (L14470).
  - 3rd cusp sub lord: if connected with a dual sign, several siblings, else single (L11700).
  - 11th cusp sub lord retrograde -> desire not fulfilled in a horary query (L23106).
  - Ascendant sub lord: gives health/resilience, physical build (via the sign of the star lord of the sub lord) and the temperament of fortune; a long table "sub lord of ascendant signifying 1 and N" runs L7370-7480 (1+2 gain; 1+3 mental development; 1+4 studies/property; 1+5 pleasure/children; 1+6 sickness; 1+7 partnership; 1+8 accidents/legacy; 1+9 philosophy/father; 1+10 honour; 1+11 large gains; 1+12 isolation/hospital/risk).
- KP position as the author states it: cusps alone separate twins; planets in houses give the broad indication, the cusp's sub lord gives the final yes/no (editor's remark L16250-16270).

## 5. Chain-of-significators procedure (step by step, as used in the worked examples)
(derived from the case studies; the book describes it in prose, not as a numbered recipe)
1. Choose the houses for the event (section 6).
2. List significators of each house by the strength order in section 3.
3. Prune: planets also signifying the "negation" houses (usually the 12th from the target house, or 6/8/12) are weak for that event; nodes are strong if they stand for a significator.
4. Check the sub lord of the relevant cusp: it must itself signify the event houses.
5. Time it: find the dasha lord, bhukti lord, antara lord (and sookshma) that are all among the strong significators and are not in a denying sub (section 8).
6. Fine-tune with ruling planets at the moment of judgement and transits (section 9).

## 6. House groups for events (exact houses, as the book gives them)
All are "judge houses ..." statements; conjoined periods of the significators of these houses give the event. Where the book gives a second group for the negation, I list it.
- Marriage (L15574-15600): houses 2, 7 and 11 (2 = addition to family, 7 = agreement/partner, 11 = fulfilment/friendship/progeny). Delay if the marriage-houses' significators are linked to 1 (Saturn in lagna example), etc.
- Partnership longevity/dissolution: 7th house; Bhadhaka and Maraka houses from the 7th are judged for the end (book lists them for the partnership query; maraka = 2 and 7 from the house, L16035-16050).
- Business: 2, 7, 10; those one buys from from 6 and 7; those one sells to from 7 and 12 (L19492-19500).
- Service/job: 2, 6, 10 (L10134, L7862, L18817). Promotion: 2, 6, 10, 11 (L20517). Retirement: the 12th from these, i.e. 1, 5, 9 (L10134). Transfer: 3, 9, 12 connected with 6 or 10; with 11 it also shows increased income (L20395, L20555). Reinstatement/regaining position: the 10th house is named (L21121; the rest of that line is cut off in the OCR, so I give nothing more).
- First salary, politics, minister selection: chapters exist (L19703, L21531, L21778) and are horary case charts; I read only the openings, so no house set is stated here.
- Finance and savings: 2, 10, 11 to make money; 6 for borrowing; 8 for windfall or loss; 12 for expenses, repayment, investment; the lender's 12th from the 7th (L10527-10560, L11175-11200). Free from debts: 12 plus 2/10/11 (L11175). Loan taken: 2 and 6 significators; loan repaid: 12, with 11/2/10 supporting.
- Gifts: receiving = houses 2, 3, 6, 11; giving = 8, 9, 12, 5 (L22286). Lottery/speculation: the 5th gives the urge and opportunity, and a 5-significator that also signifies 6 and 11 gains while one that signifies 8 and 12 loses (L23325); the lottery chapter also says 1, 2, 3, 6, 10, 11 favoured by good aspects promise wins (L10190).
- House/land purchase: 4, 11 and 12 (4 = permanent possession, 11 = gain, 12 = payment); also the 6 and 9 for taking possession; disposal: 3, 5, 10 (and 12 for the cheque) (L12344-12360, L12572, L14050).
- Conveyance: 4th house (not Venus alone); Venus as karaka; vehicle-yoga lists from traditional texts quoted (L12714-12930). Tenant to a new house: 6, 9, 4 (L23217).
- Mother: 4th house as her lagna (L11868); father: 9th; brothers/sisters: 3rd (L11651; younger brother 3, then 5 and 7 for further conceptions).
- Education: ordinary school/college with attendance: 4 and 11; research, hostel, far away: 9 and 12; with 11 for success; scholarship: 6 and 11; 3 and 5 show native intelligence; 4 studiousness; 9 higher learning; subject skill from 2, 3, 4, 9, 10; education ends under significators of 3, 5, 8 (L13284-13330, L13608-13640, L16454, L16648, L23300).
- Foreign travel / living abroad: 3, 9, 12; also 12 for stay abroad, 9 for higher study abroad, 6 and 10 for a job abroad; the sub of the 12th cusp is the key (L16390, L16690).
- Health in general (no combinations listed here): the 6th cusp and 6th significators give the kind of disease; a 6-significator that also signifies 1 shows illness; 6 and 12 with 1 means hospitalisation; 11 indicates cure (L14440-14470). Eyes: Sun, Moon, Venus; the second and 12th houses (L14850-14860). General body-part lists by decanate are quoted from traditional authors (L15190-15240).
- Children: 5th cusp sub lord rule in section 4; 2, 5, 11 versus 1, 4, 10 (L23335). Which child supports in old age: judged from each child's ruling planets (L23453-23480).
- Friends: 11th house (lord of 11 in star and sub of 1, 2, 3, 6, 10 or 11 gives helpful friends; in star and sub of 4, 5, 7, 8, 9, 12 gives loss through friends) (L22031-22040).
- Imprisonment: 6 and 12 per the traditional quote; the book also judges 3, 8, 12 for confinement and 4, 8, 12 for house arrest (L22343, L23300).
- Spiritual life: chapter is mostly prose (L22436); I read only the opening and state no house set.
- Longevity/maraka/bhadhaka: the book lists houses and combinations (1, 8, 3; 12th from them = 12, 7, 2; bhadhaka by sign type: movable -> 11th, fixed -> 9th, dual -> 7th) and works death-timing examples; not reproduced here.

## 7. Benefic and malefic in KP (ch. "How to judge whether a planet is a benefic or malefic", L6900-7360)
- The book contrasts three views: Hindu natural benefics (Jupiter, Venus, waxing Moon, unafflicted Mercury; Sun, Mars, Saturn, nodes malefic), Western (Sun counts as benefic, aspects decide), and its own.
- KP view: no planet is wholly benefic or malefic; a planet is good for a person only for the houses whose results he wants and only if its star lord signifies those houses and its sub lord is not tied to 6, 8, 12 of that matter. A planet can bring good to the native and harm to a relative (houses counted from the relative's house, e.g. the 5th for children, the 4th for the mother, L6970-7050).
- Quick tests the book gives: a planet is good for health when the significator of the ascendant is not a significator of 6, 8, 12 (L7260); a house's lord helps its matters if it is not in the star and sub of significators of 6, 8, 12 counted from that house (L7270-7290).
- Kendra-adhipathya (Phaladeepika idea that benefics owning kendras become harmful) is rejected by the book as an unsound rule; it cites hundreds of Virgo-lagna births (Moon in Hasta, Jupiter in the 2nd) with Jupiter in the 2nd who lived on without the predicted harm (L24677-24760).

## 8. Dasha-bhukti-antara timing (L24156-24560, plus worked cases)
- System: Vimshottari (Udu) dasha, as in Reader I (calculation not repeated; the lord of the Moon's star is the dasha lord at birth).
- KP reading of a running planet (L24160-24260): (a) planet's nature = manner of result; (b) houses it owns = source of the result; (c) the houses owned or occupied by the lord of the star it sits in = the principal results, with the occupied house more important than the owned; (d) its sub lord in the natal chart: benefic sub -> realised, malefic sub -> denial, anxiety; (e) benefic dasha lord and benefic bhukti lord in good aspect -> enjoyment; (f) dasha lord good but evil aspect to another benefic -> that sub-period looks good but ends in delay or denial; (g) two malefics in good aspect -> danger; (h) malefic dasha lord receiving evil aspect from another malefic -> ultimately favourable. Kendra/kona/6-8 labels are not to be followed blindly ("do not be carried away by kendra, kona ...", L24254).
- The event needs the dasha, bhukti and antara (and sookshma) lords to be strong significators of the event houses. Marriage example: lords of the three periods all in the star/sub linked to 2, 7, 11 (L15920-15930, L7850-7880).
- Own-bhukti (swa-bhukti) taboo: the book rejects the idea that a planet good in its own bhukti spoils the other eight; advises logging the antara-wise results from a diary and expecting the same pattern to repeat in later bhuktis of that planet (L25476-25520).
- Phaladeepika's house-lord dasha results (12 lines for strong, 12 for weak) are quoted as a general table that "KP does not advocate" (L24300-24500).
- Progression/annual horoscope is treated as a supplement to the Udu dasha; orbs given as 5deg Sun-Moon, 2deg between major planets (L25772-25900). Not digested further.

## 9. Ruling planets and transits
Ruling planets (RP), the book's list (L27183-27195): (1) lord of the weekday; (2) lord of the star in which the Moon is; (3) lord of the sign in which the Moon is; (4) lord of the ascendant sign; (5) lord of the star in which the ascendant is. Nodes represent the planet they are conjoined with, otherwise their sign/star lord.
Uses (condition -> result):
- When sub lord or significators are many, choose among them those that also appear among the RPs at the moment of judgement; the dasha period that matches is the one that works (marriage and partnership examples L16055-16100; house purchase L12450-12470; reinstatement L20087-20115).
- Judgement moment when the birth time is unknown or uncertain: use the RPs of the moment of the question (L8300, L14479).
- Birth-time rectification: take RPs at the time of analysis; the correct birth moment must have the same lords; then compare star lord/sub lord/sub-sub lord of the rising point (L27165-27260; worked 1942 example, I read the logic only).
- Querent's numbered horary (L23330, L21531): the person gives a number 1-249; the ascendant is set at the start of that numbered sub. VERIFIED by my table: number 206 -> Capricorn 26deg6'40"; number 37 -> Taurus 22deg40' - both agree with the book's stated example values.
- Friend/foe, which child helps, whether a man is truthful, etc. use the other party's birth RPs versus the querent's significators (L23470-23560). I read the opening of this section only.
Transits (gochara), as practised in the book:
- Always trace the transit of the dasha lord and bhukti lord first, then the others (L10292).
- An event becomes visible when significators transit in the star (and sub) of the relevant dasha, bhukti or antara lords; e.g. in Rahu dasha with Saturn bhukti, the editor says natal-chart results ripen when significators pass through Rahu's star in Saturn's sign (L10042-10050).
- Jupiter transiting the sign ruled by the dasha lord or bhukti lord is a favourable moment (L10499-10513).
- Sun transiting the star/sub linked to antara lord is used as a date-pointer in many cases (retirement L10162, house L12064, transfer L20509, pension L21127).
- Jupiter's retrograde phase: it cannot give until stationary-direct (a theft-recovery example, L11630-11645).
- The book calls Sade-Sati an "excuse" rather than a real rule (L10170) and questions the old "Guru Balam" idea (L12607-12620). Both are the author's opinions.

## 10. Worked examples whose logic I summarised (1-2 requested)
A. Marriage (L7810-7880 and L15700-15760):
 - Houses 2, 7, 11 judged. Tenants and owners found; planets in their stars listed. Ketu in the star of Mercury (lord of 2 and 11) and conjoined to Saturn (lord of 7) acts as the stronger significator, because a node carries what it is joined to. Marriage occurs in Venus dasha, Ketu bhukti, Venus antara (Venus in Ketu's star, Moon sookshma in Ketu's star) - all four periods link back to 2/7/11 through the nodes.
 - Second case (girl, Rahu-Mercury-Moon): Rahu conjoined with Sun (lord of 7) stands for 7; Moon and Jupiter in Mars's star (2nd house owner) are significators of 2; Saturn in lagna would delay, but Jupiter's aspect reduces that. Book claims an early marriage is possible despite an exalted Saturn in lagna.
B. Going abroad (L16240-16330):
 - Rule applied: 12th cusp sub lord must signify 3, 9 or 12. Here Jupiter owns 3 so permission is granted. Significators of 3, 9, 12 are listed (Ketu, Sun, Venus, Mars, Jupiter, Rahu, Mercury); nodes substitute for their conjuncts so the strong ones are Ketu, Rahu, Mars. The native left in Saturn dasha, Rahu bhukti, Mars antara; the editor notes Saturn appears only because it is the sub lord of the 3rd and 9th cusps, not through house analysis - the stated reason KP puts cusp sub lords ahead of plain house analysis.

## 11. How KP differs from the Parashari method (compared with `/home/claude/jyotish-codex._/codex/parashara-bphs-full.md`; only what that digest actually says; all marked)
- Unit of analysis: BPHS digest reads house lords, occupants, aspects and karakas (ch.12-24, 31-32); the KP book says a planet gives the results of the house(s) of its star lord and the sub lord decides success (sections 2-3). BPHS digest has no equivalent of star/sub lord reading (not mentioned there).
- Benefic/malefic: BPHS digest (ch.3) gives fixed natural benefics/malefics with dignity-based fractions; KP book says benefic/malefic depends on star/sub and the matter in question (section 7). Not the same.
- Aspects: BPHS digest ch.8 and ch.26 gives sign aspects and graduated planetary aspects (3rd/10th, 5th/9th, 4th/8th, 7th). The KP book's examples use Western degree aspects (e.g. Saturn 108deg from Mercury "good", 90deg "cannot", with orbs 5deg and 2deg in progression) (L15780-15790, L25890). BPHS digest does not list orbs, so the orb comparison is unverified.
- Dasha: both use Vimshottari years (BPHS digest ch.46: Sun 6, Moon 10, Mars 7, Rahu 18, Jupiter 16, Saturn 19, Mercury 17, Ketu 7, Venus 20; antardasha = major x minor / 120, ch.51). KP uses the same sequence but requires dasha, bhukti, antara (and sookshma) lords to be significators and also divides the stars the same way. BPHS digest's other nakshatra and sign dashas (Ashtottari etc., Chara) do not appear in the KP chapters I read.
- Marriage: BPHS digest ch.18 reads the 7th lord and Venus; ch.7 notes name 7th and Venus for spouse (ch.7 "who to read from"). KP book uses 2, 7, 11 plus the 7th cusp sub lord. BPHS digest does not say anything about the 2nd or 11th for marriage, so whether BPHS itself differs there is unverified.
- Career: BPHS digest ch.21 reads the 10th lord's strength and ch.7 reads dasamsa for career; KP reads 2, 6, 10, 11 and the 10th cusp sub lord, with a list by significated house (section 4, 6). Also the book quotes Parijata/Phaladeepika methods (10th from lagna/Moon/Sun, navamsa lord of the 10th lord) and then says KP does not rely on them (L16800-16850).
- Longevity: BPHS digest ch.19/ch.27 uses the 8th lord, lagna lord and Saturn; KP book uses 1, 8, 3 and their 12ths (2, 7, 12) and the maraka/bhadhaka sub lords. Details are not reproduced here.
- Kendra-adhipathya: the book discusses and rejects it (section 7). The BPHS digest does not mention it, so whether BPHS itself states it is unverified.
- Badhaka signs: the book gives movable -> 11th, fixed -> 9th, dual -> 7th; the BPHS digest ch.50 lists "Aquarius, Taurus, Leo, Scorpio for movable signs", which is consistent with the 11th rule for movable lagnas (Aries -> Aquarius etc.), but the digest only names the signs. Consistent, not fully verified.
- Chart tools KP omits in the sampled text: divisional-chart weighting (vimsopaka, BPHS ch.6-7), shadbala (ch.27), Jaimini karakas and arudhas (ch.29-33). The KP book I read does not use them. I did not check the KP text for every mention.
- Karakas: BPHS digest ch.32 has father from stronger of Sun/Venus and mother from stronger of Moon/Mars. The KP book states Sun father and Venus mother by day, Saturn father and Moon mother by night, but it also says the 4th house alone gives mother (the 10th fails) (L11860-11875). I do not know whether the day/night remark is the author's own or quoted from elsewhere.
- Timing add-ons: KP adds horary numbers 1-249, RPs and sub-level transits (section 9); the BPHS digest has none of these.
- Remedies: neither digest's sampled parts give remedies as rules.

## 12. Items for the codex users (rule-ready summary)
- To read a planet: sign lord (strength), star lord (what), sub lord (does it happen).
- To read a house: cusp's sign/star/sub; significators in 4-step order; cusp sub lord must signify the event houses.
- To pick a time: dasha-bhukti-antara all strong significators; confirm with RPs and transits through the same stars/subs.
- Standard event-house sets to start from: marriage 2-7-11; career 2-6-10(-11); promotion 2-6-10-11; business 2-7-10; abroad 3-9-12; education 4-11(-9, 12 abroad); property 4-11-12; gain 2-6-11 and 10; children 2-5-11 (denial 1-4-10); transfer 3-9-12; gifts received 2-3-6-11; imprisonment 6-12 (and 3-8-12).
- Where the book contradicts the common house-by-house tradition, it says so and stands on its twin-birth reasoning; present as the system's claim.
