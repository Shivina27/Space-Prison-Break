##########################################################################################
# Author: Shivina
# Date: 14.11.2025
# Discription: A prison break game based in space escape and find out what happens next
##########################################################################################

print("Welcome! You find yourself in an alien prison alone and scared. You have 3 lives. Try and escape 👽")
input("Type 'Start' to begin: ")

lifes = 3
inventory = []

def lose_lifes():
    global lifes
    lifes -= 1
    if lifes == 0:
        print("💀 You've run out of lives. Game Over!")
        exit()
    else:
        print(f"❌ Wrong! Lives left: {lifes}")

def ask_question(prompt, options, correct_keywords, story_text, required_item=None, reward_item=None):
    global inventory
    while lifes > 0:
        print("\n" + prompt)
        print("Options:")
        for option in options:
            print(f"- {option}")
        choice = input("Your choice: ").strip().lower()

        if required_item and required_item not in inventory:
            print(f"You need the item '{required_item}' to proceed here.")
            lose_lifes()
            continue

        if any(keyword in choice for keyword in correct_keywords):
            print("✅ Correct!")
            print(story_text)
            if reward_item and reward_item not in inventory:
                inventory.append(reward_item)
                print(f"You received: {reward_item}")
            return True
        else:
            lose_lifes()

# Question 1
ask_question(
    "You wake up in a cold, unfamiliar cell. What do you inspect?",
    ["the bed 🛏️", "the toilet 🚽", "your snack box 🍬🍿", "vlorp zeep zap 👽", "give up 👿"],
    ["snack box"],
    "You open the snack box and find a note with a strange alien code. You use it to unlock a keypad.",
    reward_item="code note"
)

# Question 2
ask_question(
    "You see a guard approaching. What will you do?",
    ["sneak past him", "attack!", "go back to your cell"],
    ["sneak"],
    "YIPPIE! You snuck past the guard. But UGH—you need to enter another code.",
    required_item="code note"
)

# Question 3
ask_question(
    "You reach another keypad. What code will you enter?",
    ["daisy", "lotus", "loser", "lilly", "tulip"],
    ["lotus"],
    "YIPIIEE! You entered the correct code. Suddenly, you're teleported to a room with a glowing crystal.",
    reward_item="a good feeling"
)

# Question 4
ask_question(
    "What will you do with the crystal?",
    ["break the crystal", "leave it and go back to your cell", "touch the crystal", "banana 🍌"],
    ["touch"],
    "YOOO! You touched the crystal and discovered an escape pod!",
    reward_item="escape pod key"
)

# Question 5
ask_question(
    "Do you want to escape?",
    ["yes", "no"],
    ["yes"],
    "CONGRATSSS! You escaped the alien prison! 🥳🥳🥳",
    required_item="escape pod key",
    reward_item="freedom"
)

# Question 6
ask_question(
    "You escaped! Final question: What will you have for lunch?",
    ["poop", "paper", "pizza", "19 dollar bill"],
    ["pizza"],
    "You're probably STARVING! Enjoy your pizza 🍕🤤",
    reward_item="Pizza 🍕 🤤"
)

print("\n🎉 YIPIEEE YOU WONNN 🥳🥳🥳🥳")
print(f"Inventory collected: {inventory}")
print("GAME ENDED — CONGRATSSSSS 🎊")
