import names

boyNames = names.boyNames(3, 7)
girlNames = names.girlNames(3, 7)

player = {
    "name": "",
    "captured": []
}

# ghosts 


def setup(player):
    startingMonsters = ["abc", "bcd", "cde"]

    print("   Welcome traveler.")
    print("Please enter your name.")
    print("    Max 7 letters.")
    while True:
        tempVariable = input("[]> ")
        if len(tempVariable) < 1:
            print("Please type something.")
        elif len(tempVariable) < 3:
            print("More than 3 letters please")
        elif len(tempVariable) > 7:
            print("Less than 7 letters please.")
        else:
            break

    if tempVariable.lower() in boyNames:
        boyNames.remove(tempVariable.lower())
    elif tempVariable.lower() in girlNames:
        girlNames.remove(tempVariable)

    print(f"{tempVariable.lower().title()}. I like it.")
    player['name'] = tempVariable.lower()

    startingMonsters = ["abc", "bcd", "cde"]

    print("Please pick your first monster.")
    for monster in startingMonsters:
        print(f"{startingMonsters.index(monster) + 1}·  {monster.lower().title()}")
    indexes = []
    for monster in startingMonsters:
        indexes.append(f"{startingMonsters.index(monster) + 1}")
    print(indexes)
    while True:
        tempVariable = input("[]> ")
        print(tempVariable)
        if tempVariable.lower() not in startingMonsters and tempVariable not in indexes:
            print("Please input something on the list.")
            print(" (This can be the number or name)")
        else:
            if tempVariable.isdigit():
                tempVariable = int(tempVariable)
                tempVariable -= 1
                player['captured'].append(startingMonsters[tempVariable])
            else:
                player['captured'].append(tempVariable.lower())
            break

    print("Great, now please pick a name for it.")
    print("        (still 7 letters max)")
    while True:
        tempVariable = input("[]> ")
        if len(tempVariable) < 1:
            print("Please type something.")
        elif len(tempVariable) < 3:
            print("More than 3 letters please")
        elif len(tempVariable) > 7:
            print("Less than 7 letters please.")
        else:
            break
    print(f"{tempVariable.lower().title()}. I like it.")

    monsterStats = {
        "type": player['captured'][0],
        "name": tempVariable.lower(),
        "exp":0
    }

    tempVariable = player['captured'][0]

    player['captured'] = {}
    player['captured'][tempVariable] = monsterStats

    print(player)
    player['captured'].append(monsterStats)
    print(player['captured']['abc'])

setup(player)