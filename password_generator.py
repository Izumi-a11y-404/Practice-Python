import random
import string

# chars = string.punctuation + string.digits + string.ascii_letters


def generate_password(choice):
  # chars = " " + string.punctuation + string.digits + string.ascii_letters
  length = int(input("Enter the length of the password: "))
  # # return random.sample(range(chars), length)
  # print(("").join(random.sample(chars, length)))
  if choice == '1':
    chars = string.digits + string.ascii_letters
    # print(f"Your password: {("").join(random.sample(chars, length))}")
    password = ''
    for _ in range(length):
      password += random.choice(chars)
    print(f"Your password: {password}")
  elif choice == '2':
    chars = string.punctuation + string.digits + string.ascii_letters
    # print(f"Your password: {("").join(random.sample(chars, length))}")
    password = ''
    for _ in range(length):
      password += random.choice(chars)
    print(f"Your password: {password}")
  elif choice == '3':
    chars = 'αβγδεζθλμνξπρστφχψω' + string.punctuation + string.digits + string.ascii_letters
    # print(f"Your password: {("").join(random.sample(chars, length))}")
    password = ''
    for _ in range(length):
      password += random.choice(chars)
    print(f"Your password: {password}")
  
  

def main():
  order = input("Do you want to generate a password? (y/n): ").lower()
  if order == 'y':
    print("How secure do you want your password to be?")
    print("1. Weak")
    print("2. Moderate")
    print("3. Strong")
    choice = input("Enter your choice: ")
    match choice:
      case '1':
        generate_password(choice)
      case '2':
        generate_password(choice)
      case '3':
        generate_password(choice)
      case _:
        print("Invalid choice!")
  else:
    exit()
  # if order == 'y':
  #   generate_password()
  # else:
  #   exit()

if __name__ == '__main__':
  main()