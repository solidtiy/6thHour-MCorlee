#Name:Misa
#Class: 6th Hour
#Assignment: HW16
import random

#1. import the "random" library

#2. print "Hello World!"

print("Hello World")

#3. Create three variables named a, b, and c, and allow the user to input an integer for each.
print("Give me a number")
A=int(input())
print("Give me another number")
B=int(input())
print("Give me one more number")
C=int(input())

#4. Add a and b together, then divide the sum by c. Print the result.

answer1 = A+B
print(answer1)
answer2 = answer1 / C
print(answer2)

#5. Round the result from #3 up or down, and then determine if it is even or odd.

answer3 = round(answer2)
print(answer3)

if answer3%2==0:
    print("even")
else:
    print("odd")

#6. Create a list of five different random integers between 1 and 10.

randomizers= [random.randint(1, 10), random.randint(1, 10), random.randint(1, 10), random.randint(1, 10), random.randint(1, 10)]

print(randomizers)

#7. Print the 4th number in the list.

print(randomizers[3])

#8. Append another integer to the end of the list, also random from 1 to 10.

randomizers.append(random.randint(1, 10))

print(randomizers)

#9. Sort the list from lowest to highest and then print the 4th number in the list again.

randomizers.sort()

print(randomizers)

#10. Create a while loop that starts at 1, prints i and then adds i to itself until it is greater than 100.

i = 1
while i <= 100:
    print(i)
    i += 1

#11. Create a list containing the names of five other students in the classroom.

studentsinthisclass = ["Owen", "Nate", "Braylee","Cody", "Kayleigh"]

#12. Create a for loop that individually prints out the names of each student in the list.

studentsinthisclass = ["Owen", "Nate", "Braylee","Cody", "Kayleigh"]

for s in studentsinthisclass:
    print(s)

#13. Create a for loop that counts from 1 to 100, but ends early if the number is a multiple of 10.

x = 100
for i in range(1, x + 1):
    print(i)
    if i % 10 == 0:
        break

#14. Free space. Do something creative. :)

print("Play Puzzle Game. !NO CHEATING!")

puzzlegame1= int(input("Guess the number 1-10"))

if puzzlegame1 == 3:
    print("You beat Puzzle Game Round 1")
else:
    print("Try Again, Restart Code")

print("Round 2")

puzzlegame2= int(input("Guess the number 1-20"))

if puzzlegame2 == 11:
    print("You beat Puzzle Game Round 2")
else:
    print("Try Again, Restart Code")

print("Round 3")

puzzlegame3= int(input("Guess the number 1-50"))

if puzzlegame2 == 34:
    print("You beat Puzzle Game Round 3")
else:
    print("Try Again, Restart Code")

print("Game Over")







