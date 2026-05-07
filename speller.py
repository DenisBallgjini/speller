def load_dictionary():
    return {
        "apple",
        "banana",
        "computer",
        "science",
        "python",
        "weather",
        "algorithm",
        "project"
    }


def check_spelling(text, dictionary):
    words = text.lower().split()

    misspelled = []

    for word in words:
        if word not in dictionary:
            misspelled.append(word)

    return misspelled


dictionary = load_dictionary()

text = input("Enter text: ")

misspelled_words = check_spelling(text, dictionary)

print("\n=== Spell Check Results ===")

if misspelled_words:
    print("Misspelled words found:")
    for word in misspelled_words:
        print(f"- {word}")
else:
    print("No misspelled words found.")
