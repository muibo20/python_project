import random 
print("welcome to rock scissor game !")
user_choice = int(input("what do you choose.type 0 for rock,1 for scissor,2 for page"))

computer_choice = random.randint(0,2)
print(f"computer choice is :{computer_choice}")
if user_choice>=3 or user_choice<0 :
    print("you typed an invalid number")
elif user_choice ==0 and computer_choice ==2 :
    print("you loose !")
elif user_choice < computer_choice :
    print("you win")
elif user_choice == 2 and computer_choice ==0 :
    print("you win ")
elif user_choice > computer_choice :
    print("you loose !")
elif user_choice == computer_choice :
    print("draw")
else :
    print("there is some type of error")