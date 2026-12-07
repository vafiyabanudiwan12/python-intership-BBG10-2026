# Task 2: Custom Iterator Class
class EvenNumbers:
    def __init__(self, n):
        self.n = n
        self.count = 0
        self.current = 2

    def __iter__(self):
        return self

    def __next__(self):
        if self.count >= self.n:
            raise StopIteration
        value = self.current
        self.current += 2
        self.count += 1
        return value

for num in EvenNumbers(5):
    print(num)