import random
print("welcome to a guess game where you have to guess a number")
answer = random.randint(1,100)
print(f"computer choose this number {answer}")

easy_level = 10
difficult_level = 5

def game_levels ():
 level = input("type 'y' for easy level and 'n' for difficult level")
 if level == "y":
    turns = easy_level 
    print(f"you have {turns} lives ")

 else :
    turns = difficult_level
    print(f"you have {turns} lives ")
    return turns 

def user_guess(user_number):
 
 if user_number > answer:
  print("its high")
 elif user_number <answer:
  print("its lower")
 else:
  print("you win")

turns = game_levels()

game_over = False
while not game_over:
 
 guess = int(input("guess a number"))
 user_guess(guess)

 if guess != answer:
  turns -= 1
  print("try again")
  print(f"remaining lives is equal to {turns}")
  if turns == 0:
     print(f"game over.Actual answer is {answer}")
     game_over = True


 else :
  game_over = True
  print("you win this game")

 