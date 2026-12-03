from collections import Counter

with open('input.txt', 'r') as f:
    data = f.read().split()
    counter = Counter(data)

# part 1
# result = 1
# for item in counter.most_common(3):
#     result *= int(item[0])
# print(result)

# part 2
result = 1
for item in counter.most_common()[-3:]:
    result *= int(item[0])

print(result)
