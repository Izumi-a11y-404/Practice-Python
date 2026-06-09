# def create_word_lst(original_word):
#   word_lst = original_word.strip().split(" ")
#   return word_lst
    

# def reversed_word(word_lst):
#   reversed_word = []
#   for i in range(len(word_lst) - 1, -1, -1):
#     reversed_word.append(word_lst[i])

#   print(" ".join(reversed_word))

#   # reversed_sentence = ""
#   # for word in reversed_word:
#   #   reversed_sentence += word
#   # print(reversed_sentence)


# def main():
#   original_word = input("Enter a sentence: ")
#   word_lst = create_word_lst(original_word)
#   reversed_word(word_lst)

# if __name__ == '__main__':
#   main()

# def create_word_lst(original_word):
#   word_lst = []
#   for i in range(len(original_word)):
#     if i == 0:
#       first_pos = i
#     elif original_word[i] == ' ':
#       first_pos = i + 1
#     else:
#       continue
#     for j in range(first_pos, len(original_word)):
#       if j == len(original_word) - 1:
#         second_pos = j
#         word_lst.append(original_word[first_pos : second_pos+1])
#         break
#       elif original_word[j] == ' ':
#         second_pos = j
#         word_lst.append(original_word[first_pos : second_pos])
#         break
#   return word_lst
  
# def reverse_word(new_word_lst):
#   reversed_sentence = ""
#   for i in range(len(new_word_lst)-1, -1, -1):
#     reversed_sentence = reversed_sentence + " " + new_word_lst[i]
#   return reversed_sentence.strip()

# def main():
#   original_word = input("Enter a sentence: ")
#   new_word_lst = create_word_lst(original_word)
#   print(reverse_word(new_word_lst))

# if __name__ == '__main__':
#   main()

def reverse_word(original_word):
  return (" ").join(original_word.split(" ")[::-1])

def main():
  original_word = input("Enter a sentence: ")
  reversed_word = reverse_word(original_word)
  print(reversed_word)

if __name__ == '__main__':
  main()