def sum_of_digits(n):
    if n < 10:
        return n
    digit = n%10
    return (digit + sum_of_digits(n//10))

print(sum_of_digits(10))