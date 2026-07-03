from random import choice
day = input("what day is today?")
if day == "saturday" or day == "monday" or day == "wednesday" :
    print("today you have an art class , and you need to read english ")
elif day == "sunday" or day == "tuesday" or day == "thursday":
    print("today you need to learn and build a mini project(summer ver)")
else :
    print("today is your rest day ,only need to read book and relax")
motive = input("Do you need motivation to be your best self today?")
give_motive = ["One small step today is a big win tomorrow",
                        "Belive in yourself,you've got this",
                        "Start now future you will thank you",
                        "Be consistent ,not perfect",
                       "The best time to start is now",
                        "Your only limit s the one you refuse to break" ,
                       "Great things take time,keep going"]
if motive == "yes":
    print(choice(give_motive))
else :
    print("Okay,have a wonderful day <3")
