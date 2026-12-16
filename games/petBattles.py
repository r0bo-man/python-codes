import random
import time

defaultPetStats = {
    "name" : "",
    "animal" : "",
    "colour" : "",
    "level" : 1,
    "xp" : 0,
    "xpGoal" : 100,
    "gamesPlayed" : 0,
    "wins" : 0,
    "losses" : 0
}
generalStats = {
    "userName" : "",
    "gamesPlayed" : 0,
    "wins" : 0,
    "losses" : 0,
    "numberOfPets" : 0,
    "level" : 1,
    "xp" : 0,
    "xpGoal" : 0
}
tabings = {
    "petBattle-petName>petLevel" : "\t",
    "petBattle-petLevel>petAnimal" : "\t",
    "petBattle-petAnimal>petColour" : "\t\t"
}
petStats = []
animals = ["pig", "dog", "cat", "cow", "lizard", "goat", "bird", "capybarra", "platypus"]
colours = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
petsUnlocked = []
animalsUnlocked = []
coloursUnlocked = []

petStats.append(defaultPetStats)

class battle:
    def __init__(self, generalStats, petStats, tabings):
        self.generalStats = generalStats
        self.petStats = petStats
        self.tabings = tabings
    
    def start():
        print("What pet would you like to use?")
        for i in range(len(animalsUnlocked)):
            if len(animalsUnlocked[i]) > 3:
                tabings["petBattle-petAnimal>petColour"] = "\t"
                if len(animalsUnlocked[i]) > 7:
                    tabings["petBattle-petAnimal>petColour"] = "\t\t"
        for i in range(len(coloursUnlocked)):
            if len(coloursUnlocked[i]) > 3:
                tabings["petBattle-petLevel>petAnimal"] = "\t\t"
        for i in range(len(petStats)):
            if len(petStats[i]["name"]) > 3:
                tabings["petBattle-petName>petLevel"] = "\t\t"
            
        print(f"Index\tPet Name{tabings['petBattle-petName>petLevel']}Pet Level\tAnimal{tabings['petBattle-petAnimal>petColour']}Colour")
        for i in range(len(petsUnlocked)):
            print(f"{i+1}.\t{petStats[i]['name']}{tabings['petBattle-petName>petLevel']}\t{petStats[i]['level']}\t\t{petStats[i]['animal']}{tabings['petBattle-petAnimal>petColour']}{petStats[i]['colour']}")


def get_pet(generalStats, petStats, defaultPetStats, animals, colours, petsUnlocked):
    print()
    petStats.append(defaultPetStats)
    while True:
        if len(petStats) == 1:
            print("What do you want your starter pet to be? (this will not affect gameplay)")
        else:
            print("What do you want your new pet to be (this will not affect gameplay)")
        print("Pig, Dog, Cat, Cow, Lizard, Goat, Bird, Capybarra, Platypus")
        temp = input("> ")
        while temp.strip().lower() not in animals:
            print("Please choose an animal from the list")
            temp = input("> ")
        petStats[len(petStats)-1]["animal"] = temp.strip().lower().title()
        print()
        print("What do you want the colour to be? (this will not affect gameplay)")
        print("Red, Orange, Yellow, Green, Blue, Indigo, Violet")
        temp = input("> ")
        while temp.strip().lower() not in colours:
            print("Please choose a colour from the list")
            temp = input()
        if f'{petStats[len(petStats)-1]["animal"]} {petStats[len(petStats)-1]["colour"]}' in petsUnlocked:
            print("Pet already gotten, please try something different")
            print('Type "help" to know what ones you have, otherwise, type anything else')
            temp = input("> ")
            if temp.strip().lower() == "help":
                for i in range(len(petsUnlocked)):
                    print(f"{i}. {petsUnlocked[i].strip().lower().title()}")
        else:
            break
    petStats[len(petStats)-1]["colour"] = temp.strip().lower().title()
    print()
    print("What do you want to name your pet?")
    print("Up to 6 letters")
    temp = input("> ")
    while True:
        if len(temp) <= 0:
            print("Please choose a name that has more than 1 letter")
        elif len(temp) > 6:
            print("Please choose a name up to 6 letters")
        else:
            break
        temp = input("> ")
    petStats[len(petStats)-1]["name"] = temp.strip().lower().title()
    petsUnlocked.append(f'{petStats[len(petStats)-1]["animal"]} {petStats[len(petStats)-1]["colour"]}')
    generalStats["numberOfPets"] += 1
    battle.start()

def start(generalStats, petStats):
    print("What would you like your username to be?")
    temp = input("> ")
    temp = f"{temp}#{random.randint(0, 9)}{random.randint(0, 9)}{random.randint(0, 9)}{random.randint(0, 9)}"
    generalStats["userName"] = temp
    get_pet(generalStats, petStats, defaultPetStats, animals, colours, petsUnlocked)

start(generalStats, petStats)