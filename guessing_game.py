import random as rd

# def check_guess(user_guess, number, guesses):
#   if user_guess < number:
#     print("Too low. Try higher.")
#     guesses += 1
#     return guesses, True
#   elif user_guess > number:
#     print("Too high. Try lower.")
#     guesses += 1
#     return guesses, True
#   else:
#     print("Correct guess.")
#     guesses += 1
#     return guesses, False

# def main():
#   number = rd.randint(1, 100)
#   guesses = 0
#   score = 0
#   is_running = True
#   while is_running:
#     user_guess = int(input("Enter your guess between 1 and 100: "))
#     guesses, is_running = check_guess(user_guess, number, guesses)
#   print(guesses)

# if __name__ == '__main__':
#   main()


# def check_guess(user_guess, number):
#   if user_guess < number:
#     print("Too low. Try again.")
#   elif user_guess > number:
#     print("Too high. Try again.")
#   else:
#     print("Correct Guess.")
#     print(f"The correct number was {number}")

# def main():
#   number = rd.randint(1, 100)
#   guesses = 0
#   is_running = True
#   while is_running:
#     user_guess = int(input("Enter your guess between 1 and 100: (type 'exit' to quite)"))
#     guesses += 1
#     check_guess(user_guess, number)
#   print(f"It took you {guesses} guesses.")

# if __name__ == '__main__':
#   main()

def check_num(guessed_num, original_num):
  if guessed_num < original_num:
    print("Too Low, Try Again!")
    return True
  elif guessed_num > original_num:
    print("Too High, Try Again!")
    return True
  elif guessed_num == original_num:
    print("You've got the correct guess!")
    print(f"The correct number was: {original_num}")
    return False
  else:
    print("Invalid Input!")
    return True

def main():
  while True:
    original_num = rd.randint(1, 100)
    guesses = 0
    is_playing = True
    guessed_num = input("Enter a number between 1 and 100 ('exit' to leave): ")
    if guessed_num == 'exit':
      break
    guessed_num = int(guessed_num)
    while is_playing:
      is_playing = check_num(guessed_num, original_num)
      guesses += 1
      if not is_playing:
        break
      guessed_num = int(input("Enter another number: "))

    if guesses > 0:
      print(f"It took you {guesses} guesses.")
      print("********************************")


if __name__ == '__main__':
  main()