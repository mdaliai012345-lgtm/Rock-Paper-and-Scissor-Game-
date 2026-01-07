import random
dic = {"P": 1,"R": -1,"S": 0}
revdic = { 1 : "PAPER",-1 : "ROCK",0 :"SCISSORS" }
YOU = input("ENTER YOUR CHOICE : ")
you = dic[YOU]
computer = random.choice([-1,1,0])
print(f"You chose {revdic[you]}\n Computer chose {revdic[computer]}")
if(computer == you):
    print("DRAW")
else:
    if(computer == -1 and you == 1):
        print("YOU WIN")
    elif(computer == -1 and you == 0):
        print("YOU LOSE!")
    elif(computer == 1 and you == -1):
        print("YOU LOSE!")
    elif(computer == 1 and you == 0):
        print("YOU WIN")
    elif(computer == 0 and you == -1):
        print("YOU WIN")
    elif(computer == 0 and you == 1):
        print("YOU LOSE!")
    else:
        print("INVALID")
    