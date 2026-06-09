import datetime 

# def return_date(name, age, bday):
#   year = datetime.datetime.today().year
#   if bday == 'y':
#     year = year - 1
#   celebration_year = int((year + (100-age)))
#   # print(f"{name}, You will turn 100 years old in the year {year}")
#   print(name+", You will turn 100 years old in the year " + str(celebration_year))

# def main():
#   name = input("Enter you name: ")
#   age = int(input("Enter your age: "))
#   bday = input("Did you had your birthday this year?(y/n): ")
#   return_date(name, age, bday)
#   num = int(input("Enter how many copies do you want: "))
#   for i in range(num):
#     return_date(name, age, bday)

# if __name__ == '__main__':
#   main()

def return_100th_year(age, bday):
  year = datetime.datetime.today().year
  if bday == 'y':
    year -= 1
  return year

def main():
  name = str(input("Enter your name: "))
  age = int(input("Enter your age: "))
  bday = input("Did you had your birthday this year? (y/n): ")
  celebration_year = return_100th_year(age, bday)
  copy = int(input("Enter the number of copies you wan (y/n): "))
  for _ in range(copy):
    print(f"{name}, you will be 100 years old in the year, {celebration_year}!")

if __name__ == '__main__':
  main()