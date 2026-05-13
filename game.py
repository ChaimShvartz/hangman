from random import randint

MAX_TRIES = 7
words = [
    "apple", "pizza", "guitar", "summer", "school", 
    "rocket", "mountain", "astronaut", "computer", "elephant", 
    "universe", "adventure", "chocolate", "pyramid", "rhythm", 
    "sphinx", "unknown", "jukebox", "whiskey", "zodiac"
]
guessed_letters = set()
secret_word = words[randint(0, len(words) - 1)].lower()
hidden_letter = set(secret_word)
tries_left = MAX_TRIES
is_wins = False

print("The word is: ", secret_word) # for the pilote

while tries_left and not is_wins:
    print(f"You have left {tries_left} tries.")
    print("You had guessed:")
    print(*guessed_letters, sep=' -> ')
    for letter in secret_word:
        print(letter if letter in guessed_letters else '_', end=' ')
        
    cur_guess = input("\nEnter your guess:\n").strip().lower()
    guessed_letters.add(cur_guess)

    print('\n', '=' * 20, '\n')

    if not cur_guess in hidden_letter:
        tries_left -= 1
    elif guessed_letters == hidden_letter:
        is_wins = True
        
if is_wins:
    print("Cangradlation")
else:
    print(f"Nice try\nThe word was: {secret_word}")