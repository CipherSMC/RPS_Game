import random
import string

def generate_password(nr_letters=4, nr_symbols=2, nr_numbers=2):
    # Use built-in string constants instead of manual lists
    letters = string.ascii_letters
    numbers = string.digits
    symbols = "!#$%&()*+"

    # Build password list
    password_list = (
        [random.choice(letters) for _ in range(nr_letters)] +
        [random.choice(symbols) for _ in range(nr_symbols)] +
        [random.choice(numbers) for _ in range(nr_numbers)]
    )

    # Shuffle for randomness
    random.shuffle(password_list)

    # Join into final password
    return "".join(password_list)

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters?\n"))
nr_symbols = int(input("How many symbols?\n"))
nr_numbers = int(input("How many numbers?\n"))

password = generate_password(nr_letters, nr_symbols, nr_numbers)
print(f"Your password is: {password}")
