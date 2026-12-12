import random

random_number=random.randint(1,100)
remaining_attempts=5
your_starting_score=100
attempt_count=0
print("guess a number between 1 and 100")
print(f"your starting score is {your_starting_score}")
while remaining_attempts>0:
    guess=int(input("what is is your guess "))
    if guess<0 or guess>100:
        print("please enter a integer between 1 and 100")
        continue
    if guess==random_number:
        print (f"Congratulations! You guessed the number correctly on your {attempt_count}.attempt")
        print(f"your total score {your_starting_score}")
        break
    elif guess>random_number:
        print("try a smaller integer")
    else:
        print("try a larger integer")
    remaining_attempts-=1
    your_starting_score-=15
    if remaining_attempts>0:
        print(f"your remaing attempts{remaining_attempts}")
        print(f"your score is {your_starting_score}")
    else:
        print("unfortunatels you ran out of your attempts")
        print(f"your score is {your_starting_score}")
        print(f"integer was {random_number}")
