def find_dup_str(s, n):
    for i in range(len(s) - n + 1):
        substring = s[i:i + n]

        for j in range(i + n, len(s) - n + 1):
            if s[j:j + n] == substring:
                return substring

    return ""


def find_max_dup(s):
    longest = ""

    for n in range(1, len(s) + 1):
        duplicate = find_dup_str(s, n)

        if duplicate != "":
            longest = duplicate
        else:
            break

    return longest


s = input("Enter a string: ")
n = int(input("Enter substring length n: "))

print(find_dup_str(s, n))
print(find_max_dup(s))