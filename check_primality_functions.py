# def check_prime(num):
#   divisors = []
#   for x in range(2, num+1):
#     if num % x == 0:
#       divisors.append(x)
#   if len(divisors) > 1:
#     print(divisors)
#     print(f"{num} is not a prime number.")
#   else:
#     print(divisors)
#     print(f"{num} is a prime number.")

# def main():
#   num = int(input("Enter a number: "))
#   check_prime(num)
#   # check_prime(int(input("Enter a number: ")))

# if __name__ == '__main__':
#   main()

def check_prime(num):
  count = 0
  for x in range(1, num+1):
    if num % x == 0:
      count += 1
    else:
      continue
  if count != 2:
    # print(count)
    print(f"{num} is a not prime number.")
  else:
    # print(count)
    print(f"{num} is a prime number")
  

def main():
  check_prime(int(input("Enter a number: ")))

if __name__ == '__main__':
  main()