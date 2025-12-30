users = {"bob": "123", "ann": "pass123", "mike": "password123", "liz": "pass123"}

TEXTS = [
    """Situated about 10 miles west of Kemmerer, Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply some 1000 feet above Twin Creek Valley to an elevation
    of more than 7500 feet above sea level. The butte is located just north of US 30 and the
    Union Pacific Railroad, which traverse the valley.""",
    """At the base of Fossil Butte are the bright red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation, which are about 300 feet thick.""",
    """The monument contains 8198 acres and protects a portion of the largest deposit of freshwater
    fish fossils in the world. The richest fossil fish deposits are found in multiple limestone layers,
    which lie some 100 feet below the top of the butte. The fossils represent several varieties of
    perch, as well as other freshwater genera and herring similar to those in modern oceans."""
]

username = input("Enter username: ")
password = input("Enter password: ")

print("-" * 40)

if users.get(username) != password:
    print("Unregistered user, terminating the program..")
    raise SystemExit

print(f"Welcome to the app, {username}")
print(f"We have {len(TEXTS)} texts to be analyzed.")
print("-" * 40)

choice = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")

if not choice.isdigit():
    print("Invalid input, terminating the program..")
    raise SystemExit

idx = int(choice) - 1
if idx < 0 or idx >= len(TEXTS):
    print("Invalid input, terminating the program..")
    raise SystemExit

text = TEXTS[idx]
words_raw = text.split()

punct = ".,!?;:\"'()[]{}"
words = []
lengths = {}

titlecase = upper = lower = numbers = total = 0

for w in words_raw:
    clean = w.strip(punct)
    if not clean:
        continue
    words.append(clean)

    if clean.istitle():
        titlecase += 1
    elif clean.isupper() and clean.isalpha():
        upper += 1
    elif clean.islower():
        lower += 1

    if clean.isdigit():
        numbers += 1
        total += int(clean)

    l = len(clean)
    lengths[l] = lengths.get(l, 0) + 1

print("-" * 40)
print(f"There are {len(words)} words in the selected text.")
print(f"There are {titlecase} titlecase words.")
print(f"There are {upper} uppercase words.")
print(f"There are {lower} lowercase words.")
print(f"There are {numbers} numeric strings.")
print(f"The sum of all the numbers {total}")
print("-" * 40)

print("LEN|  OCCURRENCES  |NR.")
print("-" * 40)
for l in sorted(lengths):
    count = lengths[l]
    print(f"{l:>3}|{'*' * count:<13}|{count}")
