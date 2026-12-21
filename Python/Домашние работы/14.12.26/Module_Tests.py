import string_utils
import random_utils
import constants

# 1
first = "classification"
second = "radar"

print(f"Uppercase: {string_utils.uppercase(first)}")
print(f"Characters count: {string_utils.count_characters(first)}")
print(f"Is palindrome: {string_utils.is_palindrome(second)}")

# 2
print(f"Random number: {random_utils.random_integer(1, 25)}")

list1 = random_utils.random_list(5, 1, 10)
print(f"Random list: {list1}")

random_utils.shuffle(list1)
print(f"Shuffled list: {list1}")

# 3
radius = 5
print(f"Circle length: {2 * constants.pi * radius}")
print(f"Light in 5 seconds: {constants.speed_of_light * 5}")
print(f"Double gravity: {constants.gravity * 2}")