# num = int(input("enter  a number here: "))
# if num>=90:
#    print("it is positive")
# else:
#    print("it is negative")
#
# num = int(input("enter a number: "))
# if num % 2 == 0:
#  print("odd")
from email.mime import base

# print("*****area calculator*****")
# print(""""press 1 to get the area of square
# press 2 to get the area of rectangle
# press 3 to get the area of circle
# press 4 to get the area of triangle""")
#
# choise = int(input("enter your choice 1-4: "))
#
# if choise == 1:
#     side = float(input("enter side of square: "))
#     area = side**2
#     print ("area of square =",area)
# elif choise == 2:
#     length =float(input("enter length of rectangle: "))
#     width =float(input("enter width of rectangle: "))
#     area = length * width
#     print("area of rectangle =",area)
#
#
# elif choise == 3:
#     radius =float(input("enter radius of circle: "))
#     area = ((22/7)*(radius**2))
#     print("area of circle =",area)
#
# elif choise ==4:
#     base = float(input("enter base of triangle: "))
#     height = float(input("enter height of triangle: "))
#     area = ((base*height)/2)
#     print("area of triangle =",area)
#
# else:
#     print("invalid choice")
#
#
letter = input("Enter Letter: ")
if letter in "aeiou":
     print("vowel")
else:
    print("not vowel")