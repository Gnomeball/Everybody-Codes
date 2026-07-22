# Part one

with open("./data/part-a.txt") as file:
    runes, words = file.read().split("\n\n")
    runes = runes.replace("WORDS:", "").split(",")
    words = words.replace(".", "").replace(",", "")#.replace(" ", "")

total = sum(words.count(rune) for rune in runes)

print("Part one =", total)

# Part two

with open("./data/part-b.txt") as file:
    runes, words = file.read().split("\n\n")
    runes = runes.replace("WORDS:", "").split(",")
    words = words.splitlines()

# function to count how many letters in a word are used by runes

def count_used_letters(word, runes):

    # function to count how many letters in a word are used by a rune

    def used_letters_by_rune(word, rune):
        used = set()
        rune_len = len(rune)
        reversed_rune = rune[::-1]
        for i in range(len(word)-rune_len+1):
            snippet = word[i:i+rune_len]
            if rune == snippet or reversed_rune == snippet:
                used = used.union(_ for _ in range(i, i+rune_len))
        return used

    used = set()
    for rune in runes:
        used = used.union(used_letters_by_rune(word, rune))
    return len(used)

total = sum(count_used_letters(word, runes) for word in words)

print("Part two =", total)

# Part three

from numpy import transpose

with open("./data/part-c.txt") as file:
    runes, words_base = file.read().split("\n\n")
    runes = runes.replace("WORDS:", "").split(",")
    words = [ "".join(word) for word in words_base.splitlines() ]
    wused = [ [ False for _ in word ] for word in words_base.splitlines() ]

# Function to count up instances of True values in the grid

def count_used_tiles(wused):
    return sum([ word.count(True) for word in wused ])

def find_all_indices(string, substring):
    start = 0
    indices = []
    while True:
        start = string.find(substring, start)
        if start == -1:  # No more occurrences found
            break
        indices.append(start)
        start += 1  # Move to the next character for the next search
    return indices

# Count up tiles used by Horizontal runes

for rune in runes:
    w = 0
    for word in words:
        temp_word = word + word
        indices = find_all_indices(temp_word, rune) + find_all_indices(temp_word, rune[::-1])
        if indices != []:
            for i in indices:
                for n in range(len(rune)):
                    wused[w][(i + n) % len(word)] = True
        w += 1

# Rotate grid to catch vertical words
words = [ "".join(word) for word in transpose([ [_ for _ in word] for word in words]) ]
wused = [ [ bool(_) for _ in word] for word in transpose(wused) ]

# Count up vertical words

for rune in runes:
    w = 0
    for word in words:
        indices = find_all_indices(word, rune) + find_all_indices(word, rune[::-1])
        if indices != []:
            for i in indices:
                for n in range(len(rune)):
                    wused[w][i + n] = True
        w += 1

print(f"Part three = {count_used_tiles(wused)}")
