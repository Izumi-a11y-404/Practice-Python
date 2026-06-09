import random

def generate_ends(lst):
  # new_lst = [element for element in lst if lst.index(element) == 0 or lst.index(element) == (len(lst)-1)]
  # # for element in lst:
  # #   if lst.index(element) == 0 or lst.index(element) == (len(lst)-1):
  # #     new_lst.append(element)
  # print(new_lst)

  # new_lst = [lst[0], lst[-1]]
  # print(new_lst)

  new_lst = []

  for num in lst:
    if num == lst[0] or num == lst[-1]:
      new_lst.append(num)
  print(new_lst)

def main():
  lst = random.sample(range(1, 50), 5)
  print(lst)
  generate_ends(lst)

if __name__ == '__main__':
  main()