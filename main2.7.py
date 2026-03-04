# 7. First non-repeating element in a list
numbers = [4, 5, 1, 2, 0, 4]

first_non_repeating = None

for num in numbers:
    if numbers.count(num) == 1:
        first_non_repeating = num
        break

print("First non-repeating element:", first_non_repeating)