# Made by Robo, thanks for checking this out!

import subprocess
import random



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
        return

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
                    print(safe_gender)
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
            return ['ERROR']
        if type(maxLetters) is not int:
            print("Please ensure that maxLetters is an int.")
            return ['ERROR']
        if type(minLetters) is int and type(maxLetters) is int:
            if minLetters > maxLetters:
                minLetters, maxLetters = maxLetters, minLetters
            temp = []
            for key in names.boys.keys():
                if key >= minLetters and key <= maxLetters:
                    temp += names.boys[key]
            return temp

    def girlNames(minLetters, maxLetters):
        if type(minLetters) is not int:
            print("Please ensure that minLetters is an int.")
            return ['ERROR']
        if type(maxLetters) is not int:
            print("Please ensure that maxLetters is an int.")
            return ['ERROR']
        if type(minLetters) is int and type(maxLetters) is int:
            if minLetters > maxLetters:
                minLetters, maxLetters = maxLetters, minLetters
            temp = []
            for key in names.girls.keys():
                if key >= minLetters and key <= maxLetters:
                    temp += names.girls[key]
            return temp

    def allNames(minLetters, maxLetters):
        boy_names = names.boyNames(minLetters, maxLetters)
        girl_names = names.girlNames(minLetters, maxLetters)
        return boy_names + girl_names # Combines both lists into one

    def lastNames(minLetters, maxLetters):
        if type(minLetters) is not int:
            print("Please ensure that minLetters is an int.")
            return ['ERROR']
        if type(maxLetters) is not int:
            print("Please ensure that maxLetters is an int.")
            return ['ERROR']
        if type(minLetters) is int and type(maxLetters) is int:
            if minLetters > maxLetters:
                minLetters, maxLetters = maxLetters, minLetters
            temp = []
            for key in names.last_names.keys():
                if key >= minLetters and key <= maxLetters:
                    temp += names.last_names[key]
            return temp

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
        totalNames = len(names.generateNames(['boy', 'girl'], names.minLetters['general'], names.maxLetters['general']))
        totalNames = totalNames * len(names.generateNames(['last names'], names.minLetters['general'], names.maxLetters['general']))
        print(f"There are currently {number.commas(totalNames)} possible first + last name combinations.")
        for type_ in ['boy', 'girl', 'last']:
            temp = len(names.generateNames([type_, 'keep_duplicates'], names.minLetters[type_], names.maxLetters[type_]))
            average = number.calculateAverage(temp, names.maxLetters[type_] - names.minLetters[type_] + 1, 1)
            print(f"There is an average of {average} {type_} names per length with a minimum of {names.minLetters[type_]} letters and maximum of {names.maxLetters[type_]} letters.")
        print()
        print(text.format("Letter counts", None, ['underline']))
        temp = True
        for i in range(names.minLetters['general'], names.maxLetters['general'] + 1):
            names_ = names.generateNames(['boy', 'girl', 'last'], i, i)
            boy_names = names.generateNames(['boy'], i, i)
            girl_names = names.generateNames(['girl'], i, i)
            for name in names_:
                if len(name) != i:
                    if name in boy_names:
                        print(f"Wrong name: {name}, length: {len(name)}, should be: {i}, type: boy")
                    elif name in girl_names:
                        print(f"Wrong name: {name}, length: {len(name)}, should be: {i}, type: girl")
                    else:
                        print(f"Wrong name: {name}, length: {len(name)}, should be: {i}, type: last name")
                    temp = False
        if temp:
            print("There were no wrong letter counts.")
        print()
        print(text.format("Duplicates", None, ['underline']))
        temp = True
        names_ = names.generateNames(['boy', 'girl', 'last', 'keep_duplicates'], names.minLetters['general'], names.maxLetters['general'])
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
        for type_ in ['boy', 'girl', 'last']:
            for length in range(names.minLetters[type_], names.maxLetters[type_] + 1):
                names_ = sorted(names.generateNames([type_], length, length))
                print()
                for name in range(0, len(names_), perLine):
                    temp = f"{names_[name:name + perLine]}"
                    temp = f"{temp[1:]}"
                    temp = f"{temp[:-1]}"
                    input(temp)
                    misc.copyToClipboard(temp)

    def addNew():
        usingChatGPT = False
        print("Are you using ChatGPT to generate the names?")
        temp = inputHandling.y_n()
        if temp.lower()[0] == "y":
            usingChatGPT = True
        if usingChatGPT:
            print("Send this to ChatGPT (auto-copied to clipboard, change the numbers as you want):")
            temp = "Please generate me 1 name of each letter length of these types:\n"
            temp = f"{temp}Boy names between {names.minLetters['boy']} and {names.maxLetters['boy']}\n"
            temp = f"{temp}Girl names between {names.minLetters['girl']} and {names.maxLetters['girl']}\n"
            temp = f"{temp}Last names between {names.minLetters['last']} and {names.maxLetters['last']}"
            misc.copyToClipboard(temp)
            print(temp)
            print("Use these codes if you don't like the name suggested:")
            print("If the name is too short, type all Q")
            print("If the name is too long, type all W")
            print("If you just don't like the name, type all E")
        newNames = {"boy": {}, "girl": {}, "last": {}}
        for type_ in ['boy', 'girl', 'last']:
            for length in range(names.minLetters[type_], names.maxLetters[type_] + 1):
                print(f"{type_.title()} {length} letter names")
                currentNames = names.generateNames([type_], length, length)
                while True:
                    temp = inputHandling.safeInput(['letters'], length, length)
                    if temp.lower() not in currentNames:
                        newNames[type_][length] = temp.lower()
                        break
                    else:
                        print("Already in.")
        temp = False
        for type_ in ['boy', 'girl', 'last']:
            for length in newNames[type_]:
                if newNames[type_][length] == "q" * len(newNames[type_][length]):
                    temp = True
                elif newNames[type_][length] == "w" * len(newNames[type_][length]):
                    temp = True
                elif newNames[type_][length] == "e" * len(newNames[type_][length]):
                    temp = True
        if temp and usingChatGPT:
            print("(copy + paste this into ChatGPT dialogue box)")
            print("Key:\nQ: too short\tW: too long\tE: I just don't like")
            print(newNames)
            return
        for type_ in ['boy', 'girl', 'last']:
            for length in range(names.minLetters[type_], names.maxLetters[type_] + 1):
                if type_ == "boy":
                    names.boys[length].append(newNames[type_][length])
                elif type_ == "girl":
                    names.girls[length].append(newNames[type_][length])
                else:
                    names.last_names[length].append(newNames[type_][length])
        print()
        names.sortNames()
        print()
        names.checkNames()

    boys = {
        3: ['abe', 'ace', 'asa', 'ash', 'ben', 'cal', 'cam', 'dan', 'don', 'ean', 'eli',
            'gus', 'hal', 'ian', 'ike', 'ira', 'jay', 'jim', 'joe', 'jon', 'kai', 'ken',
            'lee', 'leo', 'lev', 'mac', 'max', 'moe', 'ned', 'raf', 'ray', 'rex', 'rob',
            'ron', 'roy', 'sam', 'sol', 'ted', 'tim', 'tod', 'tom', 'tye', 'van', 'zac'],
        4: ['adam', 'alan', 'alex', 'amos', 'arlo', 'brad', 'carl', 'cody', 'cole', 'dean', 'drew',
            'enzo', 'eric', 'ewan', 'ezra', 'finn', 'gary', 'hank', 'hugo', 'ivan', 'jack', 'jett',
            'joel', 'josh', 'jude', 'kurt', 'kyle', 'lars', 'levi', 'liam', 'luke', 'mark', 'matt',
            'neil', 'noah', 'otis', 'otto', 'owen', 'paul', 'ryan', 'sean', 'theo', 'troy', 'wade'],
        5: ['aaron', 'asher', 'blake', 'brent', 'bruno', 'caleb', 'clive', 'cyrus', 'dario', 'david', 'dylan',
            'elias', 'ellis', 'elton', 'ethan', 'felix', 'gavin', 'grant', 'harry', 'henry', 'howie', 'irvin',
            'james', 'jason', 'kevin', 'lewis', 'lloyd', 'logan', 'lucas', 'lukas', 'marco', 'mason', 'mateo',
            'miles', 'nolan', 'oscar', 'peter', 'quinn', 'reece', 'rhett', 'ruben', 'ryder', 'wayne', 'zayne'],
        6: ['adrian', 'albert', 'alfred', 'andrew', 'archer', 'arthur', 'braden', 'callum', 'carlos', 'conrad', 'damien',
            'daniel', 'darren', 'dennis', 'donald', 'duncan', 'edward', 'emmett', 'eugene', 'gareth', 'george', 'gordon',
            'graham', 'harvey', 'howard', 'howell', 'hunter', 'jasper', 'jeremy', 'johnny', 'leonel', 'martin', 'martyn',
            'marvin', 'morgan', 'nathan', 'oliver', 'oswald', 'philip', 'rupert', 'samuel', 'steven', 'walter', 'wilbur'],
        7: ['abraham', 'aldrich', 'anthony', 'bradley', 'brandon', 'cameron', 'cedrick', 'chester', 'clifton', 'desmond', 'dominic',
            'douglas', 'elliott', 'emerson', 'everett', 'forrest', 'freddie', 'gabriel', 'gilbert', 'gregory', 'harland', 'kenneth',
            'leonard', 'lincoln', 'lorenzo', 'malachi', 'malcolm', 'matthew', 'merritt', 'michael', 'orlando', 'patrick', 'quentin',
            'randall', 'richard', 'roberto', 'spencer', 'stanley', 'terence', 'tristan', 'vincent', 'wallace', 'wilfred', 'zachary'],
        8: ['alastair', 'algernon', 'anderson', 'augustus', 'benedict', 'benjamin', 'bernardo', 'bradford', 'bramwell', 'bromwell', 'callahan',
            'clarence', 'columbus', 'courtney', 'dominick', 'emmanuel', 'franklin', 'frederic', 'fredrick', 'geoffrey', 'gilberto', 'harrison',
            'ignatius', 'jeremiah', 'jonathan', 'lawernce', 'leighton', 'leonardo', 'marshall', 'matthais', 'mitchell', 'nicholas', 'octavian',
            'octavius', 'percival', 'reginald', 'roderick', 'santiago', 'sheridan', 'sullivan', 'terrence', 'thaddeus', 'theodore', 'vincenzo'],
        9: ['alexander', 'alexandre', 'archibald', 'augustine', 'aureliano', 'balthazar', 'cassander', 'christian', 'christoph', 'cleveland', 'cornelius',
            'demetrius', 'demitrius', 'dominique', 'donatello', 'ellington', 'evangelos', 'feliciano', 'ferdinand', 'florentin', 'francisco', 'frederick',
            'frederico', 'guillermo', 'isidorius', 'jefferson', 'johnathan', 'lafayette', 'leopoldus', 'marcellus', 'maximiano', 'nathanael', 'nathaniel',
            'nicodemus', 'peregrine', 'salvatore', 'sebastian', 'sebastien', 'theodoric', 'timotheus', 'valentino', 'wenceslas', 'zachariah', 'zacharias']}
    girls = {
        3: ['ada', 'amy', 'ana', 'ane', 'ann', 'ari', 'ava', 'bea', 'bev', 'bia', 'dot',
            'emi', 'eva', 'eve', 'fay', 'flo', 'gia', 'ida', 'ina', 'ivy', 'jen', 'joy',
            'kim', 'kit', 'lea', 'liv', 'liz', 'lou', 'may', 'meg', 'mia', 'mya', 'nia',
            'ora', 'pam', 'rae', 'ren', 'ria', 'sia', 'sky', 'sue', 'una', 'val', 'zoe'],
        4: ['alma', 'anna', 'aria', 'barb', 'beth', 'cleo', 'cora', 'dawn', 'dora', 'ella', 'elle',
            'emma', 'erin', 'esme', 'etta', 'faye', 'gina', 'gwen', 'hope', 'inez', 'irie', 'iris',
            'jade', 'jane', 'jill', 'joan', 'kate', 'lara', 'lena', 'lily', 'luna', 'maya', 'mila',
            'nina', 'nora', 'rose', 'ruby', 'ruth', 'sala', 'sara', 'tara', 'thea', 'vera', 'zoey'],
        5: ['alice', 'amber', 'betty', 'carol', 'chloe', 'clara', 'daisy', 'della', 'diane', 'edith', 'elena',
            'elise', 'eliza', 'ellie', 'emily', 'emmie', 'faith', 'flora', 'freya', 'goldy', 'grace', 'helen',
            'irene', 'janet', 'julia', 'karen', 'keira', 'laura', 'layla', 'lucia', 'maeve', 'maren', 'misty',
            'molly', 'nadia', 'naomi', 'nella', 'paige', 'pippa', 'sally', 'sarah', 'tessa', 'tiana', 'wendy'],
        6: ['alicia', 'amelia', 'audrey', 'brenda', 'bretta', 'camila', 'carmen', 'cecily', 'celina', 'celine', 'claire',
            'danika', 'denise', 'elaina', 'elodie', 'esther', 'evelyn', 'gloria', 'hannah', 'janice', 'joanne', 'jolene',
            'kendra', 'lauren', 'lilith', 'louisa', 'madlyn', 'marina', 'marion', 'maxine', 'melody', 'miriam', 'nicole',
            'phoebe', 'rachel', 'sandra', 'sheema', 'shelby', 'sienna', 'sophie', 'summer', 'sylvia', 'violet', 'willow'],
        7: ['abigail', 'adeline', 'aleanor', 'annabel', 'brianna', 'bridget', 'cambria', 'camille', 'candice', 'celeste', 'corinne',
            'delilah', 'eleanor', 'estelle', 'evelina', 'gillian', 'isadora', 'jasmine', 'jessica', 'kaitlyn', 'loretta', 'lucinda',
            'mallory', 'maribel', 'marilyn', 'marissa', 'matilda', 'melanie', 'monique', 'natasha', 'ophelia', 'phoenix', 'rachell',
            'rebecca', 'rosalie', 'rosalyn', 'rosanna', 'roselyn', 'sabrina', 'shelley', 'synthia', 'tabitha', 'theresa', 'vanessa'],
        8: ['adelaide', 'angelica', 'angelina', 'annalise', 'arabella', 'beatrice', 'brooklyn', 'camellia', 'caroline', 'celestia', 'charlene',
            'clarissa', 'cordelia', 'cornelia', 'danielle', 'delielle', 'delphine', 'dorothea', 'emmeline', 'florence', 'francine', 'georgina',
            'glendora', 'harriett', 'isabelle', 'juliette', 'kathleen', 'lorraine', 'lucienne', 'madeline', 'magnolia', 'marianne', 'marietta',
            'marigold', 'meredith', 'penelope', 'rosalind', 'rosamond', 'rosemary', 'savannah', 'theodora', 'victoria', 'vivienne', 'winifred'],
        9: ['alexandra', 'anastasia', 'angelique', 'annabelle', 'anneliese', 'antonella', 'cassandra', 'catherine', 'celestina', 'celestine', 'charlotte',
            'christina', 'elexandra', 'elizabeth', 'emmabelle', 'francesca', 'francisca', 'gabriella', 'gabrielle', 'genevieve', 'georgiana', 'gwendolyn',
            'henrietta', 'jessamine', 'josephine', 'katherine', 'madeleine', 'magdalena', 'marcelina', 'marceline', 'maribelle', 'melisande', 'mirabelle',
            'nicolette', 'priscilla', 'raffaella', 'rosalinda', 'sarabella', 'seraphina', 'serenella', 'stephanie', 'theodosia', 'valentina', 'veronique']}
    last_names = {
        4: ['bell', 'bush', 'cook', 'dunn', 'dyer', 'ford', 'frye', 'gage', 'gill', 'gove', 'gray',
            'hall', 'hart', 'hays', 'hill', 'hunt', 'hyde', 'kern', 'kerr', 'king', 'knox', 'lane',
            'loft', 'lyon', 'mann', 'moss', 'muir', 'nash', 'page', 'penn', 'pike', 'reed', 'remy',
            'rice', 'ross', 'shaw', 'snow', 'tate', 'voss', 'ward', 'webb', 'west', 'wood', 'york'],
        5: ['adams', 'aslan', 'baker', 'bates', 'blair', 'booth', 'brown', 'burke', 'byrne', 'clark', 'coyle',
            'crane', 'cross', 'dixon', 'dolan', 'doyle', 'drake', 'evans', 'floyd', 'frost', 'gates', 'green',
            'hayes', 'hicks', 'hodge', 'irons', 'irwin', 'jones', 'kelly', 'marlo', 'mills', 'moore', 'myers',
            'noble', 'owens', 'perry', 'price', 'reese', 'slade', 'sloan', 'smith', 'stone', 'wells', 'young'],
        6: ['abbott', 'arnold', 'barker', 'barlow', 'barret', 'baxter', 'benson', 'booker', 'brooks', 'bryant', 'burton',
            'carson', 'clarke', 'conway', 'crosby', 'dalton', 'fisher', 'foster', 'fowler', 'gibson', 'greene', 'henson',
            'hughes', 'huxley', 'jansen', 'keller', 'lowell', 'marlow', 'miller', 'morris', 'morton', 'murphy', 'parker',
            'peters', 'porter', 'powers', 'ramsey', 'reeves', 'savage', 'sawyer', 'simons', 'sutton', 'walker', 'walton'],
        7: ['ashdown', 'ashford', 'baldwin', 'barrett', 'beckett', 'bennett', 'carroll', 'chapman', 'collins', 'crawley', 'dawkins',
            'dunford', 'edwards', 'ellison', 'fleming', 'garnett', 'garrett', 'gilmore', 'griffin', 'hancock', 'harwood', 'higgins',
            'hodgson', 'holland', 'jenkins', 'manning', 'martins', 'merrick', 'parsons', 'pollard', 'presley', 'roberts', 'shelton',
            'sherman', 'simmons', 'thomson', 'tindall', 'watkins', 'webster', 'wheeler', 'whitley', 'windsor', 'winters', 'withers'],
        8: ['ashcroft', 'bancroft', 'beckwith', 'blackett', 'bradbury', 'bradshaw', 'carlisle', 'chadwick', 'chambers', 'clifford', 'crawford',
            'danforth', 'eastwood', 'fletcher', 'hardwick', 'hargrove', 'harrigan', 'hastings', 'hatfield', 'hollings', 'johnston', 'kingsley',
            'kirkland', 'langford', 'lockhart', 'lockwood', 'mcdonald', 'mcmillan', 'merriman', 'montague', 'morrison', 'newberry', 'nicholls',
            'portillo', 'sinclair', 'stanford', 'sterling', 'tolliver', 'westcott', 'wetherby', 'whitaker', 'whitmore', 'winfield', 'woodruff'],
        9: ['ainsworth', 'armstrong', 'beauchamp', 'bellinger', 'blackburn', 'blackmore', 'blackwell', 'blackwood', 'cavanaugh', 'covington', 'davenport',
            'everstone', 'fairchild', 'gerritsen', 'haverford', 'hawthorne', 'henderson', 'hollister', 'kingsford', 'langstaff', 'middleton', 'northcott',
            'pattersen', 'patterson', 'pemberley', 'pemberton', 'radcliffe', 'rodriguez', 'rosenthal', 'stanfield', 'stevenson', 'templeton', 'thornbury',
            'treadwell', 'underwood', 'wadsworth', 'waterford', 'weatherly', 'westbrook', 'westerman', 'wetherell', 'whitfield', 'winterson', 'winterton'],
        10: ['applewhite', 'ashenhurst', 'bellingham', 'bennington', 'blackstone', 'burlington', 'carmichael', 'carrington', 'cattermole', 'cornwallis', 'cranbourne',
             'cunningham', 'eastbourne', 'everingham', 'farnsworth', 'fitzgerald', 'fothergill', 'gillingham', 'greenfield', 'harrington', 'haverstock', 'huntingdon',
             'huntington', 'kensington', 'leonardsen', 'livingston', 'manningham', 'mcallister', 'merrifield', 'montgomery', 'pennington', 'rutherford', 'southworth',
             'spellmeyer', 'stansfield', 'sutherland', 'thornfield', 'vanderbilt', 'wainwright', 'weatherall', 'wellington', 'wilmington', 'winchester', 'wooldridge']}
    
    minLetters = {
        "general": min(min(boys.keys()), min(girls.keys()), min(last_names.keys())),
        "boy": min(boys.keys()),
        "girl": min(girls.keys()),
        "last": min(last_names.keys())
    }
    maxLetters = {
        "general": max(max(boys.keys()), max(girls.keys()), max(last_names.keys())),
        "boy": max(boys.keys()),
        "girl": max(girls.keys()),
        "last": max(last_names.keys())
    }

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
            print("Please ensure that number is an int.")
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

    def romanify(num):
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

    def calculateFactors(num):
        if type(num) is not int:
            print("Please ensure that num is an int.")
            return []
        if num < 1:
            print("Please ensure that num is bigger than 0.")
            return []
        factors = []
        for i in range(num):
            current = i + 1
            if num % current == 0:
                factors.append(current)
        return factors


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
    alphabetUpper = [
        'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
        'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
    ]
    numbers = [
        '0', '1', '2', '3', '4', '5', '6', '7', '8', '9'
    ]
    symbols = [
        '!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '.', ',', '?', '/', ":",
        '\\', '|', '{', '}', '[', ']', '<', '>', '~', '`', '-', '_', '=', '+', "'", '"'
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
                if type(minLetters) is int and type(maxLetters) is int and minLetters == maxLetters and len(temp) != minLetters:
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
names.addNew()
