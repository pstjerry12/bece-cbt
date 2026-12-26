#!/usr/bin/env python3
"""Count questions per syllabus subtopic (keyword match). python3 scripts/coverage.py mathematics"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SUB = {
"mathematics": [
 ("Number & Numeration","Whole numbers & place value",r"place value|million|billion|value of the digit|in figures|in words|how many thousands"),
 ("Number & Numeration","Number bases (binary)",r"binary|base (2|two|5|8)|₂|₅"),
 ("Number & Numeration","LCM & HCF, factors, primes",r"\bLCM\b|\bHCF\b|lowest common multiple|highest common factor|prime factor|prime number|factors of"),
 ("Number & Numeration","Fractions",r"\d/\d+ [+\-×÷]|\bfraction|improper|mixed number|\d \d/\d"),
 ("Number & Numeration","Decimals",r"decimal|\d\.\d+ (?:[×÷+\-]|divided|from)|product of 0\.|recurring"),
 ("Number & Numeration","Percentages",r"%|percent"),
 ("Number & Numeration","Approximation, rounding, sig. figs",r"significant fig|decimal place|round(ed)? (off|to)|nearest (whole|ten|hundred)|estimate"),
 ("Number & Numeration","Standard form",r"standard form|scientific form"),
 ("Number & Numeration","Indices",r"indices|index|\^|[²³⁴⁵⁶⁷⁸⁹⁰⁻ˣ]{1}.*(×|÷|simplify|evaluate)|power of"),
 ("Number & Numeration","Ratio, proportion & rate",r"ratio|proportion|at the same rate|km/h|speed|share .* between|workers|days will"),
 ("Number & Numeration","Directed numbers",r"directed number|negative number|\([-−]\d+\)|[-−]\d+ ?[+\-−×÷]|[-−]\d+°C|integers? (from|between)"),
 ("Number & Numeration","Squares & square roots",r"square root|√|perfect square|square of \d"),
 ("Number & Numeration","Commercial arithmetic",r"profit|loss|interest|discount|commission|naira .* (cost|price)|cost price|selling price"),
 ("Number & Numeration","Modular (clock) arithmetic",r"\bmod\b|modulo|clock arithmetic|days? time"),
 ("Algebra","Expressions & simplification",r"simplify .*[a-z]|like terms|coefficient|expression"),
 ("Algebra","Substitution",r"\bwhen [a-z] ?= ?-?\d|find .* when|evaluate .* (when|if) [a-z]"),
 ("Algebra","Expansion",r"\bexpand|expansion"),
 ("Algebra","Factorisation",r"factori[sz]"),
 ("Algebra","Simple linear equations",r"solve|unknown value|find the value of [a-z]\b|[a-z] \+ \d+ = \d|\d[a-z] [+\-] \d+ = "),
 ("Algebra","Word problems",r"years? old|sum of their ages|perimeter of a rectangle is .* length is|think of a number|age"),
 ("Algebra","Simultaneous equations",r"simultaneous|values of x and y|sum of two numbers .* difference|cost ₦\d+\. .* cost ₦"),
 ("Algebra","Linear inequalities",r"inequalit|[<>≤≥]"),
 ("Algebra","Change of subject & formulae",r"subject of|in terms of|express [a-z] in"),
 ("Algebra","Variation",r"vari(es|ation)|proportional to"),
 ("Algebra","Graphs & Cartesian plane",r"graph|gradient|coordinate|x-axis|y-axis|plot|cartesian|\(\d+, ?\d+\)"),
 ("Algebra","Algebraic fractions",r"algebraic fraction|\d ?/ ?[a-z]\b|[a-z] ?/ ?\d"),
 ("Algebra","Quadratic (simple)",r"x² [+\-]|quadratic|= 0\b"),
 ("Geometry & Mensuration","Lines & angles (point, straight line, vertical)",r"angles? (at a point|on a straight line)|vertically opposite|complementary|supplementary|acute|obtuse|reflex"),
 ("Geometry & Mensuration","Parallel lines",r"parallel lines|transversal|alternate|corresponding"),
 ("Geometry & Mensuration","Triangles",r"triangle"),
 ("Geometry & Mensuration","Quadrilaterals",r"quadrilateral|parallelogram|rhombus|trapezium|kite|rectangle|square (has|of side)"),
 ("Geometry & Mensuration","Polygons",r"polygon|hexagon|pentagon|octagon|decagon|interior angle|exterior angle"),
 ("Geometry & Mensuration","Circles (circumference, arc, sector)",r"circle|circumference|radius|diameter|arc|sector|semi-circ"),
 ("Geometry & Mensuration","Perimeter & area",r"\barea\b|perimeter|cm²|m²"),
 ("Geometry & Mensuration","Volume & surface area",r"volume|surface area|cm³|m³|litre|cuboid|cylinder|cube|prism|cone|pyramid"),
 ("Geometry & Mensuration","3D shapes, nets, faces/edges",r"\bnet\b|faces|edges|vertices|solid shape"),
 ("Geometry & Mensuration","Pythagoras",r"pythagoras|hypotenuse"),
 ("Geometry & Mensuration","Trigonometric ratios",r"\bsin\b|\bcos\b|\btan\b|sine|cosine|tangent of|θ"),
 ("Geometry & Mensuration","Angles of elevation/depression",r"elevation|depression"),
 ("Geometry & Mensuration","Bearings & distances",r"bearing|compass|north|south-east|due east"),
 ("Geometry & Mensuration","Scale drawing & maps",r"scale|map|representative fraction"),
 ("Geometry & Mensuration","Construction & loci",r"construct|bisect|compasses|locus|loci"),
 ("Geometry & Mensuration","Similar & congruent shapes",r"similar|congruen|scale factor|enlarge"),
 ("Geometry & Mensuration","Symmetry & transformation",r"symmetr|reflect|rotat|translat|enlarge"),
 ("Geometry & Mensuration","Units (length, mass, capacity, time)",r"convert|kilogram|grams?\b|kilometre|centimetre|millimetre|litres? into|hours? \d+ minutes|density|m/s"),
 ("Statistics & Probability","Data collection & tally",r"tally|primary data|secondary data|discrete|continuous|survey"),
 ("Statistics & Probability","Bar charts, pictograms, histograms",r"bar chart|pictogram|histogram|line graph|stem-and-leaf"),
 ("Statistics & Probability","Pie charts",r"pie chart|sector angle"),
 ("Statistics & Probability","Mean",r"\bmean\b|average"),
 ("Statistics & Probability","Median",r"median"),
 ("Statistics & Probability","Mode",r"\bmode\b|modal|bimodal"),
 ("Statistics & Probability","Range",r"\brange\b"),
 ("Statistics & Probability","Frequency tables",r"frequen"),
 ("Statistics & Probability","Probability",r"probabilit|at random|die\b|dice|coin"),
],
"french-language": [
 ("Communication","Greetings & introductions",r"bonjour|bonsoir|salut|au revoir|comment (ça va|vas-tu|allez-vous|t'appelles|vous appelez)|je m'appelle|greet|enchanté|merci"),
 ("Communication","Name, age, nationality",r"quel âge|\bans\b|nationalit|nigérian|français(e)? \(|years old"),
 ("Communication","Family members",r"père|mère|frère|sœur|oncle|tante|cousin|neveu|grand-|family"),
 ("Communication","Describing people",r"grand|petit|beau|belle|gentil|intelligent|describ|tall|short|kind"),
 ("Communication","House & rooms",r"maison|chambre|cuisine|salon|salle|fenêtre|porte|lit\b|chaise|armoire|room|house"),
 ("Communication","School & classroom",r"école|cahier|stylo|crayon|règle|gomme|trousse|livre|professeur|élève|classe|school|classroom"),
 ("Communication","Daily routine & time",r"heure|midi|minuit|quart|demie|matin|soir|o'clock|time|routine|réveill|couche"),
 ("Communication","Days, months, dates & seasons",r"lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche|janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre|saison|été|hiver|printemps|automne|date"),
 ("Communication","Weather",r"temps|pluie|il pleut|soleil|vent|chaud|froid|weather|nuage"),
 ("Communication","Numbers",r"vingt|trente|quarante|cinquante|soixante|cent|mille|douze|treize|quinze|seize|number|premier|deuxième"),
 ("Communication","Food, drinks & meals",r"pain|riz|eau|lait|viande|poisson|thé|café|sucre|beurre|igname|jus|manger|food|breakfast|petit-déjeuner|repas"),
 ("Communication","Market, shopping & prices",r"marché|combien|coûte|prix|naira|acheter|vendre|price|market|shop"),
 ("Communication","Clothing",r"chemise|pantalon|robe|chapeau|chaussures|ceinture|vêtement|clothes|wear|porte un"),
 ("Communication","Body & health",r"tête|main|pied|œil|yeux|dent|bras|malade|médecin|docteur|hôpital|mal (à|aux)|body|sick|health"),
 ("Communication","Professions",r"médecin|avocat|cuisinier|boulanger|fermier|maître|professeur|ingénieur|tailleur|job|profession|occupation|works? (in|as)"),
 ("Communication","Town, places & directions",r"ville|village|église|banque|bibliothèque|hôpital|à gauche|à droite|tout droit|direction|où est|place|town"),
 ("Communication","Transport & travel",r"voiture|bus|car\b|train|avion|moto|vélo|bateau|voyag|travel|transport"),
 ("Communication","Hobbies & sports",r"football|jouer|sport|danse|chant|musique|hobby|loisir|nager|lire"),
 ("Communication","Festivals & celebrations",r"fête|festival|noël|anniversaire|mariage|celebrat|birthday"),
 ("Communication","Francophone countries & culture",r"francophone|bénin|togo|tchad|sénégal|cameroun|côte d'ivoire|niger\b|paris|france|country|pays|capital"),
 ("Grammar","Articles (le, la, les, un, une, des, du)",r"\barticle|partiti|\bdu\b.*\bde la\b|le/la"),
 ("Grammar","Gender & plural of nouns",r"masculine|feminine|plural|gender|singular"),
 ("Grammar","Adjective agreement & position",r"adjective|agree"),
 ("Grammar","Possessive & demonstrative adjectives",r"possessive|\bmon\b|\bma\b|\bmes\b|\bton\b|\bsa\b|\bses\b|\bce\b|\bcette\b|\bces\b|demonstrative"),
 ("Grammar","Subject pronouns",r"pronoun|\bje\b.*\btu\b|nous|vous"),
 ("Grammar","Present tense (être, avoir, aller, faire)",r"\b(suis|es|est|sommes|êtes|sont|ai|as|avons|avez|ont|vais|vas|va|allons|allez|vont|fais|fait|faisons|faites|font)\b"),
 ("Grammar","Present tense regular verbs",r"-er|-ir|-re|regular|aime|écout|parl|finis|choisi|réponds|attend|vend"),
 ("Grammar","Passé composé",r"passé composé|past tense|parlé|fini|vendu|allé|arrivé|j'ai \w+é"),
 ("Grammar","Futur proche & future",r"futur|going to|will|vais \w+er"),
 ("Grammar","Negation",r"ne\b.*(pas|jamais|rien)|n'\w+ (pas|jamais)|negat|not\b|never"),
 ("Grammar","Imperative (commands)",r"imperative|command|!"),
 ("Grammar","Asking questions",r"est-ce que|question word|qui\b|quoi|pourquoi|comment|où\b|quand|quel"),
 ("Grammar","Prepositions (place, à/en/au)",r"préposition|preposition|\bsur\b|\bsous\b|dans\b|devant|derrière|à côté|\ben (france|afrique)|\bau (nigeria|bénin)"),
 ("Reading","Passage comprehension",r"passage|read"),
],
"english-language": [
 ("Grammar","Nouns & plurals",r"noun|plural|singular"),
 ("Grammar","Pronouns",r"pronoun|reflexive|herself|himself|whose\b"),
 ("Grammar","Verbs & tenses",r"tense|past participle|future perfect|past perfect|present perfect|continuous"),
 ("Grammar","Concord (subject-verb agreement)",r"concord|agree|neither .* nor|either .* or|each of|a number of|more than one"),
 ("Grammar","Adjectives & comparison",r"adjective|comparative|superlative"),
 ("Grammar","Adverbs",r"adverb"),
 ("Grammar","Prepositions",r"preposition|congratulat|abide|prevent|prefer"),
 ("Grammar","Conjunctions",r"conjunction|although|unless|scarcely"),
 ("Grammar","Articles & determiners",r"\barticle\b|\b(a|an|the)\b option|determiner"),
 ("Grammar","Question tags",r"question tag|, ______ \?|tag\b"),
 ("Grammar","Active & passive voice",r"passive|active voice"),
 ("Grammar","Direct & reported speech",r"reported speech|indirect speech|direct speech"),
 ("Grammar","Sentence types & structure",r"imperative|declarative|interrogative|exclamatory|compound|complex sentence|simple sentence"),
 ("Grammar","Clauses & phrases",r"clause|phrase"),
 ("Grammar","Non-finite verbs & modals",r"gerund|participle|infinitive|modal"),
 ("Grammar","Punctuation & capital letters",r"punctuat|capital|apostrophe|comma|full stop|exclamation mark|quotation"),
 ("Vocabulary","Synonyms (nearest meaning)",r"synonym|same as|nearest meaning|means the same|similar meaning"),
 ("Vocabulary","Antonyms (opposite meaning)",r"opposite|antonym"),
 ("Vocabulary","Idioms & proverbs",r"idiom|proverb|expression .* mean"),
 ("Vocabulary","Phrasal verbs",r"put out|take[sn]? after|put off|put away|look after|call off|broke down|call on|phrasal|move along"),
 ("Vocabulary","Words often confused",r"advice|affect|effect|stationery|elude|lend|borrow"),
 ("Vocabulary","One-word substitutes",r"a person who|a place where|who (writes|specializes|donates)|establishment where|account of a person|park or establishment|is an? _{3,} \.$"),
 ("Vocabulary","Spelling",r"spel"),
 ("Vocabulary","Word formation (prefix/suffix)",r"prefix|suffix|root word"),
 ("Vocabulary","Register (field words)",r"register|in (banking|court|hospital|aviation|ecology|journalis|agricultur|legal|medical|computer)"),
 ("Vocabulary","Analogies & collocation",r"is to .* as|collocation"),
 ("Comprehension","Passage questions",r"passage|read the"),
 ("Comprehension","Inference",r"infer"),
 ("Comprehension","Summary",r"summar"),
 ("Oral English","Vowel sounds",r"vowel"),
 ("Oral English","Consonant sounds",r"consonant sound|initial consonant|silent|letter is not sounded|same .* sound as"),
 ("Oral English","Consonant clusters",r"cluster"),
 ("Oral English","Word stress & syllables",r"syllable|stress(ed)? on|which syllable"),
 ("Oral English","Emphatic stress",r"is stressed[.?]|emphatic|emphasi[sz]ed"),
 ("Oral English","Intonation",r"intonation|rising tune|falling tune"),
 ("Oral English","Rhyme & homophones",r"rhyme|homophone|pronounced (exactly )?the same|same pronunciation"),
 ("Writing & Functional","Informal letter",r"informal letter|friendly letter|personal letter|your cousin|your sister"),
 ("Writing & Functional","Formal letter",r"formal letter|official letter|yours faithfully|dear sir|subject line|application letter"),
 ("Writing & Functional","Speech writing",r"speech"),
 ("Writing & Functional","Reports & minutes",r"report|minutes"),
 ("Writing & Functional","Notices & invitations",r"notice|invitation|r\.s\.v\.p"),
 ("Writing & Functional","Essay types (narrative, descriptive, argumentative)",r"essay|argumentative|descriptive essay|narrative essay|expository"),
 ("Writing & Functional","Telephone, greetings, forms",r"telephone|phone call|caller|form\b|surname|d\.o\.b|condolence|introduc"),
 ("Literature","Genres & forms",r"genre|prose|drama|poetry|novel|biography"),
 ("Literature","Figures of speech",r"simile|metaphor|personification|hyperbole|oxymoron|euphemism|irony|paradox|apostrophe|metonymy|synecdoche|antithesis|pun\b"),
 ("Literature","Sound devices",r"alliteration|assonance|onomatopoeia|rhyme scheme|end rhyme"),
 ("Literature","Types of poetry",r"elegy|ode|epic|ballad|sonnet|lyric|pastoral"),
 ("Literature","Drama terms",r"soliloquy|aside|monologue|prologue|epilogue|stage direction|dialogue|dramatic irony|tragedy|comedy|farce|melodrama"),
 ("Literature","Prose elements (plot, theme, setting, character)",r"plot|theme|setting|character|narrator|point of view|protagonist|antagonist|denouement"),
 ("Literature","Tone & mood",r"tone|mood|atmosphere"),
 ("Literature","Oral literature & folktales",r"folktale|myth|legend|fable|riddle|proverb|trickster|oral literature"),
],
}
def run(slug, target=10):
    d = json.load(open(ROOT/"app/public/data"/f"{slug}.json"))
    rows = []
    for sec, name, pat in SUB[slug]:
        rx = re.compile(pat, re.I)
        n = sum(1 for q in d["questions"] if rx.search(q["q"]+" "+" ".join(q["options"])))
        rows.append((sec, name, n))
    return d, rows
if __name__ == "__main__" and sys.argv[1] != "--report":
    slug = sys.argv[1]; d, rows = run(slug)
    for sec, name, n in rows: print(f"{'GAP ' if n<10 else '    '}{n:4} {sec} / {name}")


def report(slugs, path=ROOT/"questions"/"COVERAGE.md"):
    out = ["# Syllabus coverage (Junior WAEC / BECE)", "",
           "Rule: a subtopic is covered at 10 good questions. A subject is DONE when no subtopic is a GAP; then we stop adding to it.",
           "Counts are by keyword match on question and options (rerun: `python3 scripts/coverage.py --report`), so treat them as close estimates.", ""]
    for slug in slugs:
        d, rows = run(slug)
        gaps = [r for r in rows if r[2] < 10]
        status = "DONE" if not gaps else f"{len(gaps)} gaps"
        out += [f"## {slug} — {len(d['questions'])} questions — {status}", "", "| Section | Subtopic | Count | |", "|---|---|---|---|"]
        out += [f"| {s} | {n} | {c} | {'GAP' if c < 10 else 'ok'} |" for s, n, c in rows]
        out.append("")
    path.write_text("\n".join(out), encoding="utf-8")

if __name__ == "__main__" and sys.argv[1] == "--report":
    report(list(SUB))
