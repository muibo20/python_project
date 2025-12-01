MENU = {
    "expresso" : {
        "ingredients" : {
            "water" : 50 , 
            "coffee" : 18 ,
        } ,
        "cost" : 1.5 
    },
    "latte" : {
        "ingredients" : {
            "water" : 200,
            "milk" : 150,
            "coffee" : 24,
        },
        "cost" : 2.5
    },
    "cappuccino" : {
        "ingredients" : {
            "water" : 250,
            "milk" : 100,
            "coffee" :24,
        },
        "cost" : 3.0
    }
}
profit = 0
resources = {
    "water" : 300,
    "milk" : 200,
    "coffee" : 100,
}



def is_resource_sufficient(order_ingredients):
    for item in order_ingredients :
        if order_ingredients[item] > resources[item] :
           print(f"sorry,there is not enough {item}")
           return False 
    return True

def process_coins ():
   print("please insert coins")    
   total = int(input("how many quarters ? :")) *0.25
   total += int(input("how many dimes ? :")) *0.1
   total += int(input("how many nickles ? :")) *0.05
   total += int(input("how many pennies ? :")) *0.01
   return total


def transaction_successful(payment,price):
   if payment >= price :
      change  = round(payment - price,2)
      if change > 0:
       print(f"your change is {change}")
      global profit
      profit += price 
   else :
      print("insufficient amount")
      return False 
   
def make_coffee(order_ingredients,drink_name):
      for item in order_ingredients:
         resources[item] -= order_ingredients[item]
         print(f"heres your {drink_name}")




is_on = True
while is_on:
 choice = input("what would you like ?.'expresso','latte','cappuccino' :")
 if choice == "off":
    is_on =  False
 elif choice == "report":
    print(f"water :{resources['water']}mg")
    print(f"water :{resources['milk']}mg")
    print(f"water :{resources['coffee']}mg")
    print(f"money: ${profit}")

 else:
    drink =MENU[choice]

    if is_resource_sufficient(drink["ingredients"]):
       receivers_money = process_coins()
       if transaction_successful(receivers_money,drink["cost"]):
         print("here is your coffee !.Thankyou ")
         make_coffee(choice,drink["ingredients"])


