import random
import time
import toolkit as tk

monsterStats = {
    "goblin": {"health": 30, "attack": 5},
    "orc": {"health": 50, "attack": 10},
    "troll": {"health": 80, "attack": 15},
    "dragon": {"health": 150, "attack": 25},
    "vampire": {"health": 60, "attack": 12},
    "zombie": {"health": 40, "attack": 8},
    "skeleton": {"health": 35, "attack": 6},
    "witch": {"health": 45, "attack": 9},
    "demon": {"health": 100, "attack": 20},
    "giant": {"health": 120, "attack": 18}
}
monsterItems = {
    "key": 1,
    False: 3
}

playerStats = {
    "person1": {"name": "", "health": 100, "attack": 10, "inventory": [None] * 7, "gold": 0},  # main player
    "person2": {"name": "", "health": 100, "attack": 10, "inventory": [None] * 7, "gold": 0},
    "person3": {"name": "", "health": 100, "attack": 10, "inventory": [None] * 7, "gold": 0},
    "roomsEncountered": 0
}
itemStats = {"bat": {
        "importance": 5,
        "sell": 6,
        "description": "One of three randomly selected starting items.\nSells for 6 gold.\nDeals 5 damamge.",
        "type": "weapon",
        "attack": 5,
        "level": 1
    }, "ball": {
        "importance": 2,
        "sell": 2,
        "description": "One of three randomly selected starting items.\nSells for 2 gold.\nDeals 3 damage.",
        "type": "weapon",
        "attack": 3,
        "level": 1
    }, "slingshot": {
        "importance": 3,
        "sell": 5,
        "description": "One of three randomly selected starting items.\nSells for 5 gold.\nDeals 4 damage.",
        "type": "weapon",
        "attack": 4,
        "level": 1
    }, "health potion": {
        "importance": 1,
        "sell": 3,
        "description": "Heals you some health.\nSells for 3 gold.\nHeals 20 health.",
        "type": "potion",
        "health": 20,
        "level": 1
    }, "strength potion": {
        "importance": 1,
        "sell": 3,
        "description": "Increases your damage output.\nSells for 3 gold.\nIncreases damage by 5",
        "type": "potion",
        "attack": 5,
        "level": 1
    }, "sword": {
        "importance": 4,
        "sell": 9,
        "description": "The greatest weapon.\nSells for 9 gold.\nDeals 10 damage.",
        "type": "weapon",
        "attack": 10,
        "level": 1
    }, "key": {
        "importance": 6,
        "sell": 8,
        "description": "Used to unlock chests.\nSells for 8 gold.\nCannot combine together unlike other items.",
        "type": "misc"}
}
chestLoot = { # percentage chance to spawn one (.../100, 60 = 60%)
    "health potion": 60,
    "strength potion": 60,
    "sword": 50
}
shopItems = {
    "bat": {"cost": 8, "minStock": 2, "maxStock": 3},
    "ball": {"cost": 4, "minStock": 4, "maxStock": 8},
    "slingshot": {"cost": 7, "minStock": 2, "maxStock": 3},
    "key": {"cost": 5, "minStock": 1, "maxStock": 1},
    "health potion": {"cost": 5, "minStock": 4, "maxStock": 8},
    "strength potion": {"cost": 4, "minStock": 4, "maxStock": 8}
}

def info(playerStats, itemStats):
    print()
    print(f"Name: {playerStats['person1']['name'].lower().title()}")
    print(f"Health: {playerStats['person1']['health']}")
    print(f"Gold: {playerStats['person1']['gold']}")
    print("Inventory:")
    for item in playerStats['person1']['inventory']:
        if item != None:
            print(f"   · {playerStats['person1']['inventory'][playerStats['person1']['inventory'].index(item)]['item'].title()}")
    print("Is there any item you would like to know more info about?")
    temp = tk.inputHandling.y_n()
    if temp.lower()[0] == "n":
        print("Returning to last spot.")
        print()
        return
    print("What item would you like to get info about?")
    items = list(itemStats.keys())
    for item in items:
        print(f"{items.index(item) + 1}·\t{items[items.index(item)].title()}")
    print(f"{items.index(list(items)[-1]) + 2}·\tQuit (leave the info section)")
    while True:
        temp = tk.inputHandling.safeInput(['letters', 'numbers', 'spaces'], False, False)
        while tk.text.extraLetter("info", temp.lower()):
            print("You, you're already looking at the info.")
            print("Again I ask, what item would you like to get the info about?")
            temp = tk.inputHandling.safeInput(['letters', 'numbers', 'spaces'], False, False)
        if tk.text.extraLetter("quit", temp.lower()) or temp.isdigit() and int(temp) == items.index(list(items)[-1]) + 2:
            print("Returning to last spot.")
            print()
            return
        if temp.isdigit():
            if int(temp) < 0:
                print("Please type either the number or corresponding name.")
            elif int(temp) > items.index(items[-1]) + 2:
                print("Please type either the number or corresponding name.")
            else:
                temp = int(temp)
                break
        else:
            temp_ = False
            allErrors = tk.text.extraLetterList("quit")
            for item in items:
                allErrors.append(item)
                allErrors += tk.text.extraLetterList(item)
            if temp.lower() in allErrors:
                for item in items:
                    if temp.lower() in tk.text.extraLetterList(item):
                        temp = item
            else:
                temp_ = True
            if temp_:
                print("Please type either the number or the corresponding name.")
            elif not temp_ and temp.lower() == "quit" or not temp_ and tk.text.extraLetter("quit", temp.lower()):
                print("Returning to last spot.")
                print()
                return
            else:
                temp = items.index(temp) + 1
                break
    print(f"The {items[temp - 1]}.")
    print(itemStats[items[temp - 1]]['description'])
    print("(returning to last spot)")
    print()
    return


class combineStation:
    def go_to_combineStation(playerStats, itemStats):
        for item in playerStats['person1']['inventory']:
            if item is not None and "level" not in item:
                temp = True
        if not temp:
            print("You do not have any items that can be combined.")
            print("You have to leave the combine station since you can't use it.")
            combineStation.leaveCombineStation(playerStats)

        ...

        print("What would you like to combine?")
        temp = []
        for item in playerStats['person1']['inventory']:
            if type(item) is dict and "level" in item:
                temp.append(item)
        hasDuplicates = False
        for item in temp:
            for item1 in temp:
                if item == item1:
                    hasDuplicates = True
                
            # print(f"·{itemNumber}·\t·Current level: {tk.number.romanify(item['level'])}·\t·{item['item']}·")
        itemNumber += 1
        print(f"·{itemNumber}·\t·Leave·")
        while True:
            temp = tk.inputHandling.safeInput(['letters', 'numbers', 'spaces'], False, False)
            if tk.text.extraLetter('info', temp):
                info(playerStats, itemStats)
                combineStation.go_to_combineStation(playerStats, itemStats)
            if tk.text.extraLetter('leave', temp):
                print(f"You leave the {tk.text.format('Combine Station', None, ['bold'])}.")
                combineStation.leaveCombineStation(playerStats)
            if temp.isdigit():
                if temp < 1 or temp > itemNumber:
                    print("Please ensure that ")

    def leaveCombineStation(playerStats):
        ...

class shop:
    def buy_sell_finish(roomStats, playerStats, shopItems, itemStats):
        print("1· Buy items")
        print("2· Sell items")
        print("3· Finish at shop")
        while True:
            temp = tk.inputHandling.safeInput(['letters', 'numbers'], False, False)
            if tk.text.extraLetter("info", temp.lower()):
                info(playerStats, itemStats)
                shop.buy_sell_finish(roomStats, playerStats, shopItems, itemStats)
            if temp.lower()[0] == "b" or temp == "1":
                print("You decide to buy items.")
                shop.buyItems(roomStats, playerStats, shopItems, itemStats)
            elif temp.lower()[0] == "s" or temp == "2":
                print("You decide to sell items.")
                shop.sellItems(roomStats, playerStats, shopItems, itemStats)
            elif temp.lower()[0] == "f" or temp == "3":
                print("You have finished at the shop.")
                ...
            else:
                print("Type either the number or the command")
                print("(1, 2, 3, buy, sell, finish)")

    def go_to_shop(roomStats, playerStats, shopItems, itemStats):
        for player in roomStats['feature']['shop']['order']:
            if player == "person1":
                print(f"The shopkeepers name is {roomStats['feature']['shop']['keeper'].lower().title()}.")
                if roomStats['feature']['shop']['keeper'].split(" ")[0].lower() in tk.names.generateNames(['boy'], 3, 8):
                    print("Would you like to see what he has for sale or sell stuff to him?")
                else:
                    print("Would you like to see what she has for sale or sell stuff to her?")
                shop.buy_sell_finish(roomStats, playerStats, shopItems, itemStats)
            else:
                shop.ai_start(roomStats, playerStats, shopItems, itemStats, player)

    def buyItems(roomStats, playerStats, shopItems, itemStats):
        temp = False
        for item in playerStats['person1']['inventory']:
            if item == None:
                temp = True
        if not temp: # no inventory space
            print("You don't have enough inventory space to buy anything.")
            print("Would you like to sell something?")
            temp = tk.inputHandling.y_n()
            if temp.lower()[0] == "y":
                shop.sellItems(roomStats, playerStats, shopItems, itemStats)
            else:
                print("Would you like to leave the shop?")
                temp = tk.inputHandling.y_n()
                if temp.lower()[0] == "n":
                    print("Well, you can't do anything, your just holding up your party.")
                shop.leaveShop(roomStats, playerStats)
        else:
            print("What would you like to buy?")
            for item in list(roomStats['feature']['shop']['items'].keys()):
                if roomStats['feature']['shop']['items'][item]['stock'] > 0:
                    print(f"·{list(roomStats['feature']['shop']['items']).index(item) + 1}·\t·Cost {roomStats['feature']['shop']['items'][item]['cost']}·\t·{item.lower().title()}·")
                else:
                    print(tk.text.format(f"·{list(roomStats['feature']['shop']['items']).index(item) + 1}·\t·Cost {roomStats['feature']['shop']['items'][item]['cost']}·\t·{item.lower().title()}·", None, ['strikethrough']))
            print(f"·{list(roomStats['feature']['shop']['items'].keys()).index(list(roomStats['feature']['shop'])[-1]) + 2}·\t·BACK·")
            print("(type either number or name)")
            while True:
                temp = tk.inputHandling.safeInput(['letters', 'numbers', 'spaces'], False, False)
                if tk.text.extraLetter("info", temp.lower()):
                    info(playerStats, itemStats)
                    shop.buyItems(roomStats, playerStats, shopItems, itemStats)
                if tk.text.extraLetter("back", temp.lower()) or temp == f"{list(roomStats['feature']['shop']['items'].keys()).index(list(roomStats['feature']['shop'])[-1] + 2)}":
                    print("Would you like to:")
                    shop.buy_sell_finish(roomStats, playerStats, shopItems, itemStats)
                if temp.isdigit():
                    items = []
                    for item in roomStats['feature']['shop']['items']:
                        if roomStats['feature']['shop']['items'][item]['stock'] == 0:
                            # items.append(list(roomStats['feature']['shop']['items']).index(list(roomStats['feature']['shop']['items'])[item]) + 1)
                            items.append(list(roomStats['feature']['shop']['items'].keys()).index(item) + 1)
                    if int(temp) < 1:
                        print("Please type either the number or corresponding name.")
                    elif int(temp) > list(roomStats['feature']['shop']['items']).index(list(roomStats['feature']['shop']['items'])[-1]) + 1:
                        print(f"There are only {list(roomStats['feature']['shop']['items']).index(list(roomStats['feature']['shop']['items'])[-1]) + 1} items for sale.")
                    elif int(temp) in items:
                        print(f"The {list(roomStats['feature']['shop']['items'])[list(roomStats['feature']['shop']['items']).index(item)]} is out of stock.")
                    else:
                        temp = int(temp) - 1
                        break
                else:
                    items = []
                    for item in roomStats['feature']['shop']['items']:
                        if " " in item:
                            item = item.split(" ")
                            item = item[0]
                        items += tk.text.extraLetterList(item)
                    if " " in temp:
                        temp = temp.split(" ")
                        temp = temp[0]
                    if temp.lower() not in items:
                        print("Please type either the number or the corresponding name.")
                    else:
                        for item in roomStats['feature']['shop']['items']:
                            if temp.lower() in tk.text.extraLetterList(item):
                                temp = list(roomStats['feature']['shop']['items'].keys()).index(item)
                        break
            items = []
            selected_item = temp
            for item in roomStats['feature']['shop']['items']:
                items.append(roomStats['feature']['shop']['items'][item]['cost'])
            if playerStats['person1']['gold'] < items[int(temp)]:
                print("You do not have enough gold to buy this.")
                print(f"It costs {items[int(temp)]}, you have {playerStats['person1']['gold']}.")
            else:
                print("Are you sure you would like to buy this?")
                temp = tk.inputHandling.y_n()
                if temp.lower()[0] == "n":
                    print("You don't buy it.")
                else:
                    items = []
                    for item in roomStats['feature']['shop']['items']:
                        items.append(roomStats['feature']['shop']['items'][item])
                    print(f"You have bought the {items[selected_item]}.")
                    for item in playerStats['person1']['inventory']:
                        if item == None:
                            playerStats['person1']['inventory'][playerStats['person1']['inventory'].index(item)] = {}
                            playerStats['person1']['inventory'][playerStats['person1']['inventory'].index(item)]['item'] = items[selected_item]
                            if "level" in list(itemStats[items[selected_item]].keys()):
                                playerStats['person1']['inventory'][playerStats['person1']['inventory'].index(item)]['level'] = 1
                            break
                    playerStats['person1']['gold'] -= roomStats['feature']['shop']['items'][list(roomStats['feature']['shop']['items'].keys())[selected_item]]['cost']
                    items = []
                    for item in roomStats['feature']['shop']['items']:
                        items.append(roomStats['feature']['shop']['items'][item])
                    roomStats['feature']['shop']['items'][list(roomStats['feature']['shop']['items'].keys())[selected_item]]['stock'] -= 1
                print("Would you like to:")
                shop.buy_sell_finish(roomStats, playerStats, shopItems, itemStats)

    def sellItems(roomStats, playerStats, shopItems, itemStats):
        print("What would you like to sell?")
        itemNumber = 0
        for item in playerStats['person1']['inventory']:
            if item != None:
                itemNumber += 1
                print(f"·{itemNumber}·\t·Sell price: {itemStats[playerStats['person1']['inventory'][itemNumber - 1]['item']]['sell']}·\t·{playerStats['person1']['inventory'][itemNumber - 1]['item'].lower().title()}·")
        itemNumber += 1
        print(f"·{itemNumber}·\t·BACK·")
        print("(type either number or name)")
        while True:
            temp = tk.inputHandling.safeInput(['letters', 'numbers', 'spaces'], False, False)
            if tk.text.extraLetter("info", temp.lower()):
                info(playerStats, itemStats)
                shop.sellItems(roomStats, playerStats, shopItems, itemStats)
            if tk.text.extraLetter("back", temp.lower()):
                print("Would you like to:")
                shop.buy_sell_finish(roomStats, playerStats, shopItems, itemStats)
            if temp.isdigit():
                if int(temp) < 0:
                    print("Please type either the number or the corresponding name.")
                elif int(temp) > itemNumber:
                    if itemNumber == 1:
                        print("You only have 1 item.")
                    else:
                        print(f"You only have {itemNumber} items.")
                else:
                    temp = int(temp)
                    break
            else:
                items = []
                for item in playerStats['person1']['inventory']:
                    if item != None:
                        if " " in item['item']:
                            temp_ = item['item'].split(" ")
                            temp_ = temp_[0]
                        else:
                            temp_ = item['item']
                        items += tk.text.extraLetterList(item[temp_])
                if " " in temp:
                    temp = temp.split(" ")
                    temp = temp[0]
                if temp.lower() not in items:
                    print("Please type either the number or the corresponding name.")
                else:
                    for item in playerStats['person1']['inventory']:
                        if temp.lower() in tk.text.extraLetterList(item):
                            temp = item
                    temp = playerStats['person1']['inventory'].index(temp) + 1
                    break
        print(f"Are you sure you would like to sell the {playerStats['person1']['inventory'][temp - 1]['item']}?")
        confirmation = tk.inputHandling.y_n()
        if confirmation.lower()[0] == "y":
            print(f"You sell the {playerStats['person1']['inventory'][temp - 1]['item']}.")
            playerStats['person1']['gold'] += itemStats[playerStats['person1']['inventory'][temp - 1]['item']]['sell']
            playerStats['person1']['inventory'][temp - 1] = None
        else:
            print(f"You don't sell the {playerStats['person1']['inventory'][temp - 1]['item']}")
        print(f"Now, would you like to:")
        shop.buy_sell_finish(roomStats, playerStats, shopItems, itemStats)

    def leaveShop(roomStats, playerStats):
        ...

    def ai_start(roomStats, playerStats, shopItems, itemStats, current):
        costs = []
        for item in roomStats['feature']['shop']['items']:
            costs.append(roomStats['feature']['shop']['items'][item]['cost'])
        temp = True
        for cost in costs:
            if playerStats[current]['gold'] < cost:
                temp = False
        if not temp:
            for item in ...:
                ...
        
        needs = {}
        buying = []

        # healing items
        health = tk.number.calculatePercentage(playerStats[current]['health'], 100, 0)
        if 0 < health <= 20: # 100% chance to buy
            needs['health'] = 100
        elif 21 < health <= 40: # 80% chance to buy
            needs['health'] = 80
        elif 41 < health <= 60: # 50% chance to buy
            needs['health'] = 50
        elif 61 < health <= 80: # 25% chance to buy
            needs['health'] = 25
        else: # 10% chance to buy
            needs['health'] = 10

        # new weapon
        currentDamage = playerStats[current]['attack']
        for item in playerStats[current]['inventory']:
            if type(item) is dict:
                if "attack" in item:
                    currentDamage += item['attack']
        for item in ...:
            ...


class room:
    def go_to_room(roomStats, playerStats, shopItems, itemStats):
        roomNum = f"{tk.number.commas(playerStats['roomsEncountered'])}{tk.number.suffixGenerator(playerStats['roomsEncountered'])}"
        roomNum = tk.text.format(roomNum, None, ['bold'])
        messages = [
            f"You go to the {roomNum} room.",
            f"You go onwards, towards the {roomNum} room.",
            f"The {roomNum} room awaits, the party enters it.",
            f"You make your way into the {roomNum} room.",
            f"You step into the {roomNum} room.",
            f"Your journey continues into the {roomNum} room.",
            f"The {roomNum} room lies ahead. You enter.",
            f"Your party ventures into the {roomNum} room.",
            f"You push onwards to the {roomNum} room.",
            f"Another challenge awaits in the {roomNum} room.",
            f"The {roomNum} room awaits your arrival.",
            f"You venture forth into the {roomNum} room.",
            f"The corridor leads you to the {roomNum} room.",
            f"You follow the passage into the {roomNum} room.",
            f"You emerge into the {roomNum} room.",
            f"The path leads onwards to the {roomNum} room.",
            f"You leave the previous room behind and enter the {roomNum} room.",
            f"You arrive at the {roomNum} room.",
            f"{tk.text.format(tk.number.commas(playerStats['roomsEncountered'] - 1), None, ['bold'])} rooms later, you reach the {roomNum} room.",
            f"Already, you and your party got to the {roomNum} room.",
            f"Already, your party got to the {roomNum} room.",
            f"When you leave the hallway, you notice you are in the {roomNum} room.",
            f"{tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])}. That's more than 1. That's your current room number.",
            f"You go to the, what was it again, right, the {roomNum} room.\nI'm scared of big numbers, you can't blame me.",
            f"Have you gone through enough rooms yet, your already in the {roomNum} room.",
            f"{roomNum} room already? Quite good if I do say myself.",
            f"How many rooms is enough. You already have hit {tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])} rooms.",
            f"No way, {roomNum} rooms already?",
            f"{tk.text.format(tk.number.commas(playerStats['roomsEncountered'] - 1), None, ['bold'])} rooms later, you've successfully earned yourself a cookie.\nI can't give one, I'm just the narrator.",
            f"Is this your first time getting to the {roomNum} room? You seem to be an expert.",
            f"How many rooms will satisfy you, this is the {roomNum} room.",
            f"At what point do you think that you have travelled through enough, this is already the {roomNum} room.",
            f"When do you think you have travelled enough, you've gone through {tk.text.format(tk.number.commas(playerStats['roomsEncountered'] - 1), None, ['bold'])} rooms already.",
            f"Yippee, another room, that makes, {tk.text.format(tk.number.commas(playerStats['roomsEncountered'] - 1), None, ['bold'])} rooms beaten.",
            f"Adventurer, you go on to the {roomNum} room. Still only the first floor.",
            f"The {roomNum} room awaits, and you reach it, you, did it.",
            f"This is taking a while, isn't it. But hey, on the bright side, you're on the {roomNum} room",
            f"I forgot the room number, so uh, heres a random number: {tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])}.\nJust got a message, that's apparently right.",
            f"You have survived through so much, and have reached the {roomNum} room.",
            f"Man, theres a lot of rooms aren't there, this is less than 1% of all rooms, and its the {roomNum} one already.",
            f'I heard this quote once "Why is it called rush hour when nothing moves?", anyway, you are on the {roomNum} room.',
            f"psst, there is a secret set of secret messages that you can get for a 1 in 200 chance, good luck. ({roomNum} room by the way)",
            f"You know I'm not actually controlling where you go, right?\nNow that you know that, you move onto the {roomNum} room.",
            f"I wonder if you're reading these messages or just mashing through them.\nIf you do read, you're on the {roomNum} room. If you don't, you're lying.",
            f"If you're wondering who I am, so am I.\nBut questioning life isn't part of the job, telling you room numbers is.\nWelcome to the {roomNum} room.",
            f"I'm technically not supposed to talk to you directly. But you're in luck because I do.\n Room: {tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])}",
            f"You didn't hear that from me. Don't go saying you did.\nAll you heard from me is that you're going to the {roomNum} room.",
            f"Who designed this place? There are way too many rooms. I mean, your already going to the {tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])} room",
            f"I'm telling you, this dungeon gets bigger every time I look away.\nBut so does the room count. Already going to the {roomNum} room.",
            f"Do you think the dungeon has an exit? Asking for a friend. Mabye its in this room, the {roomNum} room.",
            f"Another room. Wonderful. Just wonderful. Number {tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])}.",
            f"I really should have taken a different job. I'm now {tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])} rooms in.",
            f"You seem rather committed to this whole dungeon business. I'm just happy I'm getting paid.\nWelp, the {roomNum} room waits ahead.",
            f"Have you considered taking a break? No? Okay. Time for the {roomNum} room.",
            f"TIME FOR THE {roomNum} ROOM. COME ON ADVENTURER.",
            f"I admire your determination. Questionable decision-making, but determination.\nIt's like you have played hit game Undertale and got to room {tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])}.",
            f"You know you can leave, right? I can't, you're entering the {roomNum} room",
            f"At this point, I think you live here in the {roomNum} room.",
            f"I wonder what the dungeon's favourite colour is. Its favorite number is {tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])}, wait, thats your current room.",
            f"Do you think monsters have hobbies? Probably counting to {tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])}.",
            f"I forgot what I was going to say. Something about this room, like how it's the {roomNum} room.",
            f"Did you know that the word 'room' starts with R? I bet you didn't, like how this room is the {roomNum} room.",
            f"I wonder if anyone has ever counted all the bricks in here. I think there's about {tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])}.",
            f"I wasn't supposed to say this, but there's probably something interesting ahead. Like the {roomNum} room.",
            f"You go to the {roomNum} room and something tells me you're going to see this message again.",
            f"I have a feeling you're being watched. Don't look at me. Anyway, lets ignore that feeling and go into the {roomNum} room.",
            f"I know something you don't. Unfortunately, I've forgotten what it is. Oh wait, its that it's {roomNum} room time!",
            f"This message was randomly selected. Just like me. Not just like this number: {tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])}"
        ]
        specialRooms = {
            1: [
                f"Your journey begins in the {roomNum} room.",
                f"A new adventure awaits. You enter the {roomNum} room.",
                "Your party takes its first steps into the dungeon."
            ],
            5: [
                f"You've made it through {tk.text.format('4', None, ['bold'])} rooms. Your journey is underway.",
                f"{tk.text.format('5', None, ['bold'])} rooms down, many more to go.",
                f"Your party has hit {tk.text.format('5', None, ['bold'])} rooms. You're starting to find your footing in the dungeon."
            ],
            10: [
                f"You've reached your second milestone: {tk.text.format('10', None, ['bold'])} rooms!",
                f"{tk.text.format('Nine', None, ['bold'])} rooms down. Your adventure continues.",
                f"Your party has survived its first {tk.text.format('9', None, ['bold'])} rooms."
            ],
            25: [
                f"{tk.text.format('24', None, ['bold'])} rooms behind you, going into {tk.text.format('25', None, ['bold'])}. You're making good progress.",
                "A quarter of a hundred rooms conquered! Nice job!",
                f"Your party has made it through {tk.text.format('24', None, ['bold'])} rooms. Keep pushing forward."
            ],
            50: [
                f"{tk.text.format('49', None, ['bold'])} rooms conquered. Your journey is far from over.",
                "Half a hundred rooms behind you. What's next?",
                f"Your party has survived {tk.text.format('49', None, ['bold'])} rooms. Not bad!"
            ],
            75: [
                f"{tk.text.format('74', None, ['bold'])} rooms down. You're getting further than most.",
                f"Room {tk.text.format('75', None, ['bold'])}, your party has come a long way through the dungeon.",
                "Three quarters of a hundred rooms conquered!"
            ],
            100: [
                f"{tk.text.format('100', None, ['bold'])} rooms... You've made it further than most adventurers.",
                "One hundred rooms conquered. What an achievement!",
                f"Your party reaches the {roomNum} room. The journey continues."
            ],
            150: [
                f"{tk.text.format('149', None, ['bold'])} rooms behind you. You're becoming a seasoned adventurer.",
                f"Your party has pushed through {tk.text.format('149', None, ['bold'])} rooms!",
                f"{tk.text.format('149', None, ['bold'])} rooms conquered. There's no turning back now."
            ],
            200: [
                f"{tk.text.format('200', None, ['bold'])} rooms! Your party has come an incredible distance.",
                "You have somehow reached room two-hundred. You're no ordinary adventurer.",
                f"Your journey has reached {tk.text.format('200', None, ['bold'])} rooms. Keep going!"
            ],
            300: [
                f"{tk.text.format('299', None, ['bold'])} rooms down. You're becoming a legend.",
                f"Your party has conquered {tk.text.format('299', None, ['bold'])} rooms. Incredible!",
                "Three hundred rooms... The dungeon has tested you, but you're still standing."
            ],
            500: [
                f"{tk.text.format('499', None, ['bold'])} rooms conquered. Few adventurers make it this far.",
                "Half a thousand rooms. Your journey is becoming legendary.",
                f"Your party has survived {tk.text.format('499', None, ['bold'])} rooms. What a feat!"
            ],
            750: [
                f"{tk.text.format('750', None, ['bold'])} rooms... Surely the dungeon is running out of surprises.",
                f"Your party has conquered {tk.text.format('749', None, ['bold'])} rooms. You're practically unstoppable.",
                f"{tk.text.format('Seven hundred and fifty', None, ['bold'])} rooms. An unbelievable achievement!"
            ],
            1000: [
                f"{tk.text.format('ONE THOUSAND ROOMS', None, ['bold'])}. Your party has made history!",
                f"{tk.text.format('1,000', None, ['bold'])} rooms conquered. You are a true legend.",
                f"{tk.text.format('A thousand rooms', None, ['bold'])}... What started as an adventure has become a legacy."
            ],
            1500: [
                f"{tk.text.format('One thousand five hundred rooms', None, ['bold'])}. Your party has achieved something few could even imagine.",
                f"You've conquered {tk.text.format('1,499 rooms', None, ['bold'])}. The dungeon has yet to break you.",
                f"{tk.text.format('Room 1,500!', None, ['bold'])} Your journey has become something extraordinary."
            ],
            3000: [
                f"{tk.text.format('Three thousand rooms...', None, ['bold'])} Surely no adventurer has ever come this far.",
                f"Your party has survived {tk.text.format('2,999 rooms.', None, ['bold'])} You're becoming a force to be reckoned with.",
                f"{tk.text.format('Room 3,000.', None, ['bold'])} The dungeon itself seems unable to stop you."
            ],
            5000: [
                f"{tk.text.format('Five thousand rooms conquered.', None, ['bold'])} Your party has become a legend.",
                f"You've made it through {tk.text.format('4,999', None, ['bold'])} rooms. This is no ordinary adventure anymore.",
                f"{tk.text.format('Room 5,000!', None, ['bold'])} An achievement worthy of history."
            ],
            7500: [
                f"{tk.text.format('Seven thousand five hundred rooms.', None, ['bold'])} Is there even an end to this dungeon?",
                f"Your party has conquered {tk.text.format('7,499 rooms.', None, ['bold'])} Absolutely unbelievable.",
                f"{tk.text.format('Room 7,500...', None, ['bold'])} You've ventured further than anyone could have expected."
            ],
            10000: [
                f"{tk.text.format('TEN THOUSAND ROOMS!', None, ['bold'])} Your party has achieved the impossible!",
                f"{tk.text.format('10,000 ROOMS CONQUERED!', None, ['bold'])} Your names will be remembered forever.",
                f"{tk.text.format('YOU HAVE SURVIVED, TEN THOUSAND ROOMS!', None, ['bold'])} There are no words left to describe your achievement."
            ]}
        print(len(messages))
        if playerStats['roomsEncountered'] in specialRooms:
            print(random.choice(specialRooms[playerStats['roomsEncountered']]))
        else:
            if random.randint(1, 200) == 1:
                messages = [
                    "Oh! You actually got this message. I wasn't expecting that.",
                    "Congratulations. You've wasted a perfectly good random number.",
                    "This message is rarer than finding a useful rock. Don't ask how I know.",
                    "I've been waiting a long time for someone to see this.",
                    "You should probably take a screenshot. I don't think you'll see this again.",
                    "There's a 1 in 200 chance of getting this message."
                ]
                print(random.choice(messages))
                print(f"Anyway, current room: {tk.text.format(tk.number.commas(playerStats['roomsEncountered']), None, ['bold'])}.")
            else:
                print(random.choice(messages))
        room.checkRoom(roomStats, playerStats, shopItems, itemStats)

    def checkRoom(roomStats, playerStats, shopItems, itemStats):
        if 'combine station' in roomStats['feature']:
            feature = tk.text.format("combine station", None, ['bold'])
            messages = [
                f"Your party discovers a {feature}",
                f"There is a {feature} in this room.",
                f"You spot a {feature} nearby.",
                f"Your party approaches the {feature}.",
                f"A {feature} catches your eye.",
                f"A {feature} catches your attention.",
                f"You notice a {feature} in the corner of the room.",
                f"You stumble upon a {feature}.",
                f"A {feature} stands before you.",
                f"You find a {feature} waiting to be used.",
                f"Your party makes its way over to a {feature}."
            ]
            print(random.choice(messages))
            combineStation.go_to_combineStation(playerStats, itemStats)
        elif 'shop' in roomStats['feature']:
            feature = tk.text.format("shop", None, ['bold'])
            messages = [
                f"Your party discovers a {feature}.",
                f"There is a {feature} in this room.",
                f"You spot a {feature} nearby.",
                f"A {feature} catches your attention.",
                f"You notice a {tk.text.format('shopkeeper', None, ['bold'])} waiting for customers.",
                f"Your party approaches a {feature}.",
                f"You stumble upon a {feature}.",
                f"A {feature} stands at the edge of the room.",
                f"You find a {tk.text.format('shopkeeper', None, ['bold'])} ready to trade.",
                f"Your party makes its way over to a {feature}."
            ]
            print(random.choice(messages))
            shop.go_to_shop(roomStats, playerStats, shopItems, itemStats)
        elif 'chest' in roomStats['feature'] and roomStats['monster']:
            chest_ = tk.text.format("chest", None, ['bold'])
            monster_ = tk.text.format(roomStats['monster']['type'], None, ['bold'])
            monster_a_an = tk.text.a_an(roomStats['monster']['type'])
            messages = [
                f"Your party discovers a {chest_} but there's {monster_a_an} {monster_} guarding it.",
                f"You spot a {chest_} in the corner of this room, but {monster_a_an} {monster_} stands in your way.",
                f"There's a {chest_} nearby, but you'll have to deal with the {monster_} first.",
                f"Your party approaches a {chest_}, only to find {monster_a_an} {monster_} protecting it.",
                f"{monster_a_an.title()} {monster_} stands between your party and a {chest_}.",
                f"You notice a {chest_} in the corner, guarded by {monster_a_an} {monster_}.",
                f"There's treasure to be found, but {monster_a_an} {monster_} won't make it easy.",
                f"Your party spots a {chest_}, but {monster_a_an} {monster_} has other plans.",
                f"A {chest_} awaits you, but first, {monster_a_an} {monster_} has to be defeated.",
                f"Your party spots a {chest_} in the distance.\nHowever, there is {monster_a_an} {monster_} in the way.",
                f"A {chest_} sits in the corner.\nBut you have to defeat {monster_a_an} {monster_}.",
                f"A {chest_} lies ahead. Who knows what could be inside?\nBut before you can open it, there is {monster_a_an} {monster_} blocking it.",
                f"The room contains a {chest_}.\nBut it also contains {monster_a_an} {monster_} that you must defeat first."
            ]
            print(random.choice(messages))
            ...
        elif 'chest' in roomStats['feature'].keys() and not roomStats['monster']:
            feature = tk.text.format("chest", None, ['bold'])
            messages = [
                f"Your party discovers a {feature}.",
                f"There is a {feature} in this room.",
                f"You spot a {feature} nearby.",
                f"A {feature} catches your attention.",
                f"You notice a {feature} tucked away in the corner.",
                f"Your party approaches a {feature}.",
                f"You stumble upon a {feature}.",
                f"A {feature} sits waiting to be opened.",
                f"You find a {feature} hidden in the room.",
                f"Your party makes its way over to a {feature}."
            ]
            print(random.choice(messages))
            ...
        elif roomStats['monster'] and 'chest' not in roomStats['feature'].keys():
            monster = tk.text.format(roomStats['monster']['type'], None, ['bold'])
            monster_a_an = tk.text.a_an(roomStats['monster']['type'])
            messages = [
                f"Your party encounters {monster_a_an} {monster}.",
                f"There is {monster_a_an} {monster} in this room.",
                f"You spot {monster_a_an} {monster} nearby.",
                f"{monster_a_an.title()} {monster} catches your attention.",
                f"You notice {monster_a_an} {monster} standing in your way.",
                f"You stumble upon {monster_a_an} {monster}.",
                f"{monster_a_an.title()} {monster} blocks your path.",
                f"You find {monster_a_an} {monster} lurking in the room.",
                f"Your party is confronted by {monster_a_an} {monster}."
            ]
            print(random.choice(messages))
            ...
        else: # empty room
            messages = [
                "Your party enters an empty room.",
                "There appears to be nothing of interest in this room.",
                "You look around, but find nothing.",
                "The room is completely empty.",
                "Your party finds itself in an unusually quiet room.",
                "There's nothing here but empty space.",
                "The room seems to have been abandoned.",
                "You step into an empty room. Nothing catches your attention.",
                "The room is quiet, with nothing but silence surrounding you.",
                "Your party ventures into a room with nothing inside.",
                "You find yourself in a rather unremarkable room.",
                "The room holds no surprises."
            ]
            print(random.choice(messages))
            ...

class start:
    def generate_room(monsterStats, monsterItems, chestLoot, shopItems, playerStats):
        playerStats['roomsEncountered'] += 1
        roomStats = {}
        roomStats['monster'] = {}
        roomStats['feature'] = tk.rand.bool()
        # feature
        if roomStats['feature']:
            roomStats['feature'] = {random.choice(['chest', 'shop', 'combine station']): {}}
            if "chest" in roomStats['feature'].keys():
                # chest
                temp = [0, []]
                for item in chestLoot:
                    temp[0] = random.randint(1, 100)
                    if temp[0] > chestLoot[item]:
                        temp[1].append(item)
                if len(temp[1]) == 0:
                    roomStats['feature']['chest']['item'] = False
                else:
                    roomStats['feature']['chest']['item'] = random.choice(temp[1])
                roomStats['feature']['chest']['lock'] = random.choice([False] * 3 + [True])
            elif "shop" in roomStats['feature'].keys():
                # shop
                while True:
                    temp = tk.names.fullName(True, True, 3, 8, 3, 8)
                    if temp[0].lower() != playerStats['person2']['name'].lower() and temp[0].lower() != playerStats['person3']['name'].lower():
                        break
                roomStats['feature']['shop']['keeper'] = f"{temp[0]} {temp[1]}"
                temp = random.randint(2, 4)
                roomStats['feature']['shop']['items'] = {}
                for i in range(temp + 1):
                    item = random.choice(list(shopItems.keys()))
                    while item in list(roomStats['feature']['shop']['items'].keys()):
                        item = random.choice(list(shopItems.keys()))
                    roomStats['feature']['shop']['items'][item] = {}
                    roomStats['feature']['shop']['items'][item]['cost'] = shopItems[item]['cost']
                    roomStats['feature']['shop']['items'][item]['stock'] = random.randint(shopItems[item]['minStock'], shopItems[item]['maxStock'])
                roomStats['feature']['shop']['order'] = []
                allPlayers = alivePlayers(playerStats)
                for _ in range(len(allPlayers)):
                    temp = random.choice(allPlayers)
                    roomStats['feature']['shop']['order'].append(temp)
                    allPlayers.remove(temp)
            elif "combine station" in roomStats['feature'].keys():
                uses = random.randint(6, 13)
                roomStats['feature']['combine station']['uses'] = uses
            else:
                roomStats['feature'] = roomStats['feature']

        # monster stuffs
        if roomStats['feature'] != False:
            if "shop" not in list(roomStats['feature'].keys()):
                temp = True
            else:
                temp = False
        else:
            temp = True
        if temp:
            temp = tk.rand.bool()
            if temp:
                temp = [0, []]
                for item in monsterItems:
                    while temp[0] != monsterItems[item]:
                        temp[0] += 1
                        temp[1].append(item)
                    temp[0] = 0
                
                roomStats['monster']['type'] = random.choice(list(monsterStats.keys()))
                roomStats['monster']['health'] = monsterStats[roomStats['monster']['type']]['health']
                roomStats['monster']['damage'] = monsterStats[roomStats['monster']['type']]['attack']
                roomStats['monster']['item'] = random.choice(temp[1])
            else:
                roomStats['monster'] = False

        if roomStats['feature'] == False:
            roomStats['feature'] = {}

        room.go_to_room(roomStats, playerStats, shopItems, itemStats)

    def setPlayer(playerStats):
        print("Hello player, what would you like to be named?")
        print("(min 3 letters, max 8 letters)")
        temp = tk.inputHandling.safeInput(['letters'], 3, 8)
        print(f"{temp.lower().title()}. I like it.")
        playerStats['person1']['name'] = temp.lower()
        # other npcs
        temp = tk.names.generateNames(['boy', 'girl'], 3, 8)
        if playerStats['person1']['name'] in temp:
            temp.remove(playerStats['person1']['name'])
        for current in ['person2', 'person3']:
            playerStats[current]['name'] = random.choice(temp)
            temp.remove(playerStats[current]['name'])
        playerStats['person1']['inventory'][0] = {"item": random.choice(['bat', 'ball', 'slingshot']), "level": 1}
        playerStats['person2']['inventory'][0] = {"item": random.choice(['bat', 'ball', 'slingshot']), "level": 1}
        playerStats['person3']['inventory'][0] = {"item": random.choice(['bat', 'ball', 'slingshot']), "level": 1}
        # create and show lobby
        print("Loading lobby...")
        print("(13 second wait max)")
        print()
        print(f"1·   {playerStats['person1']['name'].lower().title()}")
        # time.sleep(float(f"{random.randint(3, 7)}.{random.randint(0, 9)}"))
        print(f"2·   {playerStats['person2']['name'].lower().title()}")
        # time.sleep(float(f"{random.randint(3, 7)}.{random.randint(0, 9)}"))
        print(f"3·   {playerStats['person3']['name'].lower().title()}")
        print("Entering the dungeon.")
        print("(after this point, you can type 'info' wherever it isn't a yes or no to see info.)")
        print()
        # time.sleep(float(f"{random.randint(1, 2)}.{random.randint(0, 9)}"))


def alivePlayers(playerStats):
    alive = []
    for player in ['person1', 'person2', 'person3']:
        playerStats[player]['health'] = tk.number.clamp(playerStats[player]['health'], 0, 100)
        if playerStats[player]['health'] == 0:
            alive.append(player)
    return alive

start.setPlayer(playerStats)
start.generate_room(monsterStats, monsterItems, chestLoot, shopItems, playerStats)


if False: # chatgpt ideas
 # ------------------------
 #   CHATGPT IDEAS SECTOR
 # ------------------------
 
 #   NPC SHOPPING
 #  --------------
 # I think the trick is to make the AI players feel like they're making their own decisions, rather than just running through scripted actions.
 
 # For example:
 # - One AI might buy a health potion because it's low on health.
 # - Another might save its gold for a better weapon.
 # - Another might sell an item it doesn't need.
 # - They could occasionally leave without buying anything.
 # And you don't need to make them super intelligent. Even a few simple rules and some randomness can make them feel surprisingly alive.

 # One thing I'd aim for: make their decisions depend on their current health, inventory and gold. That way, two AI players visiting the same shop might behave completely differently.

 # For example, you could have each AI player:
 # 1. Check their inventory.
 # 2. Decide whether to sell something.
 # 3. Check what they can afford.
 # 4. Decide whether to buy something.
 # 5. Repeat until they're finished or can't do anything else.

 # I'd probably give each AI a shopping budget or spending limit too, so they don't blow all their gold immediately.

 # One thing I'd avoid: making them buy everything they can afford. Give them priorities, just like a real player would have.

 # You're essentially creating a random shopping order:
 # 1. Randomly select one of the 3 players.
 # 2. Randomly select one of the remaining 2.
 # 3. The last player automatically goes third.
 # 4. Each player takes their turn, performing however many actions they want.
 # 5. Add a delay based on how many actions they performed.
 # And the delay is a particularly nice touch. Someone who just buys one potion might take a couple of seconds, while someone who sells three items and buys two might take noticeably longer.

 # It also means the player won't always shop first or last, making each visit feel a little less scripted.

 # One little detail: I'd make sure the random order is generated once per shop visit, rather than rerolling it during the shopping process.

 # Health remaining	    Chance to consider buying
 # 0–20%                100%
 # 21–40%	            80%
 # 41–60%	            50%
 # 61–80%	            25%
 # 81–100%	            10%
 # These are starting values, not strict rules. You can tweak them after seeing how the AI behaves.

 # Why I like this approach:
 # - AI teammates won't ignore healing when they're nearly dead.
 # - They can still prepare for future rooms when they're healthy.
 # - They won't all behave identically if you randomise the final decision.
 # One extra thought: make sure they also check whether they can afford the potion and whether they already have one. No point buying five health potions when they've already got three!

 # That gives you AI that feels like it's making decisions, rather than just following a health threshold.

 # I'd go with the priority list, absolutely.

 # For example, one teammate might have:
 # 1. Health potions
 # 2. Better weapons
 # 3. Armour
 # 4. Food
 # 5. Save gold
 # Another might have:
 # 1. Better weapons
 # 2. Armour
 # 3. Health potions
 # 4. Gadgets
 # 5. Save gold

 # Then, when they enter the shop:
 # - Check their priorities from top to bottom.
 # - Check whether they actually need the item.
 # - Check whether they can afford it.
 # - If they can, decide whether to buy it.
 # - If not, move to the next priority.
 # The part I especially like: you could give each teammate a slightly different priority list. That gives them individual shopping personalities without needing completely different AI scripts.

 # OHHH, got you now! So the priority list is generated dynamically every time they enter the shop, based on what they actually need.

 # For example:
 # - Health is at 25% → Health potion gets high priority.
 # - Weapon is weaker than shop options → New weapon gets high priority.
 # - Inventory is full → Selling items gets high priority.
 # - Plenty of gold but no useful upgrades → Saving gold becomes the sensible option.
 # Then the AI works through that generated list from highest to lowest priority.

 # I actually prefer this over fixed priority lists. It means you only need one AI shopping system, and it adapts to each teammate's situation.

 # I'd build the AI in roughly this order:
 # 1. Healing – stay alive.
 # 2. Weapons – deal more damage.
 # 3. Keys / miscellaneous – utility.
 # 4. Anything else – optional purchases.


 # Ideas:
 # combination station
 # combines items into higher levels, upgrading their damage/healing per level

 ... # gotta have so that i can close the section without deleting it




# -------------------------------
#   START OF OTHER NOTES SECTOR
# -------------------------------

# if {num} % 10 == 0:   checks if num is divisible by 10 with 0 remainder
