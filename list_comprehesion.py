import random

lst = random.sample(range(10, 20), 10)

print(f"Original list: {lst}")

new_list = [item for item in lst if item % 2 == 0]

print(f"New list: {new_list}")

# print([item for item in random.sample(range(1, 100), 10) if item % 2 == 0])