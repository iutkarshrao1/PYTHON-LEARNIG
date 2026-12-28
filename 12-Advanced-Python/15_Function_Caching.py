# Using caching to store previous results
from functools import lru_cache

@lru_cache(maxsize=None)
def square(num):

    print("Calculating square...")

    return num * num


print(square(5))
print(square(5))  # Uses cached result
print(square(10))