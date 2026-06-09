def get_divisor(num):
  divisors = []
  # for x in range(1, num + 1):
  #   if num % x == 0:
  #     divisors.append(x)
  #   else:
  #     continue
  # return divisors
  x = 1
  while x <= num:
    if num % x == 0:
      divisors.append(x)
    x += 1
  if len(divisors) == 2:
    print(f"{num} is a prime number.")
    return divisors
  else:
    return divisors

def main():
  num = int(input("Enter a number: "))
  list_of_divisors = get_divisor(num)
  print(list_of_divisors)

if __name__ == '__main__':
  main()