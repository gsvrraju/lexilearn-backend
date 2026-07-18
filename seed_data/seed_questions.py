from database.dynamodb import db

questions_table = db.get_questions_table()


questions = [

# ======================================================
# LEVEL 1
# ======================================================

{
    "question_id": "Q101",
    "level_id": "LEVEL1",
    "question": "Which word is a greeting?",
    "options": ["Hello", "Table", "Chair", "Pen"],
    "answer": "Hello"
},
{
    "question_id": "Q102",
    "level_id": "LEVEL1",
    "question": "Which word is a fruit?",
    "options": ["Apple", "Car", "Book", "Phone"],
    "answer": "Apple"
},
{
    "question_id": "Q103",
    "level_id": "LEVEL1",
    "question": "Choose the correct spelling.",
    "options": ["School", "Scool", "Skool", "Schol"],
    "answer": "School"
},
{
    "question_id": "Q104",
    "level_id": "LEVEL1",
    "question": "Which is a color?",
    "options": ["Blue", "Dog", "Tree", "Milk"],
    "answer": "Blue"
},
{
    "question_id": "Q105",
    "level_id": "LEVEL1",
    "question": "Which one is a day?",
    "options": ["Monday", "Bottle", "Computer", "Fan"],
    "answer": "Monday"
},
{
    "question_id": "Q106",
    "level_id": "LEVEL1",
    "question": "Which word is an animal?",
    "options": ["Cat", "Bus", "Window", "Bottle"],
    "answer": "Cat"
},
{
    "question_id": "Q107",
    "level_id": "LEVEL1",
    "question": "Which is a drink?",
    "options": ["Water", "Chair", "Bag", "Book"],
    "answer": "Water"
},
{
    "question_id": "Q108",
    "level_id": "LEVEL1",
    "question": "Choose the correct greeting.",
    "options": ["Good Morning", "Table", "Shoes", "Laptop"],
    "answer": "Good Morning"
},
{
    "question_id": "Q109",
    "level_id": "LEVEL1",
    "question": "How many letters are in 'DOG'?",
    "options": ["3", "4", "5", "2"],
    "answer": "3"
},
{
    "question_id": "Q110",
    "level_id": "LEVEL1",
    "question": "Which one is a family member?",
    "options": ["Mother", "Road", "Bottle", "Chair"],
    "answer": "Mother"
},

# ======================================================
# LEVEL 2
# ======================================================

{
    "question_id": "Q201",
    "level_id": "LEVEL2",
    "question": "Choose the correct sentence.",
    "options": [
        "She is a doctor.",
        "She are a doctor.",
        "She am a doctor.",
        "She be doctor."
    ],
    "answer": "She is a doctor."
},
{
    "question_id": "Q202",
    "level_id": "LEVEL2",
    "question": "Past tense of 'Go'?",
    "options": ["Went", "Goed", "Going", "Gone"],
    "answer": "Went"
},
{
    "question_id": "Q203",
    "level_id": "LEVEL2",
    "question": "Choose the opposite of 'Hot'.",
    "options": ["Cold", "Warm", "Boil", "Heat"],
    "answer": "Cold"
},
{
    "question_id": "Q204",
    "level_id": "LEVEL2",
    "question": "Which is a pronoun?",
    "options": ["He", "Table", "Book", "House"],
    "answer": "He"
},
{
    "question_id": "Q205",
    "level_id": "LEVEL2",
    "question": "Choose the correct article.",
    "options": ["An Apple", "A Apple", "The Apple", "Apple"],
    "answer": "An Apple"
},
{
    "question_id": "Q206",
    "level_id": "LEVEL2",
    "question": "Plural of Child?",
    "options": ["Children", "Childs", "Childes", "Child"],
    "answer": "Children"
},
{
    "question_id": "Q207",
    "level_id": "LEVEL2",
    "question": "Which is a verb?",
    "options": ["Run", "Book", "Chair", "Road"],
    "answer": "Run"
},
{
    "question_id": "Q208",
    "level_id": "LEVEL2",
    "question": "Choose the adjective.",
    "options": ["Beautiful", "Walk", "Chair", "Bottle"],
    "answer": "Beautiful"
},
{
    "question_id": "Q209",
    "level_id": "LEVEL2",
    "question": "Which sentence is correct?",
    "options": [
        "I have a pen.",
        "I has a pen.",
        "I having pen.",
        "I haves pen."
    ],
    "answer": "I have a pen."
},
{
    "question_id": "Q210",
    "level_id": "LEVEL2",
    "question": "Synonym of Happy?",
    "options": ["Joyful", "Sad", "Angry", "Cry"],
    "answer": "Joyful"
},

# ======================================================
# LEVEL 3
# ======================================================

{
    "question_id": "Q301",
    "level_id": "LEVEL3",
    "question": "Choose the passive voice.",
    "options": [
        "The letter was written by John.",
        "John wrote the letter.",
        "John writes letters.",
        "John writing letter."
    ],
    "answer": "The letter was written by John."
},
{
    "question_id": "Q302",
    "level_id": "LEVEL3",
    "question": "Choose the correct preposition.",
    "options": ["Interested in", "Interested on", "Interested at", "Interested with"],
    "answer": "Interested in"
},
{
    "question_id": "Q303",
    "level_id": "LEVEL3",
    "question": "Choose the correct tense.",
    "options": [
        "I have finished my work.",
        "I has finished.",
        "I have finish.",
        "I finishing."
    ],
    "answer": "I have finished my work."
},
{
    "question_id": "Q304",
    "level_id": "LEVEL3",
    "question": "Which is an adverb?",
    "options": ["Quickly", "Quick", "Chair", "Road"],
    "answer": "Quickly"
},
{
    "question_id": "Q305",
    "level_id": "LEVEL3",
    "question": "Choose the correct sentence.",
    "options": [
        "Neither of the boys is absent.",
        "Neither of the boys are absent.",
        "Neither boys absent.",
        "Neither boy absent."
    ],
    "answer": "Neither of the boys is absent."
},
{
    "question_id": "Q306",
    "level_id": "LEVEL3",
    "question": "Which is a conjunction?",
    "options": ["Although", "Chair", "Run", "Blue"],
    "answer": "Although"
},
{
    "question_id": "Q307",
    "level_id": "LEVEL3",
    "question": "Choose the synonym of Brave.",
    "options": ["Courageous", "Weak", "Afraid", "Lazy"],
    "answer": "Courageous"
},
{
    "question_id": "Q308",
    "level_id": "LEVEL3",
    "question": "Choose the antonym of Ancient.",
    "options": ["Modern", "Old", "Historic", "Traditional"],
    "answer": "Modern"
},
{
    "question_id": "Q309",
    "level_id": "LEVEL3",
    "question": "Choose the correct sentence.",
    "options": [
        "If I were you, I would study.",
        "If I was you, I study.",
        "If I were you, I study.",
        "If I am you."
    ],
    "answer": "If I were you, I would study."
},
{
    "question_id": "Q310",
    "level_id": "LEVEL3",
    "question": "Which word is a noun?",
    "options": ["Happiness", "Run", "Quickly", "Beautiful"],
    "answer": "Happiness"
},

# ======================================================
# LEVEL 4
# ======================================================

{
    "question_id": "Q401",
    "level_id": "LEVEL4",
    "question": "Choose the correct reported speech.",
    "options": [
        "He said that he was tired.",
        "He said I am tired.",
        "He say he tired.",
        "He told tired."
    ],
    "answer": "He said that he was tired."
},
{
    "question_id": "Q402",
    "level_id": "LEVEL4",
    "question": "Choose the correct idiom meaning.",
    "options": [
        "Break the ice - Start a conversation",
        "Break the ice - Destroy ice",
        "Break the ice - Fight",
        "Break the ice - Sleep"
    ],
    "answer": "Break the ice - Start a conversation"
},
{
    "question_id": "Q403",
    "level_id": "LEVEL4",
    "question": "Choose the correct sentence.",
    "options": [
        "Hardly had I reached the station when the train left.",
        "Hardly I reached station.",
        "Hardly reached station.",
        "I hardly station."
    ],
    "answer": "Hardly had I reached the station when the train left."
},
{
    "question_id": "Q404",
    "level_id": "LEVEL4",
    "question": "Which sentence uses the subjunctive mood?",
    "options": [
        "I wish I were taller.",
        "I was taller.",
        "I am taller.",
        "I tall."
    ],
    "answer": "I wish I were taller."
},
{
    "question_id": "Q405",
    "level_id": "LEVEL4",
    "question": "Choose the correct phrasal verb.",
    "options": ["Look after", "Look under", "Look beside", "Look behind"],
    "answer": "Look after"
},
{
    "question_id": "Q406",
    "level_id": "LEVEL4",
    "question": "Choose the correct sentence.",
    "options": [
        "No sooner had he arrived than it started raining.",
        "No sooner he arrived.",
        "He sooner arrived.",
        "Sooner arrived."
    ],
    "answer": "No sooner had he arrived than it started raining."
},
{
    "question_id": "Q407",
    "level_id": "LEVEL4",
    "question": "Choose the synonym of 'Meticulous'.",
    "options": ["Careful", "Careless", "Fast", "Slow"],
    "answer": "Careful"
},
{
    "question_id": "Q408",
    "level_id": "LEVEL4",
    "question": "Choose the antonym of 'Transparent'.",
    "options": ["Opaque", "Clear", "Bright", "Visible"],
    "answer": "Opaque"
},
{
    "question_id": "Q409",
    "level_id": "LEVEL4",
    "question": "Choose the correct sentence.",
    "options": [
        "Scarcely had she entered when everyone applauded.",
        "Scarcely she entered.",
        "She scarcely entered.",
        "Entered scarcely."
    ],
    "answer": "Scarcely had she entered when everyone applauded."
},
{
    "question_id": "Q410",
    "level_id": "LEVEL4",
    "question": "Choose the correct meaning of 'Hit the nail on the head'.",
    "options": [
        "To say exactly the right thing",
        "To hammer a nail",
        "To hurt someone",
        "To miss the point"
    ],
    "answer": "To say exactly the right thing"
}
]


for question in questions:
    questions_table.put_item(Item=question)

print("✅ Successfully inserted 40 questions into Questions table.")