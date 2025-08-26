TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',

    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',

    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

# ---------------------------------------
# Registrovaní uživatelé
# ---------------------------------------
USERS = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}

# ---------------------------------------
# Přihlášení
# ---------------------------------------
username = input("username: ")
password = input("password: ")

# Ověření jména a hesla
if username in USERS and USERS[username] == password:
    print("-" * 40)
    print("Welcome to the app,", username)
    print("We have", len(TEXTS), "texts to be analyzed.")
    print("-" * 40)
else:
    print("unregistered user, terminating the program..")
    quit()

# Výběr textu
choice = input("Enter a number btw. 1 and " + str(len(TEXTS)) + " to select: ")

# Musí to být číslo
if not choice.isdigit():
    print("Invalid input, terminating the program..")
    quit()

# Převedeme na číslo
choice = int(choice)

# Musí být v rozsahu
if choice < 1 or choice > len(TEXTS):
    print("Invalid choice, terminating the program..")
    quit()

# ---------------------------------------
# Analýza textu
# ---------------------------------------
import string

text = TEXTS[choice - 1]
words = text.split()

# Očištění slov od čárek, teček apod.
clean_words = []
for word in words:
    word = word.strip(string.punctuation)
    clean_words.append(word)

# Počítání různých kategorií
total_words = len(clean_words)

titlecase_words = 0
uppercase_words = 0
lowercase_words = 0
numeric_strings = []
sum_numbers = 0

for w in clean_words:
    if w.istitle():
        titlecase_words += 1
    elif w.isupper():
        uppercase_words += 1
    elif w.islower():
        lowercase_words += 1

    if w.isdigit():
        numeric_strings.append(w)
        sum_numbers += int(w)

# ---------------------------------------
# Výpis výsledků
# ---------------------------------------
print("-" * 40)
print("There are", total_words, "words in the selected text.")
print("There are", titlecase_words, "titlecase words.")
print("There are", uppercase_words, "uppercase words.")
print("There are", lowercase_words, "lowercase words.")
print("There are", len(numeric_strings), "numeric strings.")
print("The sum of all the numbers", sum_numbers)
print("-" * 40)

# ---------------------------------------
# Sloupcový graf
# ---------------------------------------
print("LEN|  OCCURRENCES  |NR.")
print("-" * 40)

# Spočítáme délky slov
lengths = []
for w in clean_words:
    lengths.append(len(w))

# Seřadíme délky
unique_lengths = sorted(set(lengths))

# Vykreslíme graf
for length in unique_lengths:
    count = lengths.count(length)
    stars = "*" * count
    print(str(length).rjust(3) + "| " + stars.ljust(15) + " |" + str(count))
