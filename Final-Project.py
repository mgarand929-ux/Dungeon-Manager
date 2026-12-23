#Dungeon Manager by Michael Garand 4/7/2026
#You will create a text-based dungeon game where a player can create a character, explore a dungeon, fight enemies, collect items, and save/load their progress.
class Character:
    def __init__(self, name, health, attack_power, defense):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.defense = defense

# Combat System
#attack method
    def attack(self, target):
        damage = max(0, self.attack_power - target.defense)
        target.health -= damage
        print(f"{self.name} attacks {target.name} for {damage} damage!")
        print("- - - - - - - - - - -")
#check if alive method
    def is_alive(self):
            if self.health > 0:
                return True
            else:
                return False
#Enemy Classes
class Goblin(Character):
    def __init__(self, name):
        super().__init__(name, 30, 12, 2)
class Skeleton(Character):
    def __init__(self, name):
        super().__init__(name, 25, 15, 3)

#Main Menu
def mainMenu():
    print("=====Welcome to the Dungeon Manager!======")
    print("1. View Character")
    print("2. Explore Dungeon")
    print("3. View Inventory")
    print("4. Save Game")
    print("5. Load Game")
    print("6. Exit")
    print("==========================================")

# Create Character Function        
def createCharacter():
    hero_name = input("Enter your hero's name: ")
    hero_class = input("Choose your class (Warrior, Mage, Hunter): ")
    print("===========================================")
    hero = Character(hero_name, 100, 10, 5) #base stats for all classes
    if hero_class == "Warrior":
        hero.health += 10
        hero.attack_power += 5
        hero.defense += 5
    elif hero_class == "Mage":
        hero.health -= 10
        hero.attack_power += 10
        hero.defense -= 5
    elif hero_class == "Hunter":
        hero.health -= 5
        hero.attack_power += 7
        hero.defense += 3
    return hero, hero_class


#View Character Information
def viewCharacter(hero, hero_class):
    print("------Character Information------")
    print(f"Name: {hero.name}")
    print(f"Class: {hero_class}")
    print(f"Health: {hero.health}")
    print(f"Attack: {hero.attack_power}")
    print(f"Defense: {hero.defense}")

def viewInventory():
    print("------Inventory------")
    for item in Inventory:
        print(f"- {item}")

#Create the random events last!
random_events = [
    "You encounter a wild goblin! Fight or flee?",
    "You encounter a skeleton! Fight or flee?",
    "You find a hidden treasure chest! Open it or leave it?",
    "You stumble upon a empty room."
]

def useItem(item):
    if "Potion" in item:
        hero.health += 20
        print("You used a Potion and gained 20 health!")
        Inventory.remove("Potion(+20 health)")
    elif "Shield" in item:
        hero.defense += 5
        print("You equipped a Shield and gained 5 defense!")
        Inventory.remove("Shield(+5 defense)")
    elif "Elven Sword" in item:
        hero.attack_power += 15
        print("You equipped an Elven Sword and gained 15 attack power!")
        Inventory.remove("Elven Sword(+15 attack)")
    elif "Sword" in item:
        hero.attack_power += 5
        print("You equipped a Sword and gained 5 attack power!")
        Inventory.remove("Sword(+5 attack)")

def exploreDungeon(hero):
    import random
    event = random.choice(random_events)
    enemy = random.choice([Goblin("Goblin"), Skeleton("Skeleton")]) #randomly choose an enemy
    print(event)
    print("------------------------")
    if event == "You encounter a wild goblin! Fight or flee?" or event == "You encounter a skeleton! Fight or flee?":
        choice = input("Enter your choice (fight/flee): ")
    elif event == "You find a hidden treasure chest! Open it or leave it?":
        choice = input("Enter your choice (open/leave): ")  
    elif event == "You stumble upon a empty room.":
        choice = input("Enter (leave): ")
    print("------------------------")
    if choice == "fight":#combat system here
        print("You engage in combat!")
        while hero.is_alive() and enemy.is_alive():
            hero.attack(enemy)
            if enemy.is_alive():
                enemy.attack(hero)
        if not hero.is_alive():
            print(f"{hero.name} has died. Game Over")
        elif not enemy.is_alive():
            print(f"You defeated the {enemy.name}!")
    elif choice == "flee":
        print("You successfully flee from the enemy!")
    elif choice == "open":
        random_event = random.choice(["You open the treasure chest and find cobwebs!", "You open the treasure chest and find a powerful item!", "You open the treasure chest and find a shield!", "You open the treasure chest and find a potion!"])
        print(random_event)
        if "powerful item" in random_event:
            Inventory.append("Elven Sword(+15 attack)")
        elif "shield" in random_event:
            Inventory.append("Shield(+5 defense)")
        elif "potion" in random_event:
            Inventory.append("Potion(+20 health)")
    elif choice == "leave":
        print("You decide to leave the chest alone.")

def saveGame(hero, hero_class,Inventory):
    with open("C:\\Users\\Michael Garand\\Final-Project-Save.txt", "a") as save_file:
        save_file.write(f"{hero.name},{hero_class},{hero.health},{hero.attack_power},{hero.defense}\n")
        for item in Inventory:
            save_file.write(f"{item}\n")
        save_file.write("-------------\n") #separator for different saves

def loadGame():
    with open("C:\\Users\\Michael Garand\\Final-Project-Save.txt", "r") as save_file:
        print("------------------------")
        for line in save_file:
            if "," in line:
                print(line.strip().split(",")[0])
        save_file.seek(0) #reset file pointer to beginning of file
        loadChar = input("What character do you want to load?: ")
        lines = save_file.readlines()
        for line in lines: #search for character match in save file
            if line.startswith(loadChar):
                hero_data = line.strip().split(",")#split character data into components
                hero_name, hero_class, hero_health, hero_attack, hero_defense = hero_data
                hero = Character(hero_name, int(hero_health), int(hero_attack), int(hero_defense))
                break
        else:
            print("Character not found.")
            return None, None, None
        Inventory = []
        startCollecting = False
        for line in lines:
            line = line.strip()
            if line.startswith(loadChar + ","):
                startCollecting = True
                continue #skip character data line
            if startCollecting:
                if line == "-------------": #stop collecting when we reach the separator
                    break
                Inventory.append(line) #add item to inventory list
    return hero, hero_class, Inventory

# program start

hero, hero_class = createCharacter()
Inventory = ["Potion(+20 health)", "Sword(+5 attack)", "Shield(+5 defense)"]
while True: #infinite loop for main menu
    mainMenu()
    choice = input("Enter your choice: ")
    if choice == "1": #view chcaracter information
        viewCharacter(hero, hero_class)
    elif choice == "2": #explore dungeon
        print("Exploring the dungeon...")
        exploreDungeon(hero)
    elif choice == "3": #view inventory
        print("Viewing inventory...")
        viewInventory()
        itemSelect = input("Use Item or 'back': ")
        if itemSelect == "back":
            continue
        matched_item = None #search for item match in inventory
        for item in Inventory:
            if itemSelect in item: #allows for partial matches like "Potion" instead of "Potion(+20 health)"
                matched_item = item
                break
        if matched_item:
            useItem(matched_item)
    elif choice == "4": #save game
        print("Saving game...")
        saveGame(hero, hero_class, Inventory)
    elif choice == "5": #load game
        print("Loading game...")
        hero, hero_class, Inventory = loadGame()
    elif choice == "6":
        print("Thanks for playing!")
        break
