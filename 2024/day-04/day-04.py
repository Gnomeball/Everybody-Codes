from math import ceil

with open("./data/part-a.txt") as file:
    nails_a = list(map(int, file.read().splitlines()))

def count_hits(nails):
    shortest_nail = min(nails)
    hits = 0
    for nail in nails:
        hits += nail - shortest_nail
    return hits

# part one

print(count_hits(nails_a))

# part two

with open("./data/part-b.txt") as file:
    nails_b = list(map(int, file.read().splitlines()))

print(count_hits(nails_b))

# part three

with open("./data/part-c.txt") as file:
    nails_c = list(map(int, file.read().splitlines()))

average_nail = ceil(sum(nails_c) / len(nails_c))

hits = 0
for nail in nails_c:
    hits += abs(nail - average_nail)

print(hits)