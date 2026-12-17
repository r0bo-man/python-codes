# 210 each gender (180 last names), 30 each length
# (exactly the same as in toolkit.py)

import random
import subprocess

boys = {
    "3": ['abe', 'ash', 'ben', 'cal', 'cam', 'dan', 'don', 'eli', 'gus', 'hal',
            'ian', 'ike', 'jay', 'jim', 'joe', 'kai', 'ken', 'leo', 'max', 'ned',
            'rex', 'rob', 'ron', 'roy', 'sam', 'ted', 'tim', 'tom', 'wes', 'zac'],
    "4": ['adam', 'alan', 'alex', 'brad', 'cody', 'cole', 'dean', 'drew', 'eric', 'finn',
            'hugo', 'ivan', 'jack', 'josh', 'jude', 'kurt', 'kyle', 'liam', 'luke', 'mark',
            'matt', 'neil', 'noah', 'owen', 'paul', 'ryan', 'sean', 'theo', 'troy', 'wade'],
    "5": ['aaron', 'blake', 'brent', 'caleb', 'clive', 'dylan', 'ellis', 'ethan', 'felix', 'gavin',
            'grant', 'harry', 'henry', 'howie', 'irvin', 'james', 'jason', 'kevin', 'lewis', 'lloyd',
            'logan', 'lucas', 'marco', 'mason', 'nolan', 'oscar', 'peter', 'ryder', 'wayne', 'zayne'],
    "6": ['adrian', 'alfred', 'andrew', 'archer', 'arthur', 'conrad', 'damien', 'daniel', 'darren', 'dennis',
            'edward', 'eugene', 'gareth', 'george', 'gordon', 'harvey', 'howard', 'hunter', 'jasper', 'jeremy',
            'martin', 'martyn', 'marvin', 'morgan', 'nathan', 'oliver', 'philip', 'samuel', 'steven', 'wilbur'],
    "7": ['anthony', 'bradley', 'brandon', 'cameron', 'chester', 'clifton', 'dominic', 'douglas', 'emerson', 'everett',
            'forrest', 'freddie', 'gilbert', 'gregory', 'kenneth', 'leonard', 'lincoln', 'malcolm', 'matthew', 'patrick',
            'randall', 'richard', 'roberto', 'spencer', 'stanley', 'terence', 'tristan', 'wallace', 'wilfred', 'zachary'],
    "8": ['alastair', 'anderson', 'augustus', 'benjamin', 'bernardo', 'bradford', 'callahan', 'clarence', 'columbus', 'courtney',
            'dominick', 'emmanuel', 'franklin', 'geoffrey', 'gilberto', 'harrison', 'ignatius', 'jeremiah', 'jonathan', 'leonardo',
            'marshall', 'matthais', 'nicholas', 'percival', 'reginald', 'roderick', 'terrence', 'thaddeus', 'theodore', 'vincenzo'],
    "9": ['alexander', 'archibald', 'augustine', 'balthazar', 'christoph', 'cleveland', 'cornelius', 'demetrius', 'dominique', 'donatello',
            'ellington', 'evangelos', 'feliciano', 'ferdinand', 'florentin', 'francisco', 'frederick', 'guillermo', 'isidorius', 'jefferson',
            'lafayette', 'maximiano', 'nathanael', 'nathaniel', 'salvatore', 'sebastian', 'timotheus', 'valentino', 'wenceslas', 'zacharias',]}
girls = {
    "3": ['ada', 'amy', 'ana', 'ann', 'ari', 'ava', 'bea', 'bev', 'dot', 'emi',
            'eva', 'eve', 'flo', 'gia', 'ivy', 'jen', 'joy', 'kim', 'lea', 'liz',
            'lou', 'may', 'meg', 'mia', 'pam', 'rae', 'sky', 'sue', 'val', 'zoe'],
    "4": ['anna', 'aria', 'beth', 'cleo', 'cora', 'dawn', 'dora', 'ella', 'emma', 'erin',
            'faye', 'gina', 'gwen', 'hope', 'iris', 'jade', 'jane', 'jill', 'joan', 'kate',
            'lily', 'luna', 'maya', 'nina', 'rose', 'ruby', 'sara', 'tara', 'vera', 'zoey'],
    "5": ['alice', 'amber', 'betty', 'carol', 'chloe', 'clara', 'daisy', 'della', 'edith', 'elise',
            'ellie', 'emily', 'faith', 'flora', 'freya', 'grace', 'helen', 'janet', 'julia', 'karen',
            'keira', 'laura', 'layla', 'lucia', 'molly', 'naomi', 'paige', 'sarah', 'tiana', 'wendy'],
    "6": ['alicia', 'audrey', 'brenda', 'camila', 'carmen', 'celina', 'danika', 'denise', 'elodie', 'evelyn',
            'gloria', 'hannah', 'janice', 'jolene', 'kendra', 'lilith', 'madlyn', 'marina', 'marion', 'maxine',
            'miriam', 'nicole', 'phoebe', 'rachel', 'shelby', 'sienna', 'sophie', 'summer', 'violet', 'willow'],
    "7": ['adeline', 'annabel', 'brianna', 'bridget', 'candice', 'celeste', 'corinne', 'delilah', 'eleanor', 'estelle',
            'gillian', 'isadora', 'jasmine', 'jessica', 'kaitlyn', 'lucinda', 'marissa', 'matilda', 'melanie', 'monique',
            'natasha', 'phoenix', 'rebecca', 'rosalie', 'rosalyn', 'roselyn', 'sabrina', 'shelley', 'theresa', 'vanessa'],
    "8": ['adelaide', 'angelica', 'angelina', 'annalise', 'beatrice', 'camellia', 'caroline', 'celestia', 'charlene', 'cornelia',
            'danielle', 'delphine', 'dorothea', 'francine', 'georgina', 'glendora', 'harriett', 'isabelle', 'juliette', 'kathleen',
            'madeline', 'magnolia', 'marianne', 'meredith', 'penelope', 'rosamond', 'rosemary', 'savannah', 'victoria', 'vivienne'],
    "9": ['alexandra', 'anastasia', 'angelique', 'annabelle', 'cassandra', 'catherine', 'charlotte', 'christina', 'elizabeth', 'francesca',
            'gabriella', 'gabrielle', 'georgiana', 'gwendolyn', 'henrietta', 'jessamine', 'josephine', 'katherine', 'madeleine', 'marceline',
            'maribelle', 'mirabelle', 'nicolette', 'priscilla', 'raffaella', 'rosalinda', 'seraphina', 'stephanie', 'valentina', 'veronique']}
last_names = {
    "4": ['bell', 'bush', 'cook', 'dyer', 'ford', 'gage', 'gill', 'gray', 'hall', 'hart',
            'hays', 'hunt', 'kern', 'king', 'lane', 'loft', 'lyon', 'moss', 'nash', 'pike',
            'reed', 'rice', 'ross', 'shaw', 'snow', 'ward', 'webb', 'west', 'wood', 'york'],
    "5": ['adams', 'baker', 'bates', 'booth', 'brown', 'clark', 'coyle', 'cross', 'dixon', 'doyle',
            'evans', 'floyd', 'gates', 'green', 'hayes', 'hicks', 'jones', 'kelly', 'marlo', 'mills',
            'moore', 'noble', 'perry', 'price', 'reese', 'slade', 'smith', 'stone', 'wells', 'young'],
    "6": ['abbott', 'barlow', 'baxter', 'benson', 'brooks', 'burton', 'carson', 'clarke', 'conway', 'dalton',
            'fisher', 'foster', 'fowler', 'gibson', 'greene', 'henson', 'hughes', 'keller', 'lowell', 'miller',
            'morris', 'murphy', 'parker', 'porter', 'powers', 'ramsey', 'reeves', 'simons', 'walker', 'walton'],
    "7": ['baldwin', 'carroll', 'chapman', 'collins', 'dawkins', 'dunford', 'edwards', 'ellison', 'fleming', 'garrett',
            'griffin', 'hancock', 'harwood', 'higgins', 'hodgson', 'holland', 'jenkins', 'manning', 'martins', 'parsons',
            'pollard', 'presley', 'roberts', 'shelton', 'simmons', 'thomson', 'watkins', 'webster', 'wheeler', 'whitley'],
    "8": ['ashcroft', 'bancroft', 'beckwith', 'bradshaw', 'carlisle', 'chambers', 'crawford', 'danforth', 'eastwood', 'fletcher',
            'hardwick', 'hargrove', 'harrigan', 'johnston', 'kirkland', 'langford', 'lockhart', 'lockwood', 'mcdonald', 'mcmillan',
            'merriman', 'montague', 'nicholls', 'sinclair', 'sterling', 'tolliver', 'westcott', 'whitaker', 'winfield', 'woodruff'],
    "9": ['ainsworth', 'armstrong', 'bellinger', 'blackburn', 'cavanaugh', 'covington', 'davenport', 'ellington', 'haverford', 'hollister',
            'kingsford', 'langstaff', 'middleton', 'northcott', 'pemberton', 'rodriguez', 'rosenthal', 'stanfield', 'templeton', 'thornbury',
            'treadwell', 'underwood', 'wadsworth', 'waterford', 'weatherly', 'westbrook', 'westerman', 'wetherell', 'whitfield', 'winterson']}

minLetters = min(int(min(boys.keys())), int(min(girls.keys())), int(min(last_names.keys()))) # Selects smallest length among the three variables
maxLetters = max(int(max(boys.keys())), int(max(girls.keys())), int(max(last_names.keys()))) # Selects biggest length among the three variables

def boyNames(minLetters, maxLetters):
    if type(minLetters) is not int:
        print("Please ensure that minLetters is an int.")
    if type(maxLetters) is not int:
        print("Please ensure that maxLetters is an int.")
    if type(minLetters) is int and type(maxLetters) is int:
        if minLetters > maxLetters:
            maxLetters, minLetters = minLetters, maxLetters
        temp = []
        for key in boys.keys():
            if int(key) >= minLetters and int(key) <= maxLetters:
                for i in range(len(boys[key])):
                    temp.append(boys[key][i])
        return temp
    return ["ERROR"]

def girlNames(minLetters, maxLetters):
    if type(minLetters) is not int:
        print("Please ensure that minLetters is an int.")
    if type(maxLetters) is not int:
        print("Please ensure that maxLetters is an int.")
    if type(minLetters) is int and type(maxLetters) is int:
        if minLetters > maxLetters:
            maxLetters, minLetters = minLetters, maxLetters
        temp = []
        for key in girls.keys():
            if int(key) >= minLetters and int(key) <= maxLetters:
                for i in range(len(girls[key])):
                    temp.append(girls[key][i])
        return temp
    print("     (toolkit.py - NAME sector)")
    return ["ERROR"]

def allNames(minLetters, maxLetters):
    boy_names = boyNames(minLetters, maxLetters)
    girl_names = girlNames(minLetters, maxLetters)
    return boy_names + girl_names # Combines both lists into one

def lastNames(minLetters, maxLetters):
    if type(minLetters) is not int:
        print("Please ensure that minLetters is an int.")
    if type(maxLetters) is not int:
        print("Please ensure that maxLetters is an int.")
    if type(minLetters) is int and type(maxLetters) is int:
        if minLetters > maxLetters:
            maxLetters, minLetters = minLetters, maxLetters
        temp = []
        for key in last_names.keys():
            if int(key) >= minLetters and int(key) <= maxLetters:
                for i in range(len(last_names[key])):
                    temp.append(last_names[key][i])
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
            temp = [random.choice(boyNames(firstNameMinLetters, firstNameMaxLetters))]
        elif girl and not boy:
            temp = [random.choice(girlNames(firstNameMinLetters, firstNameMaxLetters))]
        else:
            temp = [random.choice(allNames(firstNameMinLetters, firstNameMaxLetters))]
        temp.append(random.choice(lastNames(lastNameMinLetters, lastNameMaxLetters)))
        return temp
    return ['ERROR', 'ERROR']

# debug functions from here
def checkNames():
    print("Checking letter counts")
    temp = True
    for i in range(minLetters, maxLetters + 1):
        names_ = allNames(i, i) + lastNames(i, i)
        for name in names_:
            if len(name) != i:
                if name in boyNames(i, i):
                    print(f"Wrong name: {name}, length: {len(name)}, should be: {i}, type: boy")
                elif name in lastNames(i, i):
                    print(f"Wrong name: {name}, length: {len(name)}, should be: {i}, type: last name")
                else:
                    print(f"Wrong name: {name}, length: {len(name)}, should be: {i}, type: girl")
                temp = False
    if temp:
        print("There were no wrong letter counts.")
    print("Checking duplicates")
    temp = True
    names_ = allNames(minLetters, maxLetters) + lastNames(minLetters, maxLetters)
    tested = []
    for name in names_: # Checks both first and last names for duplicates
        if name in tested:
            print(f"{name} is duplicated.")
            temp = False
        else:
            tested.append(name)
    if temp:
        print("There were no duplicates.")
    print("Checks are done.")

def sortNames():
    names_ = sorted(boyNames(3, 3))
    perLine = 10
    for name in range(0, len(names_), perLine):
        input(names_[name:name + perLine])
        subprocess.run("clip", input=f"{names_[name:name + perLine]}", text=True) # automatically copies to clipboard
