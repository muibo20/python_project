import random 

data = [

{
   'name' : 'instagram' ,
   'follower_account' : 346 ,
   'description' : 'social media platform' ,
   'country' : 'united states'
},{
    'name' : 'cristiano ronaldo' ,
    'follower_account' : 215 ,
    'description' : 'footballer' ,
    'country' : 'portugal'
},{
     'name' : 'ariana grande' ,
     'follower_account' : 183 ,
     'description' :  'muscian and actress' ,
     'country' : 'united states'
},{
      'name' : 'muhammad ibrahim' ,
      'follower_account' : 345 ,
      'description': 'student' ,
      'country' : 'pakistan'
}]

def format_data (account):
  account_name = account["name"]
  account_descr = account["description"]
  account_country = account["country"]
  return(f"{account_name}, a {account_descr}, from {account_country}")


def check_answer(user_guess,a_followers,b_followers):
  if a_followers > b_followers :
   return user_guess == "a"
  else:
     return user_guess == "b"




account_b = random.choice(data)

score = 0
game_over = True
while game_over :

 account_a = account_b
 account_b = random.choice(data)

 if account_a == account_b:
  account_b = random.choice(data) 

 print(f"compare A : {format_data(account_a)}")
 print("VS")
 print(f"compare B : {format_data(account_b)}")

 guess = input("who has more followers.'a' or 'b' :")

 a_follower_count = account_a["follower_account"]
 b_follower_count = account_b["follower_account"]

 is_correct = check_answer(guess,a_follower_count,b_follower_count)
 if is_correct :
  score += 1
  print(f"you are right !.Current score is {score}")
 else:
  print(f"opps!.you have made a mistake.Final score is {score} ")
  game_over = False 