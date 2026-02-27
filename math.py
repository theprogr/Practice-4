import math
import random


# 1. Built-in Math Functions
print(min(3, 7, 1))
print(max(3, 7, 1))
print(abs(-10))
print(round(3.14159, 2))
print(pow(2, 3))



# 2. math Module Functions
print(math.sqrt(16))
print(math.ceil(4.3))
print(math.floor(4.7))
print(math.pi)
print(math.e)



# 3. Trigonometry
print(math.sin(math.pi / 2))
print(math.cos(0))



# 4. random Module
print(random.random())       # float between 0 and 1
print(random.randint(1, 10)) # random int



# 5. choice() and shuffle()
items = [1, 2, 3, 4]
print(random.choice(items))

random.shuffle(items)
print(items)