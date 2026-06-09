# def check_num(num):
#   if num % 4 == 0:
#     print(f"{num} is a Multiple of 4.")
#   elif num % 2 == 0:
#     print(f"{num} is an Even number.")
#   else:
#     print(f"{num} is an Odd number.")

# def main():
#   num = int(input("Enter a number: "))
#   check_num(num)

# if __name__ == '__main__':
#   main()

def check_num(num, check):
  if num % check == 0:
    print(f"{num} can be divided evenly by {check}")
    print(f"Remainder: {num % check}, Quotient: {num / check}")
  else:
    print(f"{num} cannot be divided evenly by {check}")
    print(f"Remainder: {num % check}, Quotient: {num / check}")


def main():
  num = int(input("Enter a number to be divided: "))
  check = int(input(f"Enter a number to divide with {num}: "))
  check_num(num, check)

if __name__ == '__main__':
  main()