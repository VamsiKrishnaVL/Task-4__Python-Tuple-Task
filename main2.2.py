# 2. Count Prime Numbers and store them in a new list
numbers = [10, 501, 22, 37, 100, 999, 87, 351]

prime_numbers = []


def is_prime(num):
    """Function to check if a number is prime"""
    if num <= 1:
        return False

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


for num in numbers:
    if is_prime(num):
        prime_numbers.append(num)

print("Prime Numbers:", prime_numbers)
print("Count of Prime Numbers:", len(prime_numbers))
