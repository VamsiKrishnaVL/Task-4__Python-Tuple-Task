# 4. Sum of first and last digit of an integer
number = 12345

number_str = str(number)

first_digit = int(number_str[0])
last_digit = int(number_str[-1])

result = first_digit + last_digit

print("Sum of first and last digit:", result)
