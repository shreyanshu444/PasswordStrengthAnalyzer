import itertools
from patterns import leetspeak


def generate_wordlist(name, pet, year, keyword):
    base_words = [name, pet, keyword]
    base_words = [w for w in base_words if w]

    suffixes = [year, "123", "007", "2024", "2025"]
    wordlist = set()

    for word in base_words:
        wordlist.add(word.lower())
        wordlist.add(word.capitalize())
        wordlist.add(word.upper())
        wordlist.add(leetspeak(word.lower()))

        for s in suffixes:
            wordlist.add(word + s)
            wordlist.add(word.capitalize() + s)
            wordlist.add(leetspeak(word) + s)

    for combo in itertools.permutations(base_words, 2):
        wordlist.add(combo[0] + combo[1])
        wordlist.add(combo[0] + "_" + combo[1])

    return sorted(wordlist)
