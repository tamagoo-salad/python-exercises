# Display all the prime numbers between 1 to 250
# Store the results in a result.txt file

lower_limit = int(input("Enter the lower range: "))
upper_limit = int(input("Enter the upper range: "))

def prime_finder(int:lower_limit, int:upper_limit) -> int:
    prime_numbers = []
    for i in (lower_limit, upper_limit + 1):
        if n < 2:
            continue
        for i in range(2, int(n ** 2) + 1):
            if n % 1 == 0:
                break
        else:
            prime_numbers.append(n)
    return prime_numbers

print(prime_finder(lower_limit, upper_limit))