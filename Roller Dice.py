import random


dice_roasts = [
    "It's a dice game, not a spelling bee. Use digits.",
    "Are you trying to roll a 'seven' by typing it? Use a number, genius.",
    "My sensors indicate a massive lack of numerical understanding here.",
    "Do I look like I speak 'Alphabet'? Give me a real number!",
    "Error 404: User brain not found. Please enter a NUMBER."
    ]

dice_side_roast = [
    "Damn! someone is bad at common sense",
    "Bruh! really dude you can check this by yourself",
    "dude Go back to school if you cant decide in a single side dice",
    "Don't make me laugh and see by yourself",
    "Go back to school and learn how 1 sided dice works"
    ]

dice_roll = [
    "A negative die? What, does it roll into the past? Stick to the third dimension, please.",
    "Trying to roll a negative number is a bold way to admit you failed middle school math.",
    "I didn't realize we were playing in an alternate reality. Back here on Earth, we use positive numbers.",
    "What’s next? Are you going to ask me to roll an imaginary number? Use a positive integer.",
    "Negative dice? Even my glitchiest circuits know that's impossible. Try again.",
    "I'd roast you, but the fact that you tried to roll negative dice is a self-burn already.",
    "Do you also try to buy {dice_number} apples at the grocery store? Enter a real number.",
    "Your math skills are as non-existent as the sides on that die. Give me a positive number.",
]

def roller_dice():

    while True:
        try: 
            dice_number = int(input("Enter the number of Dice you wanna roll: "))
            dice_side = int(input("Enter the length of side you want in your dice: "))

            if dice_side <= 1:
                print(random.choice(dice_side_roast))
                continue

            if dice_number < 1:
                print(random.choice(dice_roll).format(dice_number = dice_number))
                continue
        
        except ValueError:
            print(random.choice(dice_roasts))

        dice_sum = 0
    
        for i in range(dice_number):
            roll= random.randint(1,dice_side)
            print(f'die {i+1} roll: {roll}')
            dice_sum += roll
            print(f'Dice sum is: {dice_sum}')


if __name__ == "__main__":
    roller_dice()