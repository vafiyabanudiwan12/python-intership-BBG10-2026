# Task 5: Infinite Generator
def natural_numbers():
    n = 1
    while True:
        yield n
        n += 1
print("First 8 natural numbers:")
gen = natural_numbers()
for _ in range(8):
    print(next(gen))
    