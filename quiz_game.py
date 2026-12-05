print("welcome to my computer quiz")
playing = input("do you want to play?")
print("okay! lets play :")
score = 0

if playing.upper() != "YES":
    quit()
if playing != "yes":
    quit()

text = "Tim IS Great"
print(text.lower())

answer = input("what does cpu stand for? ")
if answer.lower() == "central processing unit":
    print('correct!')
    score += 1
    score = score + 1
else:
    print("incorrect")


answer = input("what does GPU stand for? ")
if answer.lower() == "graphics processing unit":
    print('correct!')
    score += 1
else:
    print("incorrect")

answer = input("what does RAM stand for? ")
if answer.lower() == "random access memory":
    print('correct!')
    score += 1
else:
    print("incorrect")

answer = input("what does PSU stand for? ")
if answer.lower() == "power supply":
    print('correct!')
    score += 1
else:
    print("incorrect")

print ("you got " + str(score) + "questions correct!")
print ("you got " + str((score /4) * 100) + "%.")



