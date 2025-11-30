
import random
import time

line = 47*"-"
number_length = 4
round_results = []

print(f"Hi there! \n{line} \nI've generated a random {number_length} digit number for you. \nLet's play a bulls and cows game.\n{line}")

def generate_secret_digit() -> str:
    """
    Generates a secret number of number_length digits: 1) first digit is 1–9; 2) remaining digits are unique and exclude the first one.
    """
    first_digit = random.randint(1, 9)
    remaining_numbers = [d for d in "0123456789" if d != str(first_digit)]
    other_digits = random.sample(remaining_numbers, number_length - 1)
    secret_number = str(first_digit) + "".join(other_digits)
    return secret_number

def user_number_is_valid(user_input) -> bool | None:
    """
    Validates whether the user-entered number (string) is valid.
    If the number is invalid, the function prints an error message. If the number is valid, it returns True.
    """
    if len(str(user_input)) != number_length:
        print(f"The number must consist of exactly {number_length} digits! Your number has {len(str(user_input))} digits. Try again.")
    elif user_input.isdigit() == False:
        print(f"Your input contains non-digit characters. Please enter digits only.")
    elif user_input[0] == "0":
        print(f"The number cannot start with zero. Try again.")
    elif len(user_input) != len(set(user_input)):
        print(f"The number contains duplicate digits. Please enter a number with unique digits.")
    else:
        return True

def game(round_number: int) -> None:
    """
    Runs a single round of the bulls and cows game.

    The player tries to guess a (number_length)-digit secret number. After each guess, the function prints: number of bulls (correct digits in the correct position) and number of cows (correct digits in the wrong position)
    The game continues until the player guesses all digits correctly.
    """
    guessed_correctly = False
    secret_num = generate_secret_digit()
    number_of_guesses = 1
    start_time = time.time()

    #print("secret_num: ", secret_num)

    while guessed_correctly == False:
        if number_of_guesses == 1:
            user_guess = input("Enter number: ")
        else:
            user_guess = input()

        print(f"{line}\n{user_guess}")

        if user_number_is_valid(user_guess) == True:

            bulls_count = 0
            for s, g in zip(secret_num, user_guess):
                if s == g:
                    bulls_count += 1
            
            cows_count = 0
            for x, num in enumerate(user_guess):
                if num != secret_num[x] and num in secret_num:
                    cows_count += 1

            bull_word = "bull" if bulls_count == 1 else "bulls"
            cow_word = "cow" if cows_count == 1 else "cows"

            if bulls_count == number_length:
                if number_of_guesses == 1:
                    print(f"Correct, you've guessed the right number \nin 1 guess!")
                else:
                    print(f"Correct, you've guessed the right number \nin {number_of_guesses} guesses!")
                
                end_time = time.time()
                elapsed_time = end_time - start_time
                guessed_correctly = True
                round_results.append({"round": round_number, "guesses": number_of_guesses, "time_taken": elapsed_time})

                print(f"Time taken: {elapsed_time:.2f} seconds\n{line}\nThat's amazing!")
            else:
                print(f"{bulls_count} {bull_word}, {cows_count} {cow_word}\n{line}")
                number_of_guesses += 1

#game()

def print_round_statistics() -> None:
    """ Prints the number of guesses and time taken for all rounds played. """
    print(f"\n{'Round':<10}{'Guesses':<10}{'Time (s)':<10}")
    print("-" * 30)
    
    for record in round_results:
        round_num = record["round"]
        guesses = record["guesses"]
        time_taken = record["time_taken"]
        print(f"{round_num:<10}{guesses:<10}{time_taken:<10.2f}")
    print("-" * 30)

def play_again() -> None:
    """ Runs the game repeatedly until player stops; optionally prints statistics at the end. """
    repeat_game = "Yes"
    round_num = 1
    while repeat_game == "Yes":
        game(round_num)
        round_num += 1
        repeat_game = input("Do you want to play again? Yes/No: ")
    else:
        print_statistics = input("Do you want to see statistics? Yes/No: ")
        if print_statistics == "Yes":
            print_round_statistics()
            print("Thanks for playing! Goodbye!")
        else:
            print("Goodbye!")    

play_again()