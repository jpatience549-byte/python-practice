name = input("What is your name? ")
time_of_day = input("What time of the day is it? (morning, afternoon, evening, night) ")

if time_of_day == "morning":
    print("Good morning, " + name + "!")
elif time_of_day == "afternoon":
    print("Good afternoon, " + name + "!")
elif time_of_day == "evening":
    print("Good evening, " + name + "!")
elif time_of_day == "night":
    print("Good night, " + name + "!")
else:
    print("Hello, " + name + "!")