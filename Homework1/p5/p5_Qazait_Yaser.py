def caesar_cipher(text, shift):
    """Encrypt text using a Caesar cipher."""
    lowercase = "abcdefghijklmnopqrstuvwxyz"
    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    ciphered_text = ""

    for character in text:
        if character in lowercase:
            index = lowercase.index(character)
            new_index = (index + shift) % 26
            ciphered_text += lowercase[new_index]
        elif character in uppercase:
            index = uppercase.index(character)
            new_index = (index + shift) % 26
            ciphered_text += uppercase[new_index]
        else:
            ciphered_text += character

    return ciphered_text


def caesar_decipher(cyphertext, shift):
    """Decrypt text that was encrypted with a Caesar cipher."""
    lowercase = "abcdefghijklmnopqrstuvwxyz"
    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    clear_text = ""

    for character in cyphertext:
        if character in lowercase:
            index = lowercase.index(character)
            new_index = (index - shift) % 26
            clear_text += lowercase[new_index]
        elif character in uppercase:
            index = uppercase.index(character)
            new_index = (index - shift) % 26
            clear_text += uppercase[new_index]
        else:
            clear_text += character

    return clear_text


def letter_frequency(text):
    """Return the frequency of each alphabet letter in text."""
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    frequencies = {}

    for letter in alphabet:
        frequencies[letter] = 0

    for character in text:
        character = character.lower()

        if character in alphabet:
            frequencies[character] += 1

    return frequencies


def main():
    """Run the interactive Caesar cipher menu."""
    while True:
        print("\nCaesar Cipher Menu")
        print("1. Encrypt and analyze a message")
        print("2. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            message = input("Enter a message: ")
            shift = int(input("Enter shift value: "))

            ciphered_text = caesar_cipher(message, shift)
            deciphered_text = caesar_decipher(ciphered_text, shift)
            frequencies = letter_frequency(message)

            print("\nCiphered text:", ciphered_text)

            print("\nLetter frequencies:")
            for letter in frequencies:
                print("{}: {}".format(letter, frequencies[letter]))

            print("\nDeciphered text:", deciphered_text)

        elif choice == "2":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()