def is_perfect(n):
    return sum(i for i in range(1, n // 2 + 1) if n % i == 0) == n

def is_deficient(n):
    return sum(i for i in range(1, n // 2 + 1) if n % i == 0) < n

def is_abundant(n):
    return sum(i for i in range(1, n // 2 + 1) if n % i == 0) > n

def is_square(n):
    return int(n**0.5) ** 2 == n

def is_triangular(n):
    return ((8 * n + 1) ** 0.5).is_integer()

def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(c) ** 2 for c in str(n))
    return n == 1

def is_narcissistic(n):
    digits = list(map(int, str(n)))
    return n == sum(d ** len(digits) for d in digits)

def is_palindromic(n):
    s = str(n)
    return s == s[::-1]

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def fibonacci(limit):
    fibs = [0, 1]
    while fibs[-1] + fibs[-2] <= limit:
        fibs.append(fibs[-1] + fibs[-2])
    return [f for f in fibs if f <= limit]


def generate_triplets(limit):
    triplets = []
    for a in range(1, limit + 1):
        for b in range(a, limit + 1):
            c = (a**2 + b**2) ** 0.5
            if c.is_integer() and c <= limit:
                triplets.append((a, b, int(c)))
    return triplets

def generate_numbers(start, end):
    numbers = {
        "Perfect Numbers": [n for n in range(start, end + 1) if is_perfect(n)],
        "Deficient Numbers": [n for n in range(start, end + 1) if is_deficient(n)],
        "Abundant Numbers": [n for n in range(start, end + 1) if is_abundant(n)],
        "Square Numbers": [n for n in range(start, end + 1) if is_square(n)],
        "Triangular Numbers": [n for n in range(start, end + 1) if is_triangular(n)],
        "Happy Numbers": [n for n in range(start, end + 1) if is_happy(n)],
        "Narcissistic Numbers": [n for n in range(start, end + 1) if is_narcissistic(n)],
        "Palindromic Numbers": [n for n in range(start, end + 1) if is_palindromic(n)],
        "Prime Numbers": [n for n in range(start, end + 1) if is_prime(n)],
        "Fibonacci Numbers": fibonacci(end),
        "Pythagorean Triplets": generate_triplets(end),
    }
    return numbers

# Example usage
start = 1
end = 1000
results = generate_numbers(start, end)
for category, nums in results.items():
    print(f"{category}: {nums}\n")
