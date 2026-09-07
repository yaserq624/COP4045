def find_Pythagorean(n):
    result = []

    for a in range(1, n + 1):
        for b in range(1, n + 1):
            for c in range(1, n + 1):
                if a ** 2 + b ** 2 == c ** 2:
                    result.append((a, b, c))

    return result


n = int(input("Enter a positive integer n: "))
print(find_Pythagorean(n))