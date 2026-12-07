# Task 3: Generator Function filter_positive
def filter_positive(numbers):
    for num in numbers:
        if num > 0:
            yield num

for num in filter_positive([3, -1, 7, -9, 0, 5, -2]):
    print(num)