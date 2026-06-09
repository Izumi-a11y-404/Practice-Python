# def main():
#   a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
#   b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

#   common_elements = []

#   for x in a:
#     for y in b:
#       if y == x:
#         if x in common_elements:
#           continue
#         else: 
#           common_elements.append(x)
#   print(common_elements)


# if __name__ == '__main__':
#   main()

import random

def main():
  lst1 = [random.randint(10, 50) for _ in range(10)]
  lst2 = [random.randint(10, 50) for _ in range(13)]
  print(lst1)
  print(lst2)
  
  # common_elements = list(set([e1 for e1 in lst1 for e2 in lst2 if e1 == e2]))
  common_elements = list(set([item for item in lst1 if item in lst2]))
  # common_elements = []
  
  print(common_elements)

  # for e1 in lst1:
  #   for e2 in lst2:
  #     if e1 == e2:
  #       if e1 in common_elements:
  #         continue
  #       else:
  #         common_elements.append(e1)
  # print(common_elements)


if __name__ == '__main__':
  main()