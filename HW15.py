#Name:Misa
#Class: 6th Hour
#Assignment: HW15
from HW4 import uno

#1. Create a for loop with variable i that counts down from 5 to 1 and then prints "Hello World!"
#at the end.

for i in range(5,0, -1):
    print(i)
else:
    print("Hello World")

#2. Create a for loop that counts up and prints only even numbers between 1 and 30.

for a in range(0, 32, 2):
    print(a)

#3. Create a for loop that prints from 1 to 30 and continues (skips the number) if the number is
#divisible by 3.

for b in range(0, 31):
    if b % 3 == 0:
        continue
    else:
        print(b)

#4. Create a for loop that prints 5 different animals from a list.

fruits = ["Bull", "Hawk", "Meercat", "Snake", "Seal"]

for c in fruits:
    print(c)

#5. Create a for loop that spells out a word you input backwards.
#(HINT: Google "How to reverse a string in Python")

for d in input("Give me a word ")[::-1]:
    print(d)

#6. Create a list containing 10 integers of your choice and print the list.

numbers = [2, 2, 3, 4, 5 , 6, 7, 8, 9 , 10]

for r in numbers:
    print(r)

#7. Create two empty variables named evenNumbers and oddNumbers.

evenNumbers = 0
oddNumbers = 0

#8. Make a loop that counts the number of even and odd numbers in the list, and prints the
#result after the loop.

for n in numbers:
    if n % 2 == 0:
        evenNumbers += 1
    else:
        oddNumbers += 1
print(evenNumbers)
print(oddNumbers)

#9. Create a variable that asks the user for an integer and an empty integer variable.

uto=int(input("Give me a number"))
dp=0


#10. Create a loop with a range from 1 to the number the user input. Use the loop to find the
#factorial of that number and print the result. A factorial of a number is that number multiplied
#by every number before it until you reach 1. (For example: 5! is 5 x 4 x 3 x 2 x 1 = 120)

for i in range(1, uto):
    uto*=i
print(uto)