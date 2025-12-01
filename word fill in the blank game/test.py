import random 
word_list = ["apple","banana","coconut"]
chosen_word = random.choice(word_list)
print(chosen_word)

word_length = len(chosen_word)
print(word_length)

placeholder = ""
for positions in range(0,word_length):
    placeholder += "_"
print(placeholder)

lives = 6
game_over = False 
guess_letters = []

while not game_over:
 guess=input("guess a letter")
 display = ""
 guess_letters.append(guess)
 for letter in chosen_word:
    if letter in guess_letters:
     display += letter

    else:
       display +="_"

 print(display)


 if guess not in chosen_word:
   lives -=1
   if lives == 0:
     game_over = True 
     print("you loose")


 if "_" not in display:
   game_over = True 
   print("you win")