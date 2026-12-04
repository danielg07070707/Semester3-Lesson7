# Homework:
# In the lesson, we learned match case statements.
# Complete the 2 exercises below.
# a website you can use to test out your code is: https://www.w3schools.com/python/trypython.asp?filename=demo_compiler


# Exercise one:
# TODO: use a match case statement, 
# print "Yum! Chocolate!" if flavour is "chocolate", 
# print "Sweet! Strawberry!" if flavour is "strawberry",
# and print "Yuck!" if flavour is "banana"

flavour = "chocolate"
match flavour:
    case "chocolate":
        print("Yum! Chocolate!")
    case "strawberry":
        print("Sweet! Strawberry!")
    case "banana":
        print("Yuck!")
    case _:
        print("unknown thing detected")



# Exercise two:
# TODO: use a match case statement, 
# print "Weekand" if day is "Saturday" or "Sunday", 
# print "Weekday" if day is neither "Saturday" or "Sunday".

day = "Monday"

match day:
    case "Saturday" | "Sunday":
        print("Weekend")
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print("Weekday")
    case _:
        print("Not a day")



