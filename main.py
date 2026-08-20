# Rule based Ai python chat boat

import datetime
import time

name=input("PLEASE ENTER YOUR NAME:")
presentHour= datetime.datetime.now().hour
if 5<= presentHour<= 11:
    print("Good morning", name) 
elif 11<= presentHour<= 17:
    print("Good afternoon", name)
elif 17<= presentHour<= 20:
    print("Good evening", name)
else:
    print("Good night", name)    
        
print("Namaste! Welcome to your buddy Jarves")
print("You can aske me basics questions")

# Chat Boat memory creation [Use dictionary of responses]

responses = {
    "hello":"Hi, welcome sir. How can I help you today?",
    "how are you": " I am very fine what about you",
    "who are you":"I am  a smart ai tool. Your buddy Jarves",
    "motivate me":"Keep going and never look back, Every things have a meaning in life",
    "happy":"I am happy for you too"
}

#Method Function to get response from chat bot 
def responseOfboat(userQuestion):
    userQuestion= userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]
    return "Abhi mujhe nahi ata, I am in learning mode"    
# Take user input

while True:
 userInput= input("Please ask your question sir:")
 reply= responseOfboat(userInput)
 print("Boat responses:", reply)

 if "bye" in userInput.lower():
      break