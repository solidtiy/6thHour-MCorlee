#Name: Misa
#Class: 6th Hour
#Assignment: SC4
import sys

#You have been transferred to a new team working on a mobile game that allows you to dress up a
#model and rate other models in a "Project Runway" style competition.

#They want to start prototyping the rating system and are asking you to make it.
#This prototype needs to allow the user to input the number of players, let each player rate
#a single model from 1 to 5, and then give the average score of all of the ratings.

people = "Enter the number of players (Max 5)"
print(people)
n = int(input())
f= []
for p in people:
        if n > 5:
            print("This exceeds the max number of players allowed")
            sys.exit()

for i in range(n-1):
    m = int(input("Rate"))
    f.append(m)

print(f)

b=sum(f)
print(sum(f))



b/=n-1

print(b)

