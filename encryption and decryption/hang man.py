alphabets = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

def caesar(original_text,shift_amount,type):
    output_text = ""
    if type == "decode" :
        shift_amount *=-1

    for letter in original_text:
     
      if letter not in alphabets :
        output_text += letter 
      else :
        shifted_position = alphabets.index(letter) + shift_amount
        shifted_position %=len(alphabets)
        output_text += alphabets[shifted_position]

    print(f"here is the result : {output_text}")


should_continue = True 
while should_continue :
 text = input("type a word which you want to encrypt or decrypt :")
 shift = int(input("type the shift number :"))
 direction = input('type "encode" for encrypt and "decode" for decypt :')

 caesar(original_text=text,shift_amount=shift,type=direction)

 restart = input("do you want to try it again ?. type 'yes' or 'no':")

 if restart == "no":
    should_continue = False 
    print("goodbye")