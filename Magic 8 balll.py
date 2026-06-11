import random 

responses = [
    "It is certain", 
    "Without a doubt", 
    "Signs point to yes", 
    "Outlook good", 
    "Yes, definitely",
    "Reply hazy, try again", 
    "Ask again later", 
    "Better not tell you now", 
    "Cannot predict now", 
    "Concentrate and ask again",
    "Don't count on it", 
    "My sources say no", 
    "Outlook not so good", 
    "Very doubtful", 
    "My internal sensors say meh",
    "Error 404: Answer not found", 
    "In your dreams", 
    "Google is your friend here", 
    "The universe says... maybe?", 
    "I'm too tired to calculate that"
    ]

indecisive_roasts = [
    "Error: User backbone not found. Flipping a coin... I chose {choice}.",
    "I've seen dial-up internet make decisions faster than you. Let's go with {choice}.",
    "Indecisiveness is a plague. I've decided {choice} because I don't have all day.",
    "Is 'maybe' your answer to everything? Fine, I'll go with {choice} so you don't have to strain your brain."
    ]


def _8ball():

    print("\n Welcome to 8 ball XD \n")

    question = input("Ask your Questions to The Universe: ")
    reply = random.choice(responses)
    print("Your Questions: ", question)
    print("Universe reply: ", reply)


if __name__ =='__main__':
    while True:
        _8ball()
        start_again = input("Reply with 'yes/y' or 'No/n' to start again: ").lower()
        if start_again == "maybe":
            start_again = random.choice(["yes", "no"])
            good_words = random.choice(indecisive_roasts).format(choice = start_again)
            print(good_words)

        if start_again in ["yes" ,"y"]:
            continue

        elif start_again in ["no" , "n"]:
            print("Thanks For Playing XD ")
            break

        else:
            print("Please put 'Yes','Y','No','n' ! \n Thanks you XD")
            break