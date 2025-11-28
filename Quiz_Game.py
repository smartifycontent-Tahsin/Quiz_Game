score= 0
user_input= input("Enter your name,please: ").strip().lower()
user_input= user_input.title()
print(f"Hello,{user_input}!")
print("Now we play a game where we ask you 3 questions.Each of the right answer gives you 1 point.At last we show your total score and give compliment about your general knowledge.")
input("If you ready for the game,please press enter button.")
ques1= input("What is the name of our national flower? ").strip().lower()
if ques1=="water lily":
    print("Correct!\n")
    score+=1
else:
    print("Wrong!\n")
    input("Press enter to continue.")
ques2= input("What is the name of the capital of Bangladesh? ").strip().lower()
if ques2=="dhaka":
    print("Correct!\n")
    score+=1
else:
    print("Wrong!\n")
    input("Press enter to continue.")
ques3= input("What is the name of the longest natural sea beach in the world? ").strip().lower()
if ques3=="cox's bazar":
    print("Correct!\n")
    score+=1
else:
    print("Wrong!\n")
    input("Press enter to get the result.")
print(f"Thank you for playing! Your score is: {score}")
if score>=2:
    print("Your general knowledge is good")
else:
    print("Your general knowledge is poor")