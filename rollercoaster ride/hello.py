print("welcome to the roalercoster ride ")
heigth=int(input("whats your heigth"))
if heigth>= 120:
  print("you could take a ride")

else:
  print("you couldnt be able to take a ride")

age=int(input("whats your age"))
if age<12:
  bill=5
  print("child tickets are 5 dollars")

elif age>=18:
  bill=12
  print("youth tickets are 12 dollars")

else :
  bill=7
  print("adult tickets are 7 dollars")

photos=input("do you want photos.type y for yes and type n for no ")

if photos=="y":
  
  bill += 3
  print(f"your final bill is {bill} ")



