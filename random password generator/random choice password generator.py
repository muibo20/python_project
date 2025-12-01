import random
letters = ['a','b','c','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers = ['1','2','3','4','5','6','7','8','9','0']
symbols = ['!','@','#','$','%','^','&','*','()']
password_list = []
for letter in range(5):   
    password = random.choice(letters)
    password_list.append(password)
for number in range(5):   
    password_number = random.choice(numbers)
    password_list.append(password_number)
for symbol in range(5):   
    password_symbol = random.choice(symbols)
    password_list.append(password_symbol)
random.shuffle(password_list)
password=""
for char in password_list:
    password += char

print(password)