# 3. Find Happy Numbers in the given list
numbers = [10, 501, 22, 37, 100, 999, 87, 351]


def is_happy_number(num):
    """Function to check if number is a happy number"""
    visited = set()

    while num != 1 and num not in visited:
        visited.add(num)
        num = sum(int(digit) ** 2 for digit in str(num))

    return num == 1


happy_count = 0

for num in numbers:
    if is_happy_number(num):
        happy_count += 1

print("Count of Happy Numbers:", happy_count)