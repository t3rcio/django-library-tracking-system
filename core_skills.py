
import random
MAX_LIMIT = 20
# 1. Create a list of 10 random numbers between 1 and 20.
rand_list = random.sample(range(1, MAX_LIMIT), 10)

# 2. Filter Numbers Below 10 (List Comprehension)
list_comprehension_below_10 = [
    number
    for number in rand_list
    if number < 10
]
print("The list_comprehension_below_10 (using list comprehension)", list_comprehension_below_10)

# 3. Filter Numbers Below 10 (Using filter)
list_comprehension_below_10 = list(filter(lambda number: number < 10, rand_list))
print("The list_comprehension_below_10 (using filter)", list_comprehension_below_10)