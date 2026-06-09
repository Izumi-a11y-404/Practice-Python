def check_palindrome(word):
  reversed_word = ""
  # for x in range(len(word)-1, -1, -1):
  #   reversed_word += word[x]
  for i in range(len(word)):
    reversed_word += word[len(word) -1 - i]
  
  if reversed_word == word:
    print(f"{word} is a Plaindrome word.")
  else:
    print(f"{word} is not a Plaindrome word.")


def main():
  word = str(input("Enter a word: ")).lower()
  check_palindrome(word)

if __name__ == '__main__':
  main()