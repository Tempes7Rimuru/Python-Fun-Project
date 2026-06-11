import random

entry_roasts = [
    "I said a number. Are you illiterate?",
    "Letters aren't numbers. Welcome to first grade.",
    "My processor is slowing down just watching you fail this."
]
win_roasts = [
    "Finally! Even a snail would have crossed the finish line by now.",
    "Correct. I'd give you a trophy, but I don't reward basic competency.",
    "About time. My CPU almost died of boredom waiting for you.",
    "You got it. Don't let the rush of dopamine trick you into thinking you're smart.",
    "Wow, you actually did it. Only took {attempts} tries. My grandma is faster.",
    "Is that a celebration? It's a 1 in 100 chance, calm down."
]
annoyed_roasts = [
    "Honestly, a goldfish could have guessed it by now.",
    "Are you just picking numbers at random? Oh wait...",
    "My battery is literally dying waiting for you to get this right."
]
Too_High =[
    "Too high. Are you trying to guess the number or the altitude of an airplane?",
    "Lower. Your guess is higher than my electric bill after running this game.",
    "Way too high. Just like your ego, apparently.",
    "Too high. If you go any higher, we’re going to need a telescope to find the answer."
]
Too_Low = [
    "Too low. Even my standards for you weren't that bottom-tier.",
    "Higher. You’re guessing numbers like you’re digging for buried treasure.",
    "Too low. Are you afraid of big numbers, or just allergic to being right?",
    "Higher. That guess was so low it’s practically underground."
    ]


def guess_my_number():

    computer_guess = random.randint(1,100)
    attempts = 0
    while True:
        try:
            user_guess = int(input("Guess a number between 1 to 100 = "))
            attempts +=1
            if user_guess == computer_guess:
                win_message = random.choice(win_roasts)
                final_win_message = win_message.format(attempts = attempts)
                print(f"Finally after {attempts} attempts you passed...\n")
                print(final_win_message)
                break

            elif user_guess > computer_guess:
                print(f"Too High. {random.choice(Too_High)}\n")

            elif user_guess < computer_guess:
                print(f"too low. {random.choice (Too_Low)}\n")

            if attempts >10:
                print(random.choice(annoyed_roasts))


        except ValueError:
            print(random.choice(entry_roasts))


if __name__ == "__main__":
    guess_my_number()