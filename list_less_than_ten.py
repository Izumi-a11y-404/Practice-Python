def create_new_lst(user_num, lst):
  return [num for num in lst if num < user_num]

def main():
  lst = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
  # for num in lst:
  #   if num < 5:
  #     print(num)

  # new_list = [num for num in lst if num < 5]
  # print(new_list)

  print([num for num in lst if num < 5])

  user_num = int(input("Enter a number: "))
  new_lst = create_new_lst(user_num, lst)
  print(new_lst)

if __name__ == '__main__':
  main()