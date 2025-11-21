#find the sum of even valued terms in fibonacci series

def sum_even_fibonacci_n_terms(n):
    a, b = 1, 2
    total = 0
    count = 1

    while count <= n:
        if a % 2 == 0:
            total += a
        a, b = b, a + b
        count += 1

    return total

print(sum_even_fibonacci_n_terms(5))
