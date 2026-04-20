# ============================================================
# PART 2 - Exercises 1 to 10
# ============================================================

# Exercise 1: max_in_list() - returns the largest number in a list
def max_in_list(numbers):
    largest = numbers[0]
    for number in numbers[1:]:
        if number > largest:
            largest = number
    return largest


# Exercise 2: mas_larga() - returns the longest word in a list
def mas_larga(words):
    longest = words[0]
    for word in words[1:]:
        if len(word) > len(longest):
            longest = word
    return longest


# Exercise 3: filtrar_palabras() - returns words with more than n characters
def filtrar_palabras(words, n):
    result = []
    for word in words:
        if len(word) > n:
            result.append(word)
    return result


# Exercise 4: count_uppercase() - counts uppercase letters in a string
def count_uppercase(text):
    count = 0
    for char in text:
        if char.isupper():
            count += 1
    return count


def run_uppercase_counter():
    text = input("Enter a string: ")
    total = count_uppercase(text)
    print(f"The string has {total} uppercase letter(s).")


# Exercise 5: binary_to_int() - converts a binary string to an integer
def binary_to_int(binary_str):
    result = 0
    for bit in binary_str:
        result = result * 2 + int(bit)
    return result


def run_binary_converter():
    binary = input("Enter a binary number: ")
    print(f"Binary '{binary}' in decimal = {binary_to_int(binary)}")


# Exercise 6: age calculator for three people in the current year
def run_age_calculator():
    current_year = int(input("Enter the current year: "))
    print()
    for i in range(1, 4):
        name = input(f"Enter the name of person {i}: ")
        birth_year = int(input(f"Enter the birth year of {name}: "))
        age = current_year - birth_year
        print(f"  {name} will turn {age} years old in {current_year}.")
    print()


# Exercise 7: count people older than 20 from a tuple of ages
def count_older_than_20(ages):
    count = 0
    for age in ages:
        if age > 20:
            count += 1
    return count


def run_age_tuple():
    ages = (15, 22, 17, 30, 45, 19, 21, 8, 60, 18)
    print(f"Ages: {ages}")
    total = count_older_than_20(ages)
    print(f"Number of people older than 20: {total}")


# Exercise 8: count names starting with a given letter
def count_names_starting_with(names, letter):
    count = 0
    for name in names:
        if name.lower().startswith(letter.lower()):
            count += 1
    return count


def run_name_counter():
    names = ["Alice", "Bob", "Anna", "Carlos", "Amanda", "David", "Adrian"]
    letter = input("Enter the letter to search for: ")
    total = count_names_starting_with(names, letter)
    print(f"Names starting with '{letter}': {total}")
    print(f"  -> {[n for n in names if n.lower().startswith(letter.lower())]}")


# Exercise 9: contar_vocales() - counts each vowel in a word
def contar_vocales(word):
    vowels = "aeiou"
    counts = {v: 0 for v in vowels}
    for char in word.lower():
        if char in counts:
            counts[char] += 1
    return counts


def run_vowel_counter():
    word = input("Enter a word: ")
    counts = contar_vocales(word)
    print(f"Vowel count in '{word}':")
    for vowel, count in counts.items():
        print(f"  '{vowel}': {count}")


# Exercise 10: es_bisiesto() - determines if a year is a leap year
def es_bisiesto(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


# ============================================================
# Demo runs
# ============================================================
def run_demos():
    print("=" * 50)
    print("PART 2 - DEMOS")
    print("=" * 50)

    # Ex 1
    print(f"\n[Ex 1] max_in_list([3, 1, 7, 2, 9, 4]) -> {max_in_list([3, 1, 7, 2, 9, 4])}")

    # Ex 2
    words = ["cat", "elephant", "dog", "rhinoceros", "ox"]
    print(f"\n[Ex 2] mas_larga({words}) -> '{mas_larga(words)}'")

    # Ex 3
    print(f"\n[Ex 3] filtrar_palabras({words}, 4) -> {filtrar_palabras(words, 4)}")

    # Ex 4
    sample = "Hello World FROM Python"
    print(f"\n[Ex 4] count_uppercase('{sample}') -> {count_uppercase(sample)}")

    # Ex 5
    print(f"\n[Ex 5] binary_to_int('1010') -> {binary_to_int('1010')}")
    print(f"[Ex 5] binary_to_int('11111111') -> {binary_to_int('11111111')}")

    # Ex 6 - skipped in demo (requires input)
    print("\n[Ex 6] (requires user input — run run_age_calculator() manually)")

    # Ex 7
    print(f"\n[Ex 7]", end=" ")
    run_age_tuple()

    # Ex 8 - skipped in demo (requires input)
    print("[Ex 8] (requires user input — run run_name_counter() manually)")

    # Ex 9 - skipped in demo (requires input)
    sample_word = "programming"
    print(f"\n[Ex 9] contar_vocales('{sample_word}') -> {contar_vocales(sample_word)}")

    # Ex 10
    print(f"\n[Ex 10] es_bisiesto(2000) -> {es_bisiesto(2000)}")
    print(f"[Ex 10] es_bisiesto(1900) -> {es_bisiesto(1900)}")
    print(f"[Ex 10] es_bisiesto(2024) -> {es_bisiesto(2024)}")
    print(f"[Ex 10] es_bisiesto(2023) -> {es_bisiesto(2023)}")
