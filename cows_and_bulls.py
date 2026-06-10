import random

def generate_number():
  return random.randint(1000, 9999)

def check_guess(user_guess, guess_number):
  cows = 0
  bulls = 0
  secret_used = []
  guess_used = []
  for i in range(len(user_guess)):
    if user_guess[i] == guess_number[i]:
      cows += 1
      secret_used.append(i)
      guess_used.append(i)
  # print(secret_used)
  # print(guess_used)
  # print(cows)
  for i in range(len(user_guess)):
    if i in guess_used:
      continue
    
    for j in range(len(guess_number)):
      if j in secret_used:
        continue
      if user_guess[i] == guess_number[j]:
        bulls += 1
        secret_used.append(i)
        break
  print(f"Cows: {cows}")
  print(f"Bulls: {bulls}")

def main():
  # guess_number = str(generate_number())
  guess_number = str(2279)
  print(guess_number)
  is_running = True
  while is_running:
    user_guess = input("Enter your guess: ").strip()
    result = check_guess(user_guess, guess_number)


if __name__ == '__main__':
  main()