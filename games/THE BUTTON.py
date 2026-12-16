import random
import time

points = 0
generation = []
generationGap = ["  | "] * 9
a = 0
highScore = 0

while True:
    while True:
        tempVariable = random.randint(1, 100)
        if tempVariable <= points:
            break
        else:
            points += 1
        if points > highScore:
            highScore = points
    if len(generation) == 10:
        for i in range(0, 9):
            if len(f"{generation[i]}") == 2:
                generationGap[i] = " | "
        print(f"{generation[0]}{generationGap[0]}{generation[1]}{generationGap[1]}{generation[2]}{generationGap[2]}{generation[3]}{generationGap[3]}{generation[4]}{generationGap[4]}{generation[5]}{generationGap[5]}{generation[6]}{generationGap[6]}{generation[7]}{generationGap[7]}{generation[8]}{generationGap[8]}{generation[9]}\t\t{highScore}")
        tempVariable = 0
        # time.sleep(0.05)
        for i in range(0, 9):
            tempVariable += int(generation[i])
        time.sleep(float(f"0.{tempVariable}{tempVariable}"))
        generation = [points]
        generationGap = ["  | "] * 9
    else:
        generation.append(points)
    points = 0