from utils import load_data
from collections import Counter
from functools import reduce

data = load_data(1)

frequencies = Counter(data)

buckets = [[] for _ in range(len(data)+1)]

for num, freq in frequencies.items():
    buckets[freq].append(num)

# Part 1 (3 most common ids)
top_three = []

for i in range(len(buckets)-1, -1, -1):
    for num in buckets[i]:
        if len(top_three) < 3:
            top_three.append(int(num))

first_result = reduce(lambda res, cur: res * cur, top_three)
print('Part 1', first_result)

# part 2 (3 least common ids)
bottom_three = []

for i in range(len(buckets)):
    for num in buckets[i]:
        if len(bottom_three) < 3:
            bottom_three.append(int(num))

second_result = reduce(lambda res, cur: res * cur, bottom_three)
print('Part 2', second_result)

