print("Welcome to Quiz Program By Pranav. Please Enter Answers in the form of a/b/c/d")
score=0

q1=input("What is the capital of India? (a)Delhi (b)West Bengal (c)Kerala (d)Goa  ")

if q1=="a":
    print("Nice!, You got the right answer.")
    score=score+10
    print("Your Score is",score)
else:
    print("Oops.. The right answer was Delhi")
    score=score-5

q2=input("Who invented the light bulb? (a)Albert Einstien (b)Thomas Alva Edison (c)Isaac Newton (d)John McCarthy  ")

if q2=="b":
    print("Nice!, You got the right answer.")
    score=score+10
else:
    print("Oops.. The right answer was Thomas Alva Edison.")
    score=score-5
print("Your Score is",score)

q3=input("Who discovered gravity? (a)John McCarthy (b)Isaac Newton (c)Thomas Alva Edison (d)Albert Einstien  ")

if q3=="b":
    print("Nice!, You got the right answer.")
    score=score+10
else:
    print("Oops.. The right answer was Isaac Newton.")
    score=score-5
print("Your Score is",score)

q4=input("Which planet is known as the 'Red Planet'?(a) Venus (b) Earth (c) Mars (d) Jupiter  ")

if q4=="c":
    print("Nice!, You got the right answer.")
    score=score+10
else:
    print("Oops.. The right answer was Mars.")
    score=score-5
print("Your Score is",score)

q5=input("What is the process by which plants convert sunlight into energy? (a) Respiration (b) Oxidation (c) Photosynthesis (d) Evolution  ")

if q5=="c":
    print("Nice!, You got the right answer.")
    score=score+10
else:
    print("Oops.. The right answer was Photosynthesis.")
    score=score-5
print("Your Score is",score)

print("YOUR FINAL SCORE IS....",score,"/ 50")