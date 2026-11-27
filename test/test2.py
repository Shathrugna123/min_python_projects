import random
random_number = random.randint(1, 100)
number = []

for i in range(5):
    number.append(random.randint(1, 100))

print(number)

def find_max_min(numbers):
    max_num = max(numbers)
    min_num = min(numbers)
    return max_num, min_num
result = find_max_min(number)
print("Maximum number:", result[0])
print("Minimum number:", result[1])