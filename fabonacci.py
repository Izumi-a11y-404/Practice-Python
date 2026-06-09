# def generate_fabonacci(terms):
#   first_num = 0
#   second_num = 1
#   for i in range(terms):
#     third_num = first_num + second_num
#     first_num = second_num
#     second_num = third_num
#     print(first_num, end=",")


# def main():
#   while True:
#     terms = int(input("Enter the number of terms you want: "))
#     if terms < 0:
#       print("Invalid Input! Try Again...")
#       continue
#     else:
#       generate_fabonacci(terms)
#       break
    

# if __name__ == '__main__':
#   main()

# def generate_fibonacci(first_num, sequence_length):
#   fibonacci = []
#   if sequence_length > 1:
#     iterator = 1
#     fibonacci.append(first_num)
#     fibonacci.append(first_num)
#     while (iterator + 1) < sequence_length:
#       current_num = fibonacci[iterator] + fibonacci[iterator - 1]
#       fibonacci.append(current_num)
#       iterator += 1
#   else:
#     fibonacci.append(first_num)
#   print(fibonacci)

# def main():
#   first_num = int(input("Enter the first number you want to generate you fibonacci series from: "))
#   sequence_length = int(input("Enter the length of the sequence you want: "))
#   generate_fibonacci(first_num, sequence_length)

# if __name__ == '__main__':
#   main()

# def generate_fibonacci(sequence_length):
#   if (sequence_length == 0):
#     return 0
#   elif (sequence_length == 1):
#     return 1
#   else:
#     return generate_fibonacci(sequence_length - 2) + generate_fibonacci(sequence_length - 1)

# def main():
#   # print(generate_fibonacci(10))
#   for n in range(0, 10):
#     print(generate_fibonacci(n), end=", ")

# if __name__ == '__main__':
#   main()

# def generate_fibonacci(first_num, sequence_length):
#   fibonacci = []
#   fibonacci.append(first_num)
#   fibonacci.append(first_num)
#   print(fibonacci)
#   iterator = 1
#   while (iterator + 1) < sequence_length:
#     current_num = fibonacci[iterator] + fibonacci[iterator - 1]
#     fibonacci.append(current_num)
#     iterator += 1

#   print(fibonacci)

# def main():
#   # print(generate_fibonacci(10))
#   first_num = int(input("Enter starting number: "))
#   terms = int(input("Enter the no of terms: "))
#   generate_fibonacci(first_num, terms)

# if __name__ == '__main__':
#   main()

def fibonacci(count):
  i = 1
  if count == 0:
    fib = []
  elif count == 1:
    fib = [1]
  elif count == 2:
    fib = [1, 1]
  elif count > 2:
    fib = [1, 1]
    while i < count - 1:
      fib.append(fib[i] + fib[i-1])
      i += 1
  print(fib)


def main():
  terms = int(input("Enter the number of terms for your fibonacci series: "))
  fibonacci(terms)

if __name__ == '__main__':
  main()
