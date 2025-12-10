with open("HighScore.dat") as file:
    while True:
        scoreEasy = int(file.readline())
        scoreMedium = int(file.readline())
        scoreHard = int(file.readline())
        if not file.readline(): break # EOF


print(scoreEasy)
print(scoreMedium)
print(scoreHard)

if(  )
