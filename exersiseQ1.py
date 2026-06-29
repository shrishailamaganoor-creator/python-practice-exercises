#Exercise 2: Product of Random Numbers
"""Develop a Python program that generates two random numbers and asks the user to enter the product of these numbers. The program should then check if the user's answer is correct and display an appropriate message."""
from random import randint
x1=randint(1,10)
x2=randint(1,10)
print("this is your multipication practice questions, multipy these two numbers and enter the product below:",x1,",",x2)
product = int(input("Enter the product of these two number's: "))

p1 = x1*x2
if product == p1:
    print("your right!it's:",p1)
else:
    print("try again it's wrong, the answer is:",p1)