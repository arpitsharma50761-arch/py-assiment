# List of numbers
numbers = [2, 4, 5, 7, 9, 11, 15, 17, 20, 23]

print("Prime numbers in the list are:")

for num in numbers:
    if num > 1:  # Prime numbers are greater than 1
        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            print(num)