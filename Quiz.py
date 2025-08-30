print("Welcome to my quiz!") 

Playing = input("do you want to start? ")
if Playing.lower() != "yes":
    print("Thank you for visiting us")
    quit()

print(" Enter your personal infomration")
name = input("What's your name ? ") 
age = input("How old are you ? ") 
if age < '18':
    print("Sorry, You are underage!")
    quit() 
print("Okay! Let's start the quiz")
Score = 0
answer = input("what is result of 9+2*2 ? ")
if answer == "13":
    print("great! Let's move to the next question")
    Score += 1
else:
    print("Sorry, that's not correct")

answer = input("what is result of 2**3/4 ? ")
if answer == "2":
    print("great! Let's move to the next question")
    Score += 1
else:
    print("Sorry, that's not correct")

answer = input("Is 3+1**10=30 ? (False or True) ")
if answer.lower() == "false":
    print("great! Let's move to the next question")
    Score += 1
else:
    print("Sorry, that's not correct")

print("what is result of 18/6*10? ")
print("a) 0.43")
print("b) 30")
print("c) 3")
answer= input("Enter your chioce (a/b/c): ")
if answer.lower() == "b":
    print("great! Let's move to your final score")
    Score += 1
else:
    print("Sorry, that's not correct")

print(f"Your final score is {Score} out of 4")
input("Press Enter to exit...")


