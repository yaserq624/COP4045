# Yaser Qazait
# COP4045 - Homework 2
# Problem 2: Comprehensions


def main():
    print("Yaser Qazait - Homework 2 - Problem 2")

    # Part (a)
    print("\nProblem 2(a): Number Tuples")

    result_a = [
        (a, b, c, d)
        for a in range(1, 11)
        for b in range(1, 11)
        for c in range(1, 11)
        for d in range(1, 11)
        if len({a, b, c, d}) == 4
        and a ** 2 + b ** 2 == c ** 2 + d ** 2
    ]

    print(result_a)

    # Part (b)
    print("\nProblem 2(b): String Lengths")

    words = ['One', 'SEVEN', 'three', 'two', 'Ten']

    result_b = [
        (word.lower(), len(word))
        for word in words
        if len(word) < 5
    ]

    print(result_b)

    # Part (c)
    print("\nProblem 2(c): Name Formatting")

    names = [
        'Christopher Ashton Kutcher',
        'Elizabeth Stamatina Fey'
    ]

    result_c = [
        parts[0] + " " + parts[1][0] + ". " + parts[2]
        for parts in [name.split() for name in names]
    ]

    print(result_c)

    # Part (d)
    print("\nProblem 2(d): Anagrams")

    lst1 = ["Spam", "Trams", "Elbows", "Tops", "Astral"]
    lst2 = ["Bowels", "Sample", "Altars", "Stop", "Course", "Smart"]

    result_d = [
        (w1, w2)
        for w1 in lst1
        for w2 in lst2
        if sorted(w1.lower()) == sorted(w2.lower())
    ]

    print(result_d)

    # Part (e)
    print("\nProblem 2(e): Dictionary of String Lengths")

    s = ['one', 'two', 'three']

    result_e = {
        word: len(word)
        for word in s
    }

    print(result_e)

    # Part (f)
    print("\nProblem 2(f): Vowel Dictionary")

    text = "Hello world"

    result_f = {
        i: c
        for i, c in enumerate(text)
        if c.lower() in "aeiou"
    }

    print(result_f)


if __name__ == "__main__":
    main()