# -*- coding: utf-8 -*-
"""Hausa (Nigerian language) concept-seed banks, rewritten to the BECE syllabus.
Verified with external sources (Omniglot, NKENNE, Lexilogos).

Topics:
    1. Vocabulary & Meaning
    2. Grammar & Morphology
    3. Numbers, Days & Time
    4. Reading & Comprehension
"""

# ---------------------------------------------------------------------------
# Vocabulary & Meaning  (40 seeds)
# ---------------------------------------------------------------------------
VOCAB_SEEDS = [
    ("water", "ruwa", ["iska", "wuta", "abinci"], "Water is 'ruwa' in Hausa."),
    ("food", "abinci", ["ruwa", "nama", "shinkafa"], "Food is 'abinci' in Hausa."),
    ("house", "gida", ["makaranta", "kasuwa", "asibiti"], "House is 'gida' in Hausa."),
    ("market", "kasuwa", ["gida", "kofar", "bango"], "Market is 'kasuwa' in Hausa."),
    ("money", "kudi", ["alkalami", "littafi", "kujera"], "Money is 'kudi' in Hausa."),
    ("child", "yaro", ["uwa", "baba", "malami"], "Child/Boy is 'yaro' in Hausa."),
    ("mother", "uwa", ["yaro", "baba", "yarinya"], "Mother is 'uwa' in Hausa."),
    ("father", "baba", ["uwa", "yaro", "dalibi"], "Father is 'baba' in Hausa."),
    ("teacher", "malami", ["dalibi", "likita", "sarkin"], "Teacher is 'malami' in Hausa."),
    ("student", "dalibi", ["malami", "likita", "yaro"], "Student is 'dalibi' in Hausa."),
    ("book", "littafi", ["alkalami", "takarda", "kujera"], "Book is 'littafi' in Hausa."),
    ("pen", "alkalami", ["littafi", "takarda", "tebur"], "Pen is 'alkalami' in Hausa."),
    ("school", "makaranta", ["asibiti", "gida", "kasuwa"], "School is 'makaranta' in Hausa."),
    ("hospital", "asibiti", ["makaranta", "gida", "kasuwa"], "Hospital is 'asibiti' in Hausa."),
    ("doctor", "likita", ["malami", "dalibi", "sarkin"], "Doctor is 'likita' in Hausa."),
    ("dog", "kare", ["doki", "saniya", "kaza"], "Dog is 'kare' in Hausa."),
    ("horse", "doki", ["kare", "saniya", "kaza"], "Horse is 'doki' in Hausa."),
    ("cow", "saniya", ["doki", "kare", "akuya"], "Cow is 'saniya' in Hausa."),
    ("chicken", "kaza", ["doki", "kare", "saniya"], "Chicken is 'kaza' in Hausa."),
    ("fish", "kifi", ["kaza", "akuya", "raƙumi"], "Fish is 'kifi' in Hausa."),
    ("egg", "kwai", ["kifi", "kaza", "akuya"], "Egg is 'kwai' in Hausa."),
    ("tree", "itace", ["fure", "ganyen", "bango"], "Tree is 'itace' in Hausa."),
    ("flower", "fure", ["itace", "ganyen", "bango"], "Flower is 'fure' in Hausa."),
    ("sun", "rana", ["wata", "iska", "ruwa"], "Sun is 'rana' in Hausa."),
    ("moon", "wata", ["rana", "iska", "ruwa"], "Moon is 'wata' in Hausa."),
    ("rain", "ruwan sama", ["iska", "wuta", "rana"], "Rain is 'ruwan sama' in Hausa."),
    ("wind", "iska", ["rana", "wata", "wuta"], "Wind is 'iska' in Hausa."),
    ("fire", "wuta", ["ruwa", "iska", "rana"], "Fire is 'wuta' in Hausa."),
    ("hand", "hannu", ["kai", "idanu", "kunne"], "Hand is 'hannu' in Hausa."),
    ("head", "kai", ["hannu", "idanu", "hanci"], "Head is 'kai' in Hausa."),
    ("eye", "idanu", ["hannu", "kai", "kunne"], "Eyes are 'idanu' in Hausa."),
    ("door", "kofa", ["bango", "gado", "tebur"], "Door is 'kofa' in Hausa."),
    ("bed", "gado", ["kofa", "bango", "kujera"], "Bed is 'gado' in Hausa."),
    ("wall", "bango", ["kofa", "gado", "tebur"], "Wall is 'bango' in Hausa."),
    ("red", "ja", ["baki", "fari", "kore"], "Red is 'ja' in Hausa."),
    ("yellow", "rawaya", ["ja", "baki", "shuɗi"], "Yellow is 'rawaya' in Hausa."),
    ("blue", "shuɗi", ["ja", "kore", "baki"], "Blue is 'shuɗi' in Hausa."),
    ("green", "kore", ["ja", "shuɗi", "fari"], "Green is 'kore' in Hausa."),
    ("black", "baki", ["fari", "ja", "kore"], "Black is 'baki' in Hausa."),
    ("white", "fari", ["baki", "ja", "kore"], "White is 'fari' in Hausa."),
]

VOCAB_TEMPLATES = [
    "What is the Hausa word for '{e}'?",
    "Which Hausa word means '{e}'?",
    "In Hausa, '{e}' is called which of these?",
    "Pick the Hausa equivalent of '{e}'.",
    "The Hausa translation of '{e}' is?",
    "Choose the Hausa word that means '{e}'.",
    "'{e}' in Hausa translates to which one?",
]

# ---------------------------------------------------------------------------
# Grammar & Morphology  (40 seeds)
# ---------------------------------------------------------------------------
GRAMMAR_SEEDS = [
    ("I am going", "Ina tafiya", ["Ina cin", "Ina sha", "Ina barci"], "Ina tafiya = I am going."),
    ("I am eating", "Ina cin abinci", ["Ina tafiya", "Ina sha", "Ina barci"], "Ina cin abinci = I am eating."),
    ("I am drinking", "Ina shan ruwa", ["Ina cin", "Ina tafiya", "Ina barci"], "Ina shan ruwa = I am drinking."),
    ("I am sleeping", "Ina barci", ["Ina tafiya", "Ina cin", "Ina sha"], "Ina barci = I am sleeping."),
    ("I am reading", "Ina karanta littafi", ["Ina rubuta", "Ina tafiya", "Ina cin"], "Ina karanta littafi = I am reading."),
    ("I am writing", "Ina rubutu", ["Ina karanta", "Ina tafiya", "Ina barci"], "Ina rubutu = I am writing."),
    ("I am buying", "Ina saya", ["Ina sayarwa", "Ina cin", "Ina tafiya"], "Ina saya = I am buying."),
    ("I am selling", "Ina sayarwa", ["Ina saya", "Ina cin", "Ina tafiya"], "Ina sayarwa = I am selling."),
    ("I see", "Na gani", ["Na tafi", "Na ci", "Na sha"], "Na gani = I see (past/completed)."),
    ("I went", "Na tafi", ["Na zo", "Na ci", "Na sha"], "Na tafi = I went."),
    ("I came", "Na zo", ["Na tafi", "Na ci", "Na sha"], "Na zo = I came."),
    ("I ate", "Na ci", ["Na sha", "Na tafi", "Na zo"], "Na ci = I ate."),
    ("I drank", "Na sha", ["Na ci", "Na tafi", "Na zo"], "Na sha = I drank."),
    ("He is going", "Yana tafiya", ["Ina tafiya", "Tana tafiya", "Muna tafiya"], "Yana = He is."),
    ("She is going", "Tana tafiya", ["Ina tafiya", "Yana tafiya", "Muna tafiya"], "Tana = She is."),
    ("We are going", "Muna tafiya", ["Ina tafiya", "Yana tafiya", "Tana tafiya"], "Muna = We are."),
    ("They are going", "Suna tafiya", ["Ina tafiya", "Yana tafiya", "Tana tafiya"], "Suna = They are."),
    ("Go! (imperative)", "Tafi!", ["Zo!", "Ci!", "Sha!"], "Tafi! is the command to go."),
    ("Come! (imperative)", "Zo!", ["Tafi!", "Ci!", "Sha!"], "Zo! is the command to come."),
    ("Eat! (imperative)", "Ci!", ["Sha!", "Tafi!", "Zo!"], "Ci! is the command to eat."),
    ("Drink! (imperative)", "Sha!", ["Ci!", "Tafi!", "Zo!"], "Sha! is the command to drink."),
    ("Speak! (imperative)", "Yi magana!", ["Yi barci!", "Tafi!", "Zo!"], "Yi magana = Speak."),
    ("Sleep! (imperative)", "Yi barci!", ["Yi magana!", "Tafi!", "Zo!"], "Yi barci = Sleep."),
    ("Stand! (imperative)", "Tsaya!", ["Tafi!", "Zo!", "Ci!"], "Tsaya! = Stand!/Stop!"),
    ("I will go", "Zan tafi", ["Na tafi", "Ina tafiya", "Suna tafiya"], "Zan = I will."),
    ("You (male) will go", "Za ka tafi", ["Za ki tafi", "Zan tafi", "Za su tafi"], "Za ka = You (m) will."),
    ("You (female) will go", "Za ki tafi", ["Za ka tafi", "Zan tafi", "Za mu tafi"], "Za ki = You (f) will."),
    ("We will go", "Za mu tafi", ["Zan tafi", "Za su tafi", "Za ku tafi"], "Za mu = We will."),
    ("They will go", "Za su tafi", ["Zan tafi", "Za mu tafi", "Za ku tafi"], "Za su = They will."),
    ("I have a book", "Ina da littafi", ["Ina da alkalami", "Ina da gida", "Ina da kudi"], "Ina da = I have."),
    ("He has a house", "Yana da gida", ["Tana da gida", "Ina da gida", "Muna da gida"], "Yana da = He has."),
    ("The boy is big", "Yaron babba ne", ["Yaron karami ne", "Yaron fari ne", "Yaron baki ne"], "Babba = Big."),
    ("The girl is small", "Yarinyar karama ce", ["Yarinyar babba ce", "Yarinyar fari ce", "Yarinyar baki ce"], "Karama = Small."),
    ("My house", "Gidana", ["Gidanka", "Gidanki", "Gidansu"], "-na is 'my' for masculine nouns."),
    ("Your (m) house", "Gidanka", ["Gidana", "Gidanki", "Gidansu"], "-nka is 'your (m)'."),
    ("Your (f) house", "Gidanki", ["Gidana", "Gidanka", "Gidansu"], "-nki is 'your (f)'."),
    ("His house", "Gidansa", ["Gidana", "Gidanta", "Gidansu"], "-nsa is 'his'."),
    ("Her house", "Gidanta", ["Gidana", "Gidansa", "Gidansu"], "-nta is 'her'."),
    ("Our house", "Gidanmu", ["Gidana", "Gidansu", "Gidanku"], "-nmu is 'our'."),
    ("Their house", "Gidansu", ["Gidana", "Gidanmu", "Gidanku"], "-nsu is 'their'."),
]

GRAMMAR_TEMPLATES = [
    "What is the Hausa for '{e}'?",
    "Which Hausa sentence means '{e}'?",
    "Select the correct Hausa translation for '{e}'.",
    "In Hausa grammar, how do you say '{e}'?",
    "Pick the Hausa equivalent of '{e}'.",
    "The Hausa rendering of '{e}' is which one?",
    "Which option correctly translates '{e}' into Hausa?",
]

# ---------------------------------------------------------------------------
# Numbers, Days & Time  (40 seeds)
# ---------------------------------------------------------------------------
NUMS_SEEDS = [
    ("one", "daya", ["biyu", "uku", "hudu"], "One is 'daya' in Hausa."),
    ("two", "biyu", ["daya", "uku", "hudu"], "Two is 'biyu' in Hausa."),
    ("three", "uku", ["daya", "biyu", "hudu"], "Three is 'uku' in Hausa."),
    ("four", "hudu", ["uku", "biyu", "biyar"], "Four is 'hudu' in Hausa."),
    ("five", "biyar", ["hudu", "shida", "goma"], "Five is 'biyar' in Hausa."),
    ("six", "shida", ["biyar", "bakwai", "goma"], "Six is 'shida' in Hausa."),
    ("seven", "bakwai", ["shida", "takwas", "goma"], "Seven is 'bakwai' in Hausa."),
    ("eight", "takwas", ["bakwai", "tara", "goma"], "Eight is 'takwas' in Hausa."),
    ("nine", "tara", ["takwas", "goma", "bakwai"], "Nine is 'tara' in Hausa."),
    ("ten", "goma", ["tara", "bakwai", "ashirin"], "Ten is 'goma' in Hausa."),
    ("eleven", "goma sha daya", ["goma sha biyu", "goma sha uku", "ashirin"], "11 = 10 and 1."),
    ("twelve", "goma sha biyu", ["goma sha daya", "goma sha uku", "ashirin"], "12 = 10 and 2."),
    ("twenty", "ashirin", ["goma", "talatin", "arba'in"], "Twenty is 'ashirin'."),
    ("thirty", "talatin", ["ashirin", "arba'in", "hamsin"], "Thirty is 'talatin'."),
    ("forty", "arba'in", ["talatin", "hamsin", "sittin"], "Forty is 'arba'in'."),
    ("fifty", "hamsin", ["arba'in", "sittin", "sab'in"], "Fifty is 'hamsin'."),
    ("Monday", "Litinin", ["Talata", "Laraba", "Alhamis"], "Monday = Litinin."),
    ("Tuesday", "Talata", ["Litinin", "Laraba", "Alhamis"], "Tuesday = Talata."),
    ("Wednesday", "Laraba", ["Talata", "Litinin", "Alhamis"], "Wednesday = Laraba."),
    ("Thursday", "Alhamis", ["Laraba", "Talata", "Jumma'a"], "Thursday = Alhamis."),
    ("Friday", "Jumma'a", ["Alhamis", "Asabar", "Lahadi"], "Friday = Jumma'a."),
    ("Saturday", "Asabar", ["Jumma'a", "Alhamis", "Lahadi"], "Saturday = Asabar."),
    ("Sunday", "Lahadi", ["Jumma'a", "Litinin", "Talata"], "Sunday = Lahadi."),
    ("today", "yau", ["jiya", "gobe", "mako"], "Today is 'yau'."),
    ("yesterday", "jiya", ["yau", "gobe", "mako"], "Yesterday is 'jiya'."),
    ("tomorrow", "gobe", ["yau", "jiya", "mako"], "Tomorrow is 'gobe'."),
    ("week", "mako", ["yau", "jiya", "wata"], "Week is 'mako'."),
    ("month", "wata", ["mako", "shekara", "rana"], "Month is 'wata'."),
    ("year", "shekara", ["wata", "mako", "rana"], "Year is 'shekara'."),
    ("morning", "safe", ["rana", "yamma", "dare"], "Morning is 'safe'."),
    ("afternoon", "rana", ["safe", "yamma", "dare"], "Afternoon is 'rana'."),
    ("evening", "yamma", ["safe", "rana", "dare"], "Evening is 'yamma'."),
    ("night", "dare", ["safe", "rana", "yamma"], "Night is 'dare'."),
    ("now", "yanzu", ["jiya", "gobe", "yau"], "Now is 'yanzu'."),
    ("hour", "sa'a", ["minita", "rana", "dare"], "Hour is 'sa'a'."),
    ("minute", "minita", ["sa'a", "rana", "dare"], "Minute is 'minita'."),
    ("day", "rana", ["dare", "wata", "shekara"], "Day is 'rana'."),
    ("sunrise", "hualshiyar rana", ["fadara", "dare", "iska"], "Sunrise."),
    ("sunset", "faduwar rana", ["hualshiyar rana", "dare", "safe"], "Sunset."),
    ("time", "lokaci", ["rana", "dare", "sa'a"], "Time is 'lokaci'."),
]

NUMS_TEMPLATES = [
    "What is the Hausa for '{e}'?",
    "Which Hausa word means '{e}'?",
    "Select the Hausa equivalent of '{e}'.",
    "In Hausa, '{e}' is which of these?",
    "Pick the Hausa word for '{e}'.",
    "The Hausa translation of '{e}' is which one?",
    "Which option gives the Hausa for '{e}'?",
]

# ---------------------------------------------------------------------------
# Reading & Comprehension  (40 seeds)
# ---------------------------------------------------------------------------
READ_SEEDS = [
    ("Ina shan ruwa", "I am drinking water", ["I am eating food", "I am going home", "I am sleeping"], "Ina shan ruwa = I am drinking water."),
    ("Ina cin abinci", "I am eating food", ["I am drinking water", "I am going home", "I am sleeping"], "Ina cin abinci = I am eating food."),
    ("Na tafi kasuwa", "I went to the market", ["I am going home", "I saw a dog", "I bought a book"], "Na tafi kasuwa = I went to the market."),
    ("Ina da littafi", "I have a book", ["I am reading a book", "I bought a book", "I saw a book"], "Ina da littafi = I have a book."),
    ("Yaro yana kuka", "The boy is crying", ["The boy is laughing", "The boy is playing", "The boy is sleeping"], "Kuka = Crying."),
    ("Baba yana aiki", "Father is working", ["Father is sleeping", "Father is eating", "Father is going"], "Aiki = Work."),
    ("Uwa tana girki", "Mother is cooking", ["Mother is washing", "Mother is cleaning", "Mother is sleeping"], "Girki = Cooking."),
    ("Muna tafiya makaranta", "We are going to school", ["They are going to school", "I am going to school", "She is going to school"], "Muna = We are."),
    ("Na gani kare", "I saw a dog", ["I saw a cat", "I saw a horse", "I saw a cow"], "Kare = Dog."),
    ("Ina so ruwa", "I want water", ["I want food", "I want a book", "I want money"], "Ina so = I want."),
    ("Yaro yana wasa", "The boy is playing", ["The boy is sleeping", "The boy is eating", "The boy is crying"], "Wasa = Play."),
    ("Gida yana da kyau", "The house is beautiful", ["The house is big", "The house is small", "The house is old"], "Kyau = Good/Beautiful."),
    ("Na saya riga", "I bought a shirt", ["I bought a book", "I bought a pen", "I bought a house"], "Riga = Gown/Shirt."),
    ("Likita yana asibiti", "The doctor is at the hospital", ["The teacher is at the school", "The boy is at the market", "The father is at the house"], "Likita = Doctor."),
    ("Alƙalami yana kan tebur", "The pen is on the table", ["The book is on the table", "The pen is in the bag", "The pen is on the chair"], "Kan tebur = On the table."),
    ("Ina jin yunwa", "I am hungry", ["I am thirsty", "I am tired", "I am happy"], "Yunwa = Hunger."),
    ("Ina jin ƙishirwa", "I am thirsty", ["I am hungry", "I am tired", "I am happy"], "Ƙishirwa = Thirst."),
    ("Gobe zan tafi", "I will go tomorrow", ["I went yesterday", "I am going today", "I will go next week"], "Gobe = Tomorrow."),
    ("Jiya na tafi", "I went yesterday", ["I will go tomorrow", "I am going today", "I went last week"], "Jiya = Yesterday."),
    ("Ina son ka", "I like you", ["I hate you", "I see you", "I know you"], "Son = Like/Love."),
    ("Ina jin tsoro", "I am afraid", ["I am happy", "I am sad", "I am angry"], "Tsoro = Fear."),
    ("Yana da kudi", "He has money", ["She has money", "I have money", "We have money"], "Yana da = He has."),
    ("Ruwa yana da zafi", "The water is hot", ["The water is cold", "The water is dirty", "The water is clean"], "Zafi = Heat/Hot."),
    ("Ruwa yana da sanyi", "The water is cold", ["The water is hot", "The water is dirty", "The water is clean"], "Sanyi = Cold."),
    ("Kofa tana a bude", "The door is open", ["The door is closed", "The door is broken", "The door is big"], "A bude = Open."),
    ("Kofa tana a rufe", "The door is closed", ["The door is open", "The door is broken", "The door is small"], "A rufe = Closed."),
    ("Doki yana gudu", "The horse is running", ["The horse is eating", "The horse is sleeping", "The horse is jumping"], "Gudu = Run."),
    ("Ina rubuta wasiƙa", "I am writing a letter", ["I am reading a book", "I am buying a pen", "I am going home"], "Wasiƙa = Letter."),
    ("Na ci shinkafa", "I ate rice", ["I ate beans", "I ate meat", "I ate fish"], "Shinkafa = Rice."),
    ("Muna zaune a gida", "We are sitting at home", ["They are sitting at home", "I am sitting at home", "We are going home"], "Zaune = Sitting."),
    ("Ina karatu", "I am studying/reading", ["I am playing", "I am sleeping", "I am working"], "Karatu = Reading/Studying."),
    ("Tana wanke riga", "She is washing a shirt", ["She is buying a shirt", "She is wearing a shirt", "She is making a shirt"], "Wanke = Wash."),
    ("Babba ne", "It is big", ["It is small", "It is new", "It is old"], "Babba = Big."),
    ("Karami ne", "It is small", ["It is big", "It is new", "It is old"], "Karami = Small."),
    ("Fari ne", "It is white", ["It is black", "It is red", "It is green"], "Fari = White."),
    ("Baki ne", "It is black", ["It is white", "It is red", "It is blue"], "Baki = Black."),
    ("Ina son shayi", "I like tea", ["I like water", "I like milk", "I like coffee"], "Shayi = Tea."),
    ("Malami yana magana", "The teacher is speaking", ["The student is speaking", "The teacher is reading", "The teacher is writing"], "Magana = Speaking."),
    ("Ina jin dadi", "I am happy/feeling good", ["I am sad", "I am angry", "I am sick"], "Jin dadi = Feeling good."),
    ("Sun zo", "They came", ["We came", "I came", "He came"], "Sun = They (past)."),
]

READ_TEMPLATES = [
    "What does the Hausa sentence mean in English: '{e}'?",
    "Which English sentence matches the Hausa '{e}'?",
    "Select the meaning of the Hausa sentence '{e}'.",
    "In English, '{e}' is which of these?",
    "Pick the English translation of '{e}'.",
    "The English meaning of '{e}' is which one?",
    "Which option is the English for '{e}'?",
]
