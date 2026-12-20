# Syllabus coverage audit - ExamReady question bank (10 subjects x 1,000)

Read-only audit of `app/public/data/*.json`, run 2026-12-20.

## Sources and confidence
- Syllabus topic lists come mainly from **syllabus.ng** (commercial site; its BECE pages say NECO designed the syllabus). These are SECONDARY sources.
- The page https://syllabus.ng/bece/ lists 18 BECE subjects. Computer Studies and PHE are not separate BECE papers: they sit inside "Basic Science and Technology". National Value Education combines Civic Education, Social Studies and Security Education.
- JSS3 term-by-term topics came from schemeofwork.com (NERDC unified scheme) and edupadi.com (Computer Studies). The NERDC curriculum PDFs exist (`nerdc.gov.ng/content_manager/jss/jss1-3_basic_science_technology.pdf`) but I did not read them in full.
- I could NOT reach the official NECO/WAEC syllabus PDFs. Fetches failed for Pre-Vocational, English Studies and French pages. French and Pre-Vocational and English lists below rely on the schemeofwork.com summary and on general knowledge. Treat gap sizes as estimates.
- Coverage was measured by topic counts in `index.json` plus regex keyword counts on question text and options. Keyword counts can miss oddly phrased questions, so a "0" means "very likely absent", not proven absent. Math was rechecked with broader keywords.
- Finding outside the brief: Mathematics, English, Hausa, Igbo, French, Cultural & Creative Arts and Pre-Vocational are split into 4 equal topics of 250 questions. That tells you the bank was built to a template, not to the syllabus.

## Per subject

### Mathematics - BIGGEST GAP
Syllabus (syllabus.ng): Number and numeration (whole numbers, LCM/HCF, binary, fractions, rational numbers); basic operations (directed numbers, estimation, approximation); geometry (plane shapes, similar shapes, 3D, construction, angles, bearing, trigonometry, area); algebra (symbols, expressions, simple equations, inequalities, graphs, factorization, fractional equations, simultaneous equations); statistics (data collection and presentation, probability, mean/median/mode, dispersion).
- Well covered: angles (145), fractions (93), percent (55), probability (49), area/perimeter, 3D volume, pie charts, range.
- Missing (0 hits): simultaneous equations, linear inequalities, change of subject of a formula, variation, bearing, similar shapes, construction, graphs/coordinates/gradient, solving equations ("solve" has 0 hits), angles of elevation/depression, directed numbers.
- Thin: binary/base two (12), LCM/HCF (14), factorization (13), trigonometry (12).
- Recommend adding about **200** (simple equations 40, simultaneous 25, inequalities 20, factorization 20, change of subject 15, variation 15, bearing 20, similar shapes 15, graphs 20, directed numbers 10) and reducing the Easy angle/fraction pile.

### English Language - SIGNIFICANT GAP
Syllabus: parts of speech, sounds and stress, idioms, letters, essays and debates, summary, poetry/prose/drama, punctuation, concord.
- Covered: parts of speech (71), tenses (49), literary terms (123), sounds/stress (27).
- Missing: **reading comprehension with real passages (0)**. The "Comprehension & Vocabulary" topic is single-word meaning questions. Also missing: letter writing (0), idioms beyond proverb meanings (0), essay writing (12 thin), summary, prefixes/suffixes/spelling (6).
- Duplication: only 505 distinct stems across 1,000 questions (many repeat a template with a different word).
- Recommend adding about **120**: passage-based comprehension (with the passage in the question), letter format, essay/summary skills, idioms, concord, punctuation, spelling.

### Computer Studies (BST: IT/Computer Studies theme)
Syllabus: history of computers, data processing, ethics, software, OS, storage units, programmes/BASIC, safety, viruses, internet, word processing, graphics/Paint, spreadsheets, database, graphs; JSS3 adds digital divide, databases/MS Access, Excel computations and charts, viruses, computer games, computer security.
- Covered: programming/logic (328 keyword hits), internet/email (105), word processing (97), databases (68), Paint/graphics (44), spreadsheets (44).
- Missing: digital divide and digital revolution (0), computer ethics/copyright (1).
- Thin: computer games merits/demerits (7), charts in Excel (23), history/generations (11), IT gadgets (15).
- The "Basic Technology" topic (59 questions) is far below the Basic Technology syllabus (technical drawing, materials, workshop tools, machines, energy). Technical drawing is not in this bank at all.
- Recommend about **60**: digital divide 10, ethics 10, games 8, Excel formulas/charts 15, history 7, MS Access 10. A separate Basic Technology set (drawing, tools, materials) of about 100 only if you want to cover that BST theme.

### Cultural & Creative Arts
Syllabus: elements/principles of design, colour, traditional and contemporary Nigerian arts, crafts (tie-dye, collage, paper mache, beads, mosaics), patterns, lettering, embroidery, knitting, crochet, batik, packaging, exhibition, marketing art; music theory/solfa; drama; dance and choreography; careers.
- Covered well: elements of design (87), principles (65), colour (62), music rudiments/solfa (106), drama terms (79).
- Thin: tie and dye/batik (5), knitting/crochet/embroidery (5), lettering/packaging/exhibition (4), marketing of art (3), beads (8), careers (0), choreography (17).
- Recommend about **50** on crafts, lettering, packaging, exhibition, marketing, dance careers.

### National Values Education
Syllabus (Civic, Social Studies, Security, plus CRS/IRS in the JSS3 scheme): values, citizenship, national identity, governance, rights and rule of law, democracy; social studies (family, socialization, social/health issues); security (common crimes). JSS3 CRS: Pentecost, early church, Peter, Paul, Jerusalem Council; IRS: surahs, tajwid, hadith, fiqh.
- Covered: rights/constitution (45), citizenship (43), democracy (34), governance (29), CRS Acts (35), IRS (68), crime/security (21).
- Thin: sustainable development/entrepreneurship/African Union (5), peace and human rights (12), digital citizenship (12), family/socialization (17).
- Recommend about **40**: African civic issues (African Charter, AU), sustainable development, entrepreneurship, peace education, socialization agents, IRS funeral/marriage/inheritance, CRS Paul's ministry.
- Data issue (fixed in progress by main thread): wrong answer keys, for example the flag-stars question.

### Physical & Health Education
Syllabus: fitness and conditioning, recreation and dance, posture and postural defects, athletics, ball games, hockey, contact/non-contact/striking games, personal/school/community health, nutrition, pathogens/diseases, non-communicable diseases, family health, first aid, Nigerian sports heroes; JSS3: ageing, drugs, STIs, taekwondo, boxing, swimming, gymnastics.
- Covered: nutrition (105), drugs (97), first aid (75), environmental hazards (53), communicable diseases (41).
- Missing: **posture and postural defects (0)**, recreation/leisure/dance (0).
- Thin: contact sports like boxing/taekwondo/swimming/gymnastics (3), Nigerian sports heroes (2), striking games (8), athletics (11), non-communicable diseases (13), ageing (7).
- The topic "Environmental Health" has only 25 questions while "Drug & Substance Abuse" has 113 and "Reproductive & Family Health" 102.
- Recommend about **75**: sports (athletics events/rules, taekwondo, boxing, swimming, gymnastics, hockey) 40, posture 10, sports heroes 8, recreation 7, non-communicable 10. This also helps the planned Hard rebalance, since sport rules lend themselves to Medium/Hard questions.

### Pre-Vocational Studies
Syllabus (Agriculture and Home Economics; Business Studies is a separate BECE paper; some basic technology topics overlap): crop/livestock/fishery/forestry, soil, farm tools, home management, food, clothing and textiles, consumer education, trade, entrepreneurship. (Pre-Vocational page did not load; list is from the NERDC scheme and general knowledge.)
- Covered: agriculture (228 keyword hits), home management/food/clothing (144), commerce (150), workshop tools (135).
- Thin: technical drawing (6), entrepreneurship/skills (30).
- Recommend about **40**: entrepreneurship, consumer education, farm records and management, textile care.

### French Language
Syllabus (schemeofwork JSS3): describing people/places/objects, habits, past events (passe compose), comparisons, dates/time, daily routine, recent past, future plans, reading narratives, journal writing.
- Covered: vocabulary, numbers/days/months, basic verbs.
- Gap: about 61% of questions are single-word vocabulary or translation. Missing: reading passages, passe compose and futur proche in context, comparatives, daily routine, writing a journal entry. Questions are mostly Easy recall.
- Recommend about **80**: short French passages with comprehension, passe compose/futur proche, comparisons, time/daily routine.

### Hausa
Syllabus: language (word classes, sentence structure, word formation, speech sounds, comprehension, translation, composition, letter writing, punctuation), literature (drama, poetry, prose, oral literature), society and culture (festivals, marriage, leadership, security, human rights); L2: everyday vocabulary, greetings, proverbs, customs.
- Covered: vocabulary/translation (about 70% of the bank), numbers/days/time, basic grammar.
- Missing: literature (drama/poetry/prose/oral), proverbs and customs/festivals, composition and letter writing, speech sounds.
- Recommend about **80**, built with a native-speaker review (I cannot verify Hausa answer keys; my sampled items looked correct).

### Igbo Language
Syllabus (L1 and L2 headings, partly garbled): grammar and writing, literature (Agumagu), culture (Omenaala: greetings, marriage, festivals, food, dress, family, respect), plus L2 everyday vocabulary and literature.
- Covered: vocabulary (about 54% translation style), numbers, verbs.
- Missing: Omenaala/culture questions, literature, writing (letters, essays), comprehension passages.
- Recommend about **80**, with native-speaker review for tone marks and spelling.

## Prioritised gap list
1. **Mathematics**: about 200 questions. Whole algebra and construction/bearing/graphs strands are missing, and it is a core compulsory subject.
2. **English**: about 120 questions. No real comprehension passages, letters or essays; many duplicate stems.
3. **Physical & Health Education**: about 75 (sports, posture, sports heroes). This also feeds the Medium/Hard rebalance.
4. **French, Hausa, Igbo**: about 80 each. Literature, culture and reading in context are missing; all are mostly vocabulary.
5. **Computer Studies**: about 60. Digital divide, ethics, games, Excel charts. Decide whether to add Basic Technology drawing and tools (about 100).
6. **Cultural & Creative Arts**: about 50 (crafts, lettering, marketing, careers).
7. **National Values Education**: about 40. **Pre-Vocational**: about 40.
Total: roughly 900 to 1,000 questions of syllabus gaps beyond the 290 planned for the difficulty rebalance. The easiest way is to make the rebalance questions target these gaps (for example PHE sports and Computer Studies topics) so both goals are met together.

## Other observations
- The BECE's published subject list is different from your 10 subjects (for example Business Studies and Basic Science are separate papers there). If you want "complete BECE", consider adding Basic Science and Business Studies later. That is a product decision.
- Answer keys: the bank had at least 42 wrong keys (main thread is fixing). A native-speaker or teacher review of Hausa, Igbo and French is advisable before launch.
