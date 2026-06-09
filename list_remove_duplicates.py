def remove_duplicates(lst):
  new_lst = []
  for item in lst:
    if item not in new_lst:
      new_lst.append(item)
    else:
      continue
  return new_lst

def use_set(lst):
  return list(set(lst))


def main():
  lst = [1, 3, 3, 5, 4, 2, 7, 2]
  # new_lst = []
  # for items in lst:
  #   if items in new_lst:
  #     continue
  #   else:
  #     new_lst.append(items)
  # print(new_lst)

  # Using for loop
  new_lst = remove_duplicates(lst)
  print(new_lst)

  # Using Sets
  new_lst = use_set(lst)
  print(new_lst)

if __name__ == '__main__':
  main()