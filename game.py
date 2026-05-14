from random import randint
from os import system

MAX_TRIES = 7
HANGMAN_HASCII_ART = """     _    _                                         
    | |  | |                                        
    | |__| | __ _ _ __   __ _ _ __ ___   __ _ _ __  
    |  __  |/ _` | '_ \\ / _` | '_ ` _ \\ / _` | '_ \\
    | |  | | (_| | | | | (_| | | | | | | (_| | | | |
    |_|  |_|\\__,_|_| |_|\\__, |_| |_| |_|\\__,_|_| |_|
                        __/ |                      
                       |___/"""
HANGMAN_PHOTOS = {
0: """x-------x""",
1: """
    x-------x
    |
    |
    |
    |
    |
\t""",
2: """
    x-------x
    |       |
    |       0
    |
    |
    |
\t""", 
3: """
    x-------x
    |       |
    |       0
    |       |
    |
    |
\t""",
4: """
    x-------x
    |       |
    |       0
    |      /|\\
    |
    |
\t""",
5: """
    x-------x
    |       |
    |       0
    |      /|\\
    |      /
    |
\t""",
6: """
    x-------x
    |       |
    |       0
    |      /|\\
    |      / \\
    |
\t"""}
words = {
    "Animals": ["elephant", "giraffe", "dolphin", "butterfly", "penguin"],
    "Tech": ["computer", "keyboard", "software", "internet", "database"],
    "Food": ["chocolate", "pancakes", "spaghetti", "burrito", "avocado"],
    "Places": ["mountain", "island", "desert", "waterfall", "volcano"]
}

def print_menu() -> None:
    clean_screen()
    print(HANGMAN_HASCII_ART, '''
    Wellcome!
        1.  To play.
        2.  Exit.
            ''')

def show_current_status(tries_left: int, guessed_letters: set, hidden_form: str) -> None:
    clean_screen()
    print_msg(HANGMAN_PHOTOS[MAX_TRIES - tries_left], 'blue')
    print(f"You have left {tries_left} tries.\n")
    if guessed_letters:
        print("Guessed:")
        print(*guessed_letters, sep=' -> ', end='\n\n')
    print(*hidden_form, sep='')

def get_guess(guessed_letters: list[str], hidden_form: list[str]) -> str:
    guess = None
    while (guess is None) or not is_valid_input(guess, guessed_letters, hidden_form):
        guess = input("\n\nEnter your guess:\n").strip().lower()
    return guess

def is_guessed(guess: str, guessed_letters: list[str], hidden_form: list[str]) -> bool:
    return guess in guessed_letters or guess in hidden_form

def is_English_letter(char: str) -> bool:
    return 'a' <= char <= 'z'

def print_msg(msg, color):
    colors = {"red": 31, "green": 32, "blue": 94}
    print(f"\033[{colors[color]}m{msg}\033[0m")

def is_valid_input(guess: str, guessed_letters: list[str], hidden_form: list[str]) -> bool:
    if len(guess) != 1:
        msg = "The guess must be only one char."
    elif not is_English_letter(guess):
        msg = "The guess must be an English letter."
    elif is_guessed(guess, guessed_letters, hidden_form):
        msg = "You already have guessed this letter."
    else:
        return True
    print_msg(msg, 'red')
    return False

def clean_screen() -> bool:
    system('cls')

def show_categories() -> None:
    print("Please enter the category you want play: ")
    print(*words, sep=' / ')

def get_category() -> str:
    choice = None
    while not choice in words:
        if not choice is None:
            print_msg("Invalid input, press Enter to continue...", 'red')
            input()
        clean_screen()
        show_categories()
        choice = input().strip().capitalize()
    return choice

def choose_word() -> str:
    category = get_category()
    return words[category][randint(0, len(words[category]) - 1)].lower()

def show_final_result(hidden_form: list[str], secret_word: str) -> None:
    clean_screen()
    if is_wins(hidden_form):
        print_msg("Cangradlation.\nYou won!!!", 'green')
    else:
        print_msg("Nice try.\nYou lost", 'red')
        find_out_the_word(secret_word)
    input("Press Enter to continue...")

def find_out_the_word(secret_word: str) -> None:
    print("The word is: ", secret_word)

def is_wins(hidden_form: list[str]) -> bool:
    return not '_' in hidden_form

def update_hidden_form(cur_guess: str, hidden_form: list[str], secret_word: str) -> None:
    for idx, letter in enumerate(secret_word):
        if letter == cur_guess:
            hidden_form[idx] = letter

def run_game() -> None:
    secret_word = choose_word()
    guessed_letters = []
    hidden_form = ['_'] * len(secret_word)
    tries_left = MAX_TRIES

    while tries_left and not is_wins(hidden_form):
        show_current_status(tries_left, guessed_letters, hidden_form)
        cur_guess = get_guess(guessed_letters, hidden_form)  
        if cur_guess in secret_word:
            update_hidden_form(cur_guess, hidden_form, secret_word)
        else:
            tries_left -= 1
            guessed_letters.append(cur_guess)
    show_final_result(hidden_form, secret_word)

def main():
    keep_play = True    
    while keep_play:
        print_menu()
        match input().strip():
            case '1':
                run_game()
            case '2':
                keep_play = False
            case _:
                print("Invalid input, try again.")
                input("Press Enter to continue...")

if __name__ == '__main__':
    main()