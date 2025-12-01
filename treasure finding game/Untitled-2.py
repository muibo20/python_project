print("welcome to treasure world.Your mission is to find the treasure")

option_first=input('where do you want to go.Type "rigth" or "left",').lower()

if option_first == "left" :
  print("you are on a right way !")
  #continue the game 


  option_second=input('Now do you want to swim or wait.If swim then type "swim" and for wait type "wait",').lower()
  if option_second == "wait" :
    print("wow!.You are still on a right way")
  #continue the game 

    option_third=input('from which door would you like to go.you have three options "red","yellow","blue" :')
    if option_third == "yellow":
       print("you win!")
    elif option_third== "red":
       print("game over")
    elif option_third== "blue":
       print("game over")
    else:
        print("game over")

  else :
    print("game over")

else:
   print("game over")




