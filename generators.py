# 1. Basic Iterator with iter() and next()
numbers = [1, 2, 3]
my_iter = iter(numbers)

print(next(my_iter))
print(next(my_iter))
print(next(my_iter))



# 2. Loop Through an Iterator
numbers = [10, 20, 30]
my_iter = iter(numbers)

for num in my_iter:
    print(num)



# 3. Create a Custom Iterator (class-based)
class Counter:
    def __init__(self, max):
        self.max = max
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.max:
            self.current += 1
            return self.current
        else:
            raise StopIteration

counter = Counter(5)
for num in counter:
    print(num)



# 4. Generator Function using yield
def square_generator(n):
    for i in range(n):
        yield i * i

for value in square_generator(5):
    print(value)



# 5. Generator Expression
squares = (x * x for x in range(5))
for num in squares:
    print(num)