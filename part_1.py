# ============================================================
# PART 1 - Exercises 1 to 10
# ============================================================

# Exercise 1: max() - returns the greater of two numbers
def max(a, b):
    if a >= b:
        return a
    return b


# Exercise 2: max_of_three() - returns the greatest of three numbers
def max_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    return c


# Exercise 3: length() - calculates the length of a list or string
def length(sequence):
    count = 0
    for _ in sequence:
        count += 1
    return count


# Exercise 4: is_vowel() - returns True if character is a vowel
def is_vowel(char):
    return char.lower() in "aeiouáéíóú"


# Exercise 5: sum() and multip() - sum and multiply all numbers in a list
def sum(numbers):
    total = 0
    for n in numbers:
        total += n
    return total


def multip(numbers):
    result = 1
    for n in numbers:
        result *= n
    return result


# Exercise 6: inverse() - reverses a string
def inverse(text):
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text


# Exercise 7: is_palindromo() - returns True if the word is a palindrome
def is_palindromo(word):
    return word.lower() == inverse(word.lower())


# Exercise 8: superposition() - returns True if two lists share at least one member
def superposition(list1, list2):
    for item1 in list1:
        for item2 in list2:
            if item1 == item2:
                return True
    return False


# Exercise 9: generate_n_characters() - returns a character repeated n times
def generate_n_characters(n, char):
    result = ""
    for _ in range(n):
        result += char
    return result


# Exercise 10: procedure() - prints a histogram from a list of integers
def procedure(numbers):
    print("Histogram:")
    for number in numbers:
        bar = generate_n_characters(number, "*")
        print(f"  {number} | {bar}")


# ============================================================
# Demo runs
# ============================================================
def run_demos():
    print("=" * 50)
    print("PART 1 - DEMOS")
    print("=" * 50)

    # Ex 1
    print(f"\n[Ex 1] max(3, 7)       -> {max(3, 7)}")
    print(f"[Ex 1] max(10, 2)      -> {max(10, 2)}")

    # Ex 2
    print(f"\n[Ex 2] max_of_three(1, 9, 5)  -> {max_of_three(1, 9, 5)}")

    # Ex 3
    print(f"\n[Ex 3] length('hello')        -> {length('hello')}")
    print(f"[Ex 3] length([1, 2, 3, 4])   -> {length([1, 2, 3, 4])}")

    # Ex 4
    print(f"\n[Ex 4] is_vowel('a')  -> {is_vowel('a')}")
    print(f"[Ex 4] is_vowel('b')  -> {is_vowel('b')}")

    # Ex 5
    print(f"\n[Ex 5] sum([1,2,3,4])    -> {sum([1, 2, 3, 4])}")
    print(f"[Ex 5] multip([1,2,3,4]) -> {multip([1, 2, 3, 4])}")

    # Ex 6
    print(f"\n[Ex 6] inverse('estoy probando') -> '{inverse('estoy probando')}'")

    # Ex 7
    print(f"\n[Ex 7] is_palindromo('radar')  -> {is_palindromo('radar')}")
    print(f"[Ex 7] is_palindromo('hello')  -> {is_palindromo('hello')}")

    # Ex 8
    print(f"\n[Ex 8] superposition([1,2,3], [4,5,3]) -> {superposition([1, 2, 3], [4, 5, 3])}")
    print(f"[Ex 8] superposition([1,2,3], [4,5,6]) -> {superposition([1, 2, 3], [4, 5, 6])}")

    # Ex 9
    print(f"\n[Ex 9] generate_n_characters(5, 'x') -> '{generate_n_characters(5, 'x')}'")

    # Ex 10
    print(f"\n[Ex 10]")
    procedure([4, 9, 7])
