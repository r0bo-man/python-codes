# Made by Robo, thanks for checking this out!

import subprocess
import random
# import time



# ------------------------
#   START OF MISC SECTOR
# ------------------------

class misc:
    def createSector():
        sector_name = input("What is the sector name?")
        sector_borders = "-" * (len(f"Start of {sector_name} sector") + 4)
        sector = ""
        sector = f"{sector}# {sector_borders}\n"
        sector = f"{sector}#   START OF {sector_name.upper()} SECTOR\n"
        sector = f"{sector}# {sector_borders}\n"
        sector = f"{sector}\n"
        sector = f"{sector}class {sector_name.lower()}:\n"
        sector = f"{sector}\n"
        sector = f"{sector}# {sector_borders}\n"
        sector = f"{sector}#    END OF {sector_name.upper()} SECTOR\n"
        sector = f"{sector}# {sector_borders}"
        misc.copyToClipboard(sector)
        print("(automatically copied to clipboard)\n")
        print(sector)

    def copyToClipboard(text):
        subprocess.run("clip", input=text, text=True)

    def isEmpty(variable):
        if len(variable) == 0:
            return True
        return False

# ------------------------
#    END OF MISC SECTOR
# ------------------------


# ------------------------
#   START OF NAME SECTOR
# ------------------------

class names:
    def generateNames(types, minLetters, maxLetters):
        if type(types) is not list:
            print("Please ensure that types is a list.")
            return ["ERROR"]
        if type(minLetters) is not int:
            print("Please ensure that minLetters is an int.")
            return ["ERROR"]
        if type(maxLetters) is not int:
            print("Please ensure that maxLetters is an int.")
            return ["ERROR"]
        if misc.isEmpty(types):
            print("Please ensure that types has at least one of:")
            print("['boy', 'girl', 'last', 'last names', 'last_names']")
            return ["ERROR"]
        if minLetters > maxLetters:
            minLetters, maxLetters = maxLetters, minLetters
        generated = []
        safe_gender = ['boy', 'girl', 'last', 'last names', 'last_names']
        for gender in types:
            if type(gender) is not str:
                print("Please ensure that everything in types is a str.")
                return ["ERROR"]
            if gender not in ['keep_duplicates']:
                if gender.lower() not in safe_gender:
                    print("Please ensure that everything in types is in one of:")
                    print("['boy', 'girl', 'last', 'last names', 'last_names']")
                    return ["ERROR"]
            if gender.lower() == "boy":
                generated += names.boyNames(minLetters, maxLetters)
            elif gender.lower() == "girl":
                generated += names.girlNames(minLetters, maxLetters)
            elif gender.lower() in ['last', 'last names', 'last_names']:
                generated += names.lastNames(minLetters, maxLetters)
        if "keep_duplicates" not in types:
            lists.clearDuplicates(generated)
        return generated

    def boyNames(minLetters, maxLetters):
        if type(minLetters) is not int:
            print("Please ensure that minLetters is an int.")
        if type(maxLetters) is not int:
            print("Please ensure that maxLetters is an int.")
        if type(minLetters) is int and type(maxLetters) is int:
            if minLetters > maxLetters:
                minLetters, maxLetters = maxLetters, minLetters
            temp = []
            for key in names.boys.keys():
                if key >= minLetters and key <= maxLetters:
                    temp += names.boys[key]
            return temp
        print("     (toolkit.py - NAME sector)")
        return ["ERROR"]

    def girlNames(minLetters, maxLetters):
        if type(minLetters) is not int:
            print("Please ensure that minLetters is an int.")
        if type(maxLetters) is not int:
            print("Please ensure that maxLetters is an int.")
        if type(minLetters) is int and type(maxLetters) is int:
            if minLetters > maxLetters:
                minLetters, maxLetters = maxLetters, minLetters
            temp = []
            for key in names.girls.keys():
                if key >= minLetters and key <= maxLetters:
                    temp += names.girls[key]
            return temp
        print("     (toolkit.py - NAME sector)")
        return ["ERROR"]

    def allNames(minLetters, maxLetters):
        boy_names = names.boyNames(minLetters, maxLetters)
        girl_names = names.girlNames(minLetters, maxLetters)
        return boy_names + girl_names # Combines both lists into one

    def lastNames(minLetters, maxLetters):
        if type(minLetters) is not int:
            print("Please ensure that minLetters is an int.")
        if type(maxLetters) is not int:
            print("Please ensure that maxLetters is an int.")
        if type(minLetters) is int and type(maxLetters) is int:
            if minLetters > maxLetters:
                minLetters, maxLetters = maxLetters, minLetters
            temp = []
            for key in names.last_names.keys():
                if key >= minLetters and key <= maxLetters:
                    temp += names.last_names[key]
            return temp
        print("     (toolkit.py - NAME sector)")
        return ["ERROR"]

    def fullName(boy, girl, firstNameMinLetters, firstNameMaxLetters, lastNameMinLetters, lastNameMaxLetters):
        if type(firstNameMinLetters) is not int:
            print("Please ensure that firstNameMinLetters is an int.")
        if type(firstNameMaxLetters) is not int:
            print("Please ensure that firstNameMaxLetters is an int.")
        if type(lastNameMinLetters) is not int:
            print("Please ensure that lastNameMinLetters is an int.")
        if type(lastNameMaxLetters) is not int:
            print("Please ensure that lastNameMaxLetters is an int.")
        if type(boy) is not bool:
            print("Please ensure that boy is a bool.")
        if type(girl) is not bool:
            print("Please ensure that girl is a bool.")
        if type(boy) is bool and type(girl) is bool:
            if boy and not girl:
                temp = [random.choice(names.boyNames(firstNameMinLetters, firstNameMaxLetters))]
            elif girl and not boy:
                temp = [random.choice(names.girlNames(firstNameMinLetters, firstNameMaxLetters))]
            else:
                temp = [random.choice(names.allNames(firstNameMinLetters, firstNameMaxLetters))]
            temp.append(random.choice(names.lastNames(lastNameMinLetters, lastNameMaxLetters)))
            return temp
        return ['ERROR', 'ERROR']

    # debug functions from here
    def checkNames():
        totalNames = number.commas(len(names.generateNames(['boy', 'girl'], names.minLetters, names.maxLetters)) * len(names.generateNames(['last names'], names.minLetters, names.maxLetters)))
        print(f"There are currently {totalNames} possible first + last name combinations.")
        temp = 0
        for i in range(names.boyMinLetters, names.boyMaxLetters + 1):
            temp += len(names.generateNames(['boy', 'keep_duplicates'], i, i))
        average = number.calculateAverage(temp, names.boyMaxLetters - names.boyMinLetters + 1, 1)
        print(f"There is an average of {average} boy names per length with a minimum of {names.boyMinLetters} and maximum of {names.boyMaxLetters}")
        temp = 0
        for i in range(names.girlMinLetters, names.girlMaxLetters + 1):
            temp += len(names.generateNames(['girl', 'keep_duplicates'], i, i))
        average = number.calculateAverage(temp, names.girlMaxLetters - names.girlMinLetters + 1, 1)
        print(f"There is an average of {average} girl names per length with a minimum of {names.girlMinLetters} and maximum of {names.girlMaxLetters}.")
        temp = 0
        for i in range(names.lastMinLetters, names.lastMaxLetters + 1):
            temp += len(names.generateNames(['last', 'keep_duplicates'], i, i))
        average = number.calculateAverage(temp, names.lastMaxLetters - names.lastMinLetters + 1, 1)
        print(f"There is an average of {average} last names per length with a minimum of {names.lastMinLetters} and maximum of {names.lastMaxLetters}.")
        print()
        print(text.format("Letter counts", None, ['underline']))
        temp = True
        for i in range(names.minLetters, names.maxLetters + 1):
            names_ = names.generateNames(['boy', 'girl', 'last'], i, i)
            for name in names_:
                if len(name) != i:
                    if name in names.generateNames(['boy'], i, i):
                        print(f"Wrong name: {name}, length: {len(name)}, should be: {i}, type: boy")
                    elif name in names.generateNames(['girl'], i, i):
                        print(f"Wrong name: {name}, length: {len(name)}, should be: {i}, type: girl")
                    else:
                        print(f"Wrong name: {name}, length: {len(name)}, should be: {i}, type: last name")
                    temp = False
        if temp:
            print("There were no wrong letter counts.")
        print()
        print(text.format("Duplicates", None, ['underline']))
        temp = True
        names_ = names.generateNames(['boy', 'girl', 'last', 'keep_duplicates'], names.minLetters, names.maxLetters)
        tested = []
        for name in names_: # Checks both first and last names for duplicates
            if name in tested:
                print(f"{name} is duplicated.")
                temp = False
            else:
                tested.append(name)
        if temp:
            print("There were no duplicates.")
        print()
        print("Checks are done.")
    
    def sortNames():
        perLine = 11
        names_ = sorted(names.lastNames(10, 10)) # remaining old system so that it is harder to mess up
        print()
        for name in range(0, len(names_), perLine):
            temp = f"{names_[name:name + perLine]}"
            temp = f"{temp[1:]}"
            temp = f"{temp[:-1]}"
            input(temp)
            misc.copyToClipboard(temp)
                
    
    boys = {
        3: ['abe', 'ash', 'ben', 'cal', 'cam', 'dan', 'don', 'eli', 'gus', 'hal', 'ian',
            'ike', 'jay', 'jim', 'joe', 'kai', 'ken', 'lee', 'leo', 'max', 'ned', 'ray',
            'rex', 'rob', 'ron', 'roy', 'sam', 'ted', 'tim', 'tom', 'tye', 'wes', 'zac'],
        4: ['adam', 'alan', 'alex', 'arlo', 'brad', 'cody', 'cole', 'dean', 'drew', 'eric', 'ewan',
            'finn', 'hugo', 'ivan', 'jack', 'josh', 'jude', 'kurt', 'kyle', 'liam', 'luke', 'mark',
            'matt', 'neil', 'noah', 'otto', 'owen', 'paul', 'ryan', 'sean', 'theo', 'troy', 'wade'],
        5: ['aaron', 'blake', 'brent', 'bruno', 'caleb', 'clive', 'dylan', 'ellis', 'elton', 'ethan', 'felix',
            'gavin', 'grant', 'harry', 'henry', 'howie', 'irvin', 'james', 'jason', 'kevin', 'lewis', 'lloyd',
            'logan', 'lucas', 'marco', 'mason', 'nolan', 'oscar', 'peter', 'reece', 'ryder', 'wayne', 'zayne'],
        6: ['adrian', 'albert', 'alfred', 'andrew', 'archer', 'arthur', 'conrad', 'damien', 'daniel', 'darren', 'dennis',
            'edward', 'emmett', 'eugene', 'gareth', 'george', 'gordon', 'harvey', 'howard', 'hunter', 'jasper', 'jeremy',
            'martin', 'martyn', 'marvin', 'morgan', 'nathan', 'oliver', 'oswald', 'philip', 'samuel', 'steven', 'wilbur'],
        7: ['anthony', 'bradley', 'brandon', 'cameron', 'chester', 'clifton', 'dominic', 'douglas', 'elliott', 'emerson', 'everett',
            'forrest', 'freddie', 'gilbert', 'gregory', 'kenneth', 'leonard', 'lincoln', 'malcolm', 'matthew', 'orlando', 'patrick',
            'randall', 'richard', 'roberto', 'spencer', 'stanley', 'terence', 'tristan', 'vincent', 'wallace', 'wilfred', 'zachary'],
        8: ['alastair', 'anderson', 'augustus', 'benjamin', 'bernardo', 'bradford', 'bromwell', 'callahan', 'clarence', 'columbus', 'courtney',
            'dominick', 'emmanuel', 'franklin', 'geoffrey', 'gilberto', 'harrison', 'ignatius', 'jeremiah', 'jonathan', 'leighton', 'leonardo',
            'marshall', 'matthais', 'nicholas', 'percival', 'reginald', 'roderick', 'sullivan', 'terrence', 'thaddeus', 'theodore', 'vincenzo'],
        9: ['alexander', 'archibald', 'augustine', 'balthazar', 'christian', 'christoph', 'cleveland', 'cornelius', 'demetrius', 'dominique', 'donatello',
            'ellington', 'evangelos', 'feliciano', 'ferdinand', 'florentin', 'francisco', 'frederick', 'guillermo', 'isidorius', 'jefferson', 'lafayette',
            'marcellus', 'maximiano', 'nathanael', 'nathaniel', 'salvatore', 'sebastian', 'sebastien', 'timotheus', 'valentino', 'wenceslas', 'zacharias']}
    girls = {
        3: ['ada', 'amy', 'ana', 'ann', 'ari', 'ava', 'bea', 'bev', 'dot', 'emi', 'eva',
            'eve', 'flo', 'gia', 'ivy', 'jen', 'joy', 'kim', 'kit', 'lea', 'liz', 'lou',
            'may', 'meg', 'mia', 'pam', 'rae', 'ren', 'sia', 'sky', 'sue', 'val', 'zoe'],
        4: ['anna', 'aria', 'beth', 'cleo', 'cora', 'dawn', 'dora', 'ella', 'emma', 'erin', 'esme',
            'faye', 'gina', 'gwen', 'hope', 'iris', 'jade', 'jane', 'jill', 'joan', 'kate', 'lara',
            'lily', 'luna', 'maya', 'mila', 'nina', 'rose', 'ruby', 'sara', 'tara', 'vera', 'zoey'],
        5: ['alice', 'amber', 'betty', 'carol', 'chloe', 'clara', 'daisy', 'della', 'edith', 'elise', 'ellie',
            'emily', 'faith', 'flora', 'freya', 'grace', 'helen', 'janet', 'julia', 'karen', 'keira', 'laura',
            'layla', 'lucia', 'maren', 'molly', 'naomi', 'nella', 'paige', 'sarah', 'tessa', 'tiana', 'wendy'],
        6: ['alicia', 'amelia', 'audrey', 'brenda', 'camila', 'carmen', 'celina', 'danika', 'denise', 'elaina', 'elodie',
            'evelyn', 'gloria', 'hannah', 'janice', 'jolene', 'kendra', 'lauren', 'lilith', 'madlyn', 'marina', 'marion',
            'maxine', 'miriam', 'nicole', 'phoebe', 'rachel', 'shelby', 'sienna', 'sophie', 'summer', 'violet', 'willow'],
        7: ['abigail', 'adeline', 'annabel', 'brianna', 'bridget', 'camille', 'candice', 'celeste', 'corinne', 'delilah', 'eleanor',
            'estelle', 'gillian', 'isadora', 'jasmine', 'jessica', 'kaitlyn', 'lucinda', 'mallory', 'marissa', 'matilda', 'melanie',
            'monique', 'natasha', 'phoenix', 'rebecca', 'rosalie', 'rosalyn', 'roselyn', 'sabrina', 'shelley', 'theresa', 'vanessa'],
        8: ['adelaide', 'angelica', 'angelina', 'annalise', 'beatrice', 'brooklyn', 'camellia', 'caroline', 'celestia', 'charlene', 'cornelia',
            'danielle', 'delphine', 'dorothea', 'francine', 'georgina', 'glendora', 'harriett', 'isabelle', 'juliette', 'kathleen', 'lucienne',
            'madeline', 'magnolia', 'marianne', 'marigold', 'meredith', 'penelope', 'rosamond', 'rosemary', 'savannah', 'victoria', 'vivienne'],
        9: ['alexandra', 'anastasia', 'angelique', 'annabelle', 'cassandra', 'catherine', 'celestine', 'charlotte', 'christina', 'elizabeth', 'francesca',
            'gabriella', 'gabrielle', 'genevieve', 'georgiana', 'gwendolyn', 'henrietta', 'jessamine', 'josephine', 'katherine', 'madeleine', 'marceline',
            'maribelle', 'melisande', 'mirabelle', 'nicolette', 'priscilla', 'raffaella', 'rosalinda', 'seraphina', 'stephanie', 'valentina', 'veronique']}
    last_names = {
        4: ['bell', 'bush', 'cook', 'dyer', 'ford', 'gage', 'gill', 'gray', 'hall', 'hart', 'hays',
            'hunt', 'kern', 'kerr', 'king', 'lane', 'loft', 'lyon', 'moss', 'nash', 'penn', 'pike',
            'reed', 'rice', 'ross', 'shaw', 'snow', 'voss', 'ward', 'webb', 'west', 'wood', 'york'],
        5: ['adams', 'baker', 'bates', 'booth', 'brown', 'byrne', 'clark', 'coyle', 'cross', 'dixon', 'doyle',
            'evans', 'floyd', 'gates', 'green', 'hayes', 'hicks', 'irwin', 'jones', 'kelly', 'marlo', 'mills',
            'moore', 'myers', 'noble', 'perry', 'price', 'reese', 'slade', 'smith', 'stone', 'wells', 'young'],
        6: ['abbott', 'barlow', 'baxter', 'benson', 'brooks', 'bryant', 'burton', 'carson', 'clarke', 'conway', 'crosby',
            'dalton', 'fisher', 'foster', 'fowler', 'gibson', 'greene', 'henson', 'hughes', 'keller', 'lowell', 'miller',
            'morris', 'murphy', 'parker', 'porter', 'powers', 'ramsey', 'reeves', 'simons', 'sutton', 'walker', 'walton'],
        7: ['baldwin', 'barrett', 'bennett', 'carroll', 'chapman', 'collins', 'dawkins', 'dunford', 'edwards', 'ellison', 'fleming',
            'garrett', 'gilmore', 'griffin', 'hancock', 'harwood', 'higgins', 'hodgson', 'holland', 'jenkins', 'manning', 'martins',
            'parsons', 'pollard', 'presley', 'roberts', 'shelton', 'simmons', 'thomson', 'watkins', 'webster', 'wheeler', 'whitley'],
        8: ['ashcroft', 'bancroft', 'beckwith', 'bradshaw', 'carlisle', 'chambers', 'crawford', 'danforth', 'eastwood', 'fletcher', 'hardwick',
            'hargrove', 'harrigan', 'hastings', 'johnston', 'kingsley', 'kirkland', 'langford', 'lockhart', 'lockwood', 'mcdonald', 'mcmillan',
            'merriman', 'montague', 'newberry', 'nicholls', 'sinclair', 'sterling', 'tolliver', 'westcott', 'whitaker', 'winfield', 'woodruff'],
        9: ['ainsworth', 'armstrong', 'bellinger', 'blackburn', 'blackwell', 'cavanaugh', 'covington', 'davenport', 'everstone', 'fairchild', 'haverford',
            'hollister', 'kingsford', 'langstaff', 'middleton', 'northcott', 'pemberton', 'radcliffe', 'rodriguez', 'rosenthal', 'stanfield', 'templeton',
            'thornbury', 'treadwell', 'underwood', 'wadsworth', 'waterford', 'weatherly', 'westbrook', 'westerman', 'wetherell', 'whitfield', 'winterson'],
        10: ['applewhite', 'blackstone', 'carmichael', 'carrington', 'cornwallis', 'cunningham', 'eastbourne', 'everingham', 'farnsworth', 'fitzgerald', 'gillingham',
             'greenfield', 'harrington', 'haverstock', 'huntington', 'kensington', 'livingston', 'manningham', 'mcallister', 'merrifield', 'montgomery', 'pennington',
             'rutherford', 'southworth', 'stansfield', 'sutherland', 'vanderbilt', 'wainwright', 'weatherall', 'wellington', 'wilmington', 'winchester', 'wooldridge']}
    
    minLetters = min(min(boys.keys()), min(girls.keys()), min(last_names.keys())) # Selects smallest length among the three variables
    maxLetters = max(max(boys.keys()), max(girls.keys()), max(last_names.keys())) # Selects biggest length among the three variables

    boyMinLetters = min(boys.keys())
    boyMaxLetters = max(boys.keys())
    girlMinLetters = min(girls.keys())
    girlMaxLetters = max(girls.keys())
    lastMinLetters = min(last_names.keys())
    lastMaxLetters = max(last_names.keys())

# ------------------------
#    END OF NAME SECTOR
# ------------------------


# ------------------------
#   START OF RAND SECTOR
# ------------------------

class rand:
    def dice(maximum):
        return random.randint(1, maximum)

    def coin():
        return random.choice(["heads", "tails"])

    def bool():
        return random.choice([True, False])

    def multiDice(amount, maximum):
        results = []
        while len(results) != amount:
            results.append(rand.dice(maximum))
        return results

    def multiDiceTotal(amount, maximum):
        return sum(rand.multiDice(amount, maximum))

    def diceAdvantage(amount, maximum):
        return max(rand.multiDice(amount, maximum))

    def diceDisadvantage(amount, maximum):
        return min(rand.multiDice(amount, maximum))

    def modifiers(modifiers, amount):
        return random.sample(list(modifiers.keys()), amount)

    def roulette():
        numbers = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
        number = random.randint(0, 36)
        if number == 0:
            colour = "green"
        elif number in numbers:
            colour = "red"
        else:
            colour = "black"
        return colour, number

    def playingCard():
        suits = ["hearts", "diamonds", "clubs", "spades"]
        ranks = ["a", "2", "3", "4", "5", "6", "7", "8", "9", "10", "jack", "queen", "king"]
        suit = random.choice(suits)
        rank = random.choice(ranks)
        return suit, rank

# ------------------------
#    END OF RAND SECTOR
# ------------------------


# --------------------------
#   START OF NUMBER SECTOR
# --------------------------

class number:
    def suffixGenerator(number):
        if type(number) is not int:
            print("Please ensure that number is an int")
            return ""
        number = f"{number}"
        if number[-1] == "1":
            if len(number) > 1:
                if number[-2] == "1":
                    temp = "th"
                else:
                    temp = "st"
            else:
                temp = "st"
        elif number[-1] == "2":
            if len(number) > 1:
                if number[-2] == "1":
                    temp = "th"
                else:
                    temp = "nd"
            else:
                temp = "nd"
        elif number[-1] == "3":
            if len(number) > 1:
                if number[-2] == "1":
                    temp = "th"
                else:
                    temp = "rd"
            else:
                temp = "rd"
        else:
            temp = "th"
        return temp

    def commas(number):
        if type(number) is not int:
            print("Please ensure that number is an int.")
            return number
        num = []
        for numb in f"{number}":
            num.append(numb)
        for i in range(len(num) - 3, 0, -3):
            num.insert(i, ",")
        temp = ""
        for numb in num:
            temp = f"{temp}{numb}"
        return temp

    def calculatePercentage(part, whole, roundTo):
        if type(part) is not float and type(part) is not int:
            print("Please ensure that part is a float or an int.")
            return "ERROR"
        if part < 0:
            print("Please ensure that part is greater than 0.")
            return "ERROR"
        if type(whole) is not float and type(whole) is not int:
            print("Please ensure that whole is a float or an int.")
            return "ERROR"
        if whole < 0:
            print("Please ensure that whole is greater than 0.")
            return "ERROR"
        if type(roundTo) is not int:
            print("Please ensure that roundTo is an int.")
            return "ERROR"
        if whole == 0:
            print("Please ensure that whole is not 0.")
            return "ERROR"
        percentage = (part / whole) * 100
        percentage = round(percentage, roundTo)
        if roundTo == 0:
            percentage = int(percentage)
        return percentage

    def calculateAverage(sumOfValues, numberOfValues, roundTo):
        if type(sumOfValues) is not int:
            print("Please ensure that sumOfValues is an int.")
            return "ERROR"
        if type(numberOfValues) is not int:
            print("Please ensure that numberOfValues is an int.")
            return "ERROR"
        if type(roundTo) is not int:
            print("Please ensure that roundTo is an int.")
            return "ERROR"
        if numberOfValues < 1:
            print("Please ensure that numberOfValues is more than 0")
            return "ERROR"
        average = sumOfValues / numberOfValues
        average = round(average, roundTo)
        if roundTo == 0:
            average = int(average)
        return average

    def clamp(num, minimum, maximum):
        if type(num) is not float and type(num) is not int:
            print("Please ensure that num is a float or int.")
            return num
        if type(minimum) is not float and type(minimum) is not int:
            print("Please ensure that minimum is a float or int.")
            return num
        if type(maximum) is not float and type(maximum) is not int:
            print("Please ensure that maximum is a float or int.")
            return num
        if num < minimum:
            return minimum
        if num > maximum:
            return maximum
        return num

    def roman(num):
        if type(num) is not int:
            print("Please ensure that num is an int.")
            return ""
        if num < 1:
            print("Please ensure that num is bigger than 0.")
            return ""
        elif num > 3999:
            print("Please ensure that num is 3,999 or less.")
            print("(that is the max for roman numerals)")
            return ""
        roman_ = ""
        while True:
            if num == 0:
                break
            else:
                for temp in number.romans:
                    if num >= temp:
                        roman_ = f"{roman_}{number.romans[temp]}"
                        num -= temp
                        break
        return roman_


    romans = {
        1000: 'M',
        900: 'CM',
        500: 'D',
        400: 'CD',
        100: 'C',
        90: 'XC',
        50: 'L',
        40: 'XL',
        10: 'X',
        9: 'IX',
        5: 'V',
        4: 'IV',
        1: 'I'
    }

# --------------------------
#    END OF NUMBER SECTOR
# --------------------------


# ------------------------
#   START OF TEXT SECTOR
# ------------------------

class text:
    def a_an(text):
        vowelSound = tuple([ # needs to start with "an"
            'hour', 'honour', 'honor', 'mri', 'fbi', 'heir'
        ])
        consanantSound = tuple([ # needs to start with "a"
            'uni', 'use', 'euro', 'one', 'once', 'ufo', 'ewe'
        ])
        if type(text) is not str:
            print("Please ensure that text is a str.")
            return "a"
        if len(text) < 1:
            print("Please ensure that there is something in text.")
            return "a"
        if text.lower().startswith(vowelSound):
            return "an"
        elif text.lower().startswith(consanantSound):
            return "a"
        elif text.lower()[0] in ['a', 'e', 'i', 'o', 'u']:
            return "an"
        else:
            return "a"

    def initials(text):
        if type(text) is not str:
            print("Please ensure that text is a str.")
            return "ERROR"
        temp = ""
        text = text.split(" ")
        for letter in text:
            temp += letter[0]
        return temp.upper()

    def format(intext, colour, formatting):
        if type(intext) is not str:
            print("Please ensure that text is a str.")
            return "ERROR"
        if type(colour) is not str and colour is not None:
            print("Please ensure that colour is a str or None.")
            return "ERROR"
        if type(formatting) is not list:
            print("Please ensure that formatting is a list.")
            return "ERROR"
        formatting = lists.clearDuplicates(formatting)
        for format_ in formatting:
            if type(format_) is not str:
                print("Please ensure that everything in formatting is a str.")
        if colour is not None and colour.lower() not in text.colours.keys():
            print(f"Please ensure that colour is one of the following:")
            print(list(text.colours.keys()))
            return "ERROR"
        for format_ in formatting:
            if format_.lower() not in text.formats.keys():
                print(f"Please ensure that formatting is one of the following:")
                print(list(text.formats.keys()))
                return "ERROR"
        if colour is None:
            colour = "None"
        temp = f"{text.colours[colour.lower()]}"
        for format_ in formatting:
            temp = f"{temp}{text.formats[format_.lower()]}"
        temp = f"{temp}{intext}\033[0m"
        return temp

    def extraLetter(desired, actual):
        if type(desired) is not str:
            print("Please ensure that desired is a str.")
            return False
        if type(actual) is not str:
            print("Please ensure that actual is a str.")
            return False
        errors = text.extraLetterList(desired)
        if actual in errors:
            return True
        else:
            return False
        
    def extraLetterList(desired):
        if type(desired) is not str:
            print("Please ensure that desired is a str.")
            return []
        errors = [desired]
        for i in range(len(desired)):
            errors.append(f"{desired[:i]}{desired[i]}{desired[i:]}")
        for i in range(len(desired)):
            errors.append(f"{desired[:i]}{desired[i + 1:]}")
        return lists.clearDuplicates(errors)

    # debug functions from here
    def devFormat():
        # temp = [["FORMATS      "], ""]
        # for colour in text.colours.keys():
        #     temp[0].append(f"{colour.upper()}      ")
        # for item in temp[0]:
        #     temp[1] = f"{temp[1]}{item}"
        # print(temp[1])
        # for format_ in text.formats.keys():
        #     temp = f"{format_.upper()}      "
        #     for colour in text.colours.keys():
        #         print(f"{temp}a")
        #         # temp = f"{temp}{text.format('TEXT', colour, [format_])}      " # chat gpt is trying to help me, i just dont want to do the better way
        print(f"FORMATS           BLACK        RED          GREEN        YELLOW          BLUE         MAGENTA         CYAN         WHITE")
        for format_ in text.formats:
            format_name = format_.ljust(max(len(f"{text.formats}") for format_ in text.formats) + 18)
            print(f"{format_name.upper()}              {text.format('TEXT', 'black', [format_])}         {text.format('TEXT', 'red', [format_])}         {text.format('TEXT', 'green', [format_])}         {text.format('TEXT', 'yellow', [format_])}            {text.format('TEXT', 'blue', [format_])}         {text.format('TEXT', 'magenta', [format_])}            {text.format('TEXT', 'cyan', [format_])}         {text.format('TEXT', 'white', [format_])}")
        # print(f"DIM               {text.format('TEXT', 'black', [format_])}         {text.format('TEXT', 'red', ['dim'])}         {text.format('TEXT', 'green', ['dim'])}         {text.format('TEXT', 'yellow', ['dim'])}            {text.format('TEXT', 'blue', ['dim'])}         {text.format('TEXT', 'magenta', ['dim'])}            {text.format('TEXT', 'cyan', ['dim'])}         {text.format('TEXT', 'white', ['dim'])}")
        # print(f"ITALIC            {text.format('TEXT', 'black', ['italic'])}         {text.format('TEXT', 'red', ['italic'])}         {text.format('TEXT', 'green', ['italic'])}         {text.format('TEXT', 'yellow', ['italic'])}            {text.format('TEXT', 'blue', ['italic'])}         {text.format('TEXT', 'magenta', ['italic'])}            {text.format('TEXT', 'cyan', ['italic'])}         {text.format('TEXT', 'white', ['italic'])}")
        # print(f"UNDERLINE         {text.format('TEXT', 'black', ['underline'])}         {text.format('TEXT', 'red', ['underline'])}         {text.format('TEXT', 'green', ['underline'])}         {text.format('TEXT', 'yellow', ['underline'])}            {text.format('TEXT', 'blue', ['underline'])}         {text.format('TEXT', 'magenta', ['underline'])}            {text.format('TEXT', 'cyan', ['underline'])}         {text.format('TEXT', 'white', ['underline'])}")
        # print(f"STRIKETHROUGH     {text.format('TEXT', 'black', ['strikethrough'])}         {text.format('TEXT', 'red', ['strikethrough'])}         {text.format('TEXT', 'green', ['strikethrough'])}         {text.format('TEXT', 'yellow', ['strikethrough'])}            {text.format('TEXT', 'blue', ['strikethrough'])}         {text.format('TEXT', 'magenta', ['strikethrough'])}            {text.format('TEXT', 'cyan', ['strikethrough'])}         {text.format('TEXT', 'white', ['strikethrough'])}")

    def test_a_an():
        print("Type any word to test the an/a detector")
        while True:
            word = input("> ")
            print(f"{text.a_an(word).title()} {word}.\n")
    
    colours = {
        "black": "\033[30m",
        "red": "\033[31m",
        "green": "\033[32m",
        "yellow": "\033[33m",
        "blue": "\033[34m",
        "magenta": "\033[35m",
        "cyan": "\033[36m",
        "white": "\033[37m",
        "none": ""
    }
    formats = {
        "bold": "\033[1m",
        "dim": "\033[2m",
        "italic": "\033[3m",
        "underline": "\033[4m",
        "strikethrough": "\033[9m"
    }
# ------------------------
#    END OF TEXT SECTOR
# ------------------------


# -------------------------
#   START OF LISTS SECTOR
# -------------------------

class lists:
    def clearDuplicates(items):
        if type(items) is not list:
            print("Please ensure that items is a list.")
            return items
        temp = []
        for item in items:
            if item not in temp:
                temp.append(item)
        return temp

    def splitList(items, groupSize):
        if type(items) is not list:
            print("Please ensure that items is a list.")
            return items
        if type(groupSize) is not int:
            print("Please ensure that groupSize is an int.")
            return items
        if groupSize <= 0:
            print("Please ensure that groupSize is bigger than 0")
            return items
        temp = [[], []]
        for item in items:
            if len(temp[0]) == groupSize:
                temp[1].append(temp[0])
                temp[0] = []
            temp[0].append(item)
        temp[1].append(temp[0])
        return temp[1]

    def flattenList(items):
        if type(items) is not list:
            print("Please ensure that items is a list.")
            return items
        for item in items:
            if type(item) is not list:
                print("Please ensure that everything in items is a list")
                return items
        temp = []
        for item in items:
            temp = temp + item
        return temp

    alphabet = [
        'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
        'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
    ]
    numbers = [
        '0', '1', '2', '3', '4', '5', '6', '7', '8', '9'
    ]
    symbols = [
        '!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '.', ',', '?', '/',
        '\\', '|', '{', '}', '[', ']', '<', '>', '~', '`', '-', '_', '=', '+'
    ]

    colours = [
        "black", "red", "green", "yellow",
        "blue", "magenta", "cyan", "white"
    ]

    shapes = {
        "1": "monogon",
        "2": "digon",
        "3": "triangle",
        "4": "square",
        "5": "pentagon",
        "6": "hexagon",
        "7": "heptagon",
        "8": "octagon",
        "9": "nonagon",
        "10": "decagon",
        "11": "hendecagon",
        "12": "dodecagon"
    }

    time = {
        "days": [
            "sunday", "monday", "tuesday", "wednesday",
            "thursday", "friday", "saturday"
        ],
        "lengths": [
            "second", "minute", "hour", "day",
            "week", "month", "year"
        ]
    }

# -------------------------
#    END OF LISTS SECTOR
# -------------------------


# ---------------------------------
#   START OF INPUTHANDLING SECTOR
# ---------------------------------

class inputHandling:
    def y_n():
        while True:
            temp = input("> ")
            if misc.isEmpty(temp):
                print("Please type something.")
            elif temp[0].lower() not in ['y', 'n']:
                print("Please type yes or no.")
            else:
                return temp

    def safeInput(allowed, minLetters, maxLetters):
        if type(allowed) is not list:
            print("Please ensure that allowed is a list.")
            return ""
        if minLetters != False and type(minLetters) is not int:
            print("Please ensure that minLetters is either False or int.")
            return ""
        if maxLetters != False and type(maxLetters) is not int:
            print("Please ensure that maxLetters is either False or int.")
            return ""
        if type(minLetters) is int and type(maxLetters) is int:
            if minLetters > maxLetters:
                minLetters, maxLetters = maxLetters, minLetters
        characters = []
        for item in allowed:
            if type(item) is not str:
                print("Please ensure that everything in allowed is a str.")
                return ""
            if item.lower() not in ['letters', 'numbers', 'symbols', 'spaces']:
                print("Please ensure that everything in allowed is in this list:")
                print("['letters', 'numbers', 'symbols', 'spaces']")
                return ""
            if item.lower() == "letters":
                characters += lists.alphabet
            if item.lower() == "numbers":
                characters += lists.numbers
            if item.lower() == "symbols":
                characters += lists.symbols
            if item.lower() == "spaces":
                characters += " "
        characters = lists.clearDuplicates(characters)
        if misc.isEmpty(characters):
            print("Please ensure that there are conditions for input.")
            return ""
        temp = []
        for item in allowed:
            temp.append(item.lower())
        allowed = lists.clearDuplicates(temp)
        while True:
            temp = input("> ")  
            temp1 = []
            if misc.isEmpty(temp) and minLetters != False:
                temp1.append("no_length")
            elif type(minLetters) is int or type(maxLetters) is int:
                if minLetters == maxLetters and len(temp) != minLetters:
                    temp1.append("wrong_exact")
                elif type(minLetters) is int and len(temp) < minLetters:
                    temp1.append("too_short")
                elif type(maxLetters) is int and len(temp) > maxLetters:
                    temp1.append("too_long")
            if len(temp) > 0:
                for letter in temp:
                    if letter.lower() not in characters:
                        temp1.append("wrong_characters")
            if "wrong_characters" in temp1:
                if len(allowed) == 1:
                    print(f"Please only use {allowed[0]}.")
                elif len(allowed) == 2:
                    print(f"Please only use {allowed[0]} and {allowed[1]}.")
                elif len(allowed) == 3:
                    print(f"Please only use {allowed[0]}, {allowed[1]}, and {allowed[2]}.")
                else:
                    print(f"Please only use {allowed[0]}, {allowed[1]}, {allowed[2]}, and {allowed[3]}.")
            if "no_length" in temp1:
                print("Please type something.")
            if "wrong_exact" in temp1:
                print(f"Please use exactly {minLetters} characters.")
            if "too_short" in temp1:
                print(f"Please {minLetters} or more characters.")
            if "too_long" in temp1:
                print(f"Please {maxLetters} or less characters.")
            if misc.isEmpty(temp1):
                return temp

# ---------------------------------
#    END OF INPUTHANDLING SECTOR
# ---------------------------------
