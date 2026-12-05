Questions = (("How manny elemments are there in periodic table? : ",
              "which is the biggest mammal on the earth",
              "Who is the PM of India",
              "Who is ashique boi of the group"))

Options = (("A. 116","B. 117","C. 118","D. 119"),
           ("A. elephant","B. Giraffe","C. Whale","D. dog"),
           ("A. Pappu", "B. Cycle Vala", "C. Modi", "D.The cockroach"),
           ("A. hass", "B. Avinash", "C. Hardik", "D. lavany"))

answers = ("C", "C", "C", "B", "D")
guesses = []
ques_no = 0
score = 0



for question in Questions:
    print("-"*50)
    print(question)
    for option in Options[ques_no]:
        print(option)

    guess = input("enter (A, B, C, D): ").upper()
    guesses.append(guess)
    if guess == answers[ques_no]:
        score += 1 
        print("correct")
    else:
        print("incorrect!")
        print(f"{answers[ques_no]} is the correct answer")
    ques_no += 1

print(f"Your score is {score} points")