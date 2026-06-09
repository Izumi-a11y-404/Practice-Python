import random

# def play_player(name1, name2):
#   is_running = True
#   while is_running:
#     player1 = input("Enter your choice P1 (rock/paper/scissors): ").title()
#     player2 = input("Enter your choice P2 (rock/paper/scissors): ").title()
#     if player1 == player2:
#       print(f"It's a tie.")
#     elif player1 == 'rock' and player2 == 'scissor':
#       print(f"{name1} wins!")
#     elif player1 == 'paper' and player2 == 'rock':
#       print(f"{name1} wins!")
#     elif player1 == 'scissor' and player2 == 'paper':
#       print(f"{name1} wins!")
#     else:
#       print(f"{name2} wins")
    
#     again = input("Do you want to play again?(y/n): ")
#     if again != 'y':
#       is_running = False
#     else:
#       continue

# def play_computer(options, name):
#   is_running = True
#   while is_running:
#     computer = random.choice(options)
#     player = input("Enter your choice(rock/paper/scissors): ").title()
#     if player == computer:
#       print(f"It's a tie.")
#     elif player == 'rock' and computer == 'scissor':
#       print(f"{name} wins!")
#     elif player == 'paper' and computer == 'rock':
#       print(f"{name} wins!")
#     elif player == 'scissor' and computer == 'paper':
#       print(f"{name} wins!")
#     else:
#       print(f"{name} wins")
    
#     again = input("Do you want to play again?(y/n): ")
#     if again != 'y':
#       is_running = False
#     else:
#       continue
  

# def main():
#   options = ['Rock', 'Paper', 'Scissor']
#   print(f"Who do you want to play with-")
#   print("1. Computer")
#   print("2. 2-Player")
#   choice = input("Enter your choice: ")
#   if choice == '1':
#     name = input("Enter your name: ")
#     play_computer(options,name)
#   elif choice == '2':
#     name1 = input("Enter Player1 name: ")
#     name2 = input("Enter Player2 name: ")
#     play_player(name1, name2)
#   else:
#     print("Invalid choice!")
  
# if __name__ == '__main__':
#   main()
