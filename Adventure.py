import random

fun = [
    "That's a wall. You're not a ghost, and this isn't Platform 9¾.",
"Ouch. The wall remains undefeated. You? Not so much.",
"You just walked face-first into a wall. I heard the 'thud' from here.",
"If your goal was to inspect the wallpaper from one inch away, mission accomplished.",
"Congratulations! You’ve discovered... a solid surface. Try a door next time?",
"Is your GPS broken, or just your brain?",
"I’d call you an explorer, but explorers usually find things other than drywall.",
"You’re really committed to this 'walking in a straight line' thing, aren't you?",
"Maybe if you walk into it hard enough, a secret passage will open. (Narrator: It won't.)",
"Error 404: Door not found. Logic not found either.",
"Watching you try to navigate is my new favorite comedy special.",
"I've seen roombas with better pathfinding than you.",
"The wall is laughing at you. I am too."
]

rooms = {
    'kitchen' : {
        'description' : 'A room with weird smell feels like some kind of old food. ' ,
        'north' : 'garden' ,
        'south' : 'hallway',
        'item' : 'key'
    },

    'hallway' : { 
        'description' : 'a big room with some furniture centered with all other rooms attached.' , 
        'north' : 'kitchen' , 
        'west' : 'bedroom'
    },

    'bedroom' :{
        'description' : 'a family room to sleep and other things',
        'east' : 'hallway',
    },
    
    'garden': {
        'description' : 'a beautiful place with lots of flowers and chirping birds and animals',
        'south' : 'kitchen'
    }
}

current_location = 'bedroom'

inventory = []

while True: 
    print(f'your current location is {current_location.upper()}')
    print (rooms[current_location]['description'])

    available_moves = []
    

    
    
    if 'item' in rooms[current_location]:
        found_item = rooms[current_location]['item']
        print(f'you found {found_item.upper()} and you put that in your pocket! XD')
        inventory.append(found_item)
        del rooms[current_location]['item']

    for key in rooms[current_location]:
        

        if key != 'description':
            available_moves.append(key.upper())
            choices = '/'.join(available_moves)

    move = input(f'\n enter the direction ({choices}) you wanna move: ').lower()
    if move in ['quit', 'exit']:
        print ("Thanks for playing! Play Again XD")
        break
    if current_location == 'kitchen' and move == 'south' and 'key' not in inventory:
        print("Stop! you cant open the door please find the door to exit")
        continue
    if move in rooms[current_location]:
        current_location = rooms[current_location][move]
        print(f"\n You enter {[current_location]} \n")
    else:
        print(random.choice(fun))
    
    if current_location == 'garden' and 'key' in inventory:
        print("CONGRATULATIONS! You made it to the garden with your key.")
        print("You win the game!")
        break