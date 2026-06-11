import random
import string

roasts = [
        "A number, genius. Not a word.",
        "Is it really that hard to find the digits on your keyboard?",
        "My circuits are crying. TYPE. A. NUMBER.",
        "Was that even English? Try a number this time."
    ]
negative_number = [
    "A negative length? What, do you want me to delete your existing passwords too?",
    "I didn't realize you wanted a password for your imaginary friend. Use a real number.",
    "{password_length} characters? That’s about as much security as you deserve, honestly.",
    "My circuits are hurt. How do I generate a password that doesn't exist? Try again."
]
low_length = [
    "A {password_length} character password? I’ve seen smarter choices made by a brick.",
    "Wow, {password_length} characters. Even a toddler could guess that in one try.",
    "Sure, let's go with that. I'm sure '123' is a massive upgrade for you.",
    "You want a password this short? You might as well just leave your front door open and put a 'Welcome' sign for hackers."
]

def pass_gen():

    while True:
        while True:
            try :   
                password_length =int(input("Enter the length of your Password: "))
                if password_length <= 0:
                    print(random.choice(negative_number).format(password_length = password_length))
                    continue
                
                if password_length < 8:
                    print(random.choice(low_length).format(password_length = password_length))
                    break  

                else:
                    break

                
            except ValueError:
                print(random.choice(roasts))

        password = []

        pool = string.ascii_letters + string.digits + string.punctuation

        for i in range(password_length):
            pick = random.choice(pool)
            password.append(pick)

        your_password = "".join(password)
        print("Your Password is: ",your_password)


        new_pass_creation = input("Do you wanna recreate your password, answer with  'yes','y','no','n': ").lower()

        if new_pass_creation not in ["yes","y"]:
            print("Thanks for using this stupid Bot")
            break



if __name__ == "__main__": 
    pass_gen()
