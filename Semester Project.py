#Name:Misa
#Class: 6th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time traveling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    },
}

#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

playerlist = ["Laezel" , "Shadowheart" , "Gale" , "Astarion" ]

enemylist = ["Goblin", "Orc", "Troll", "Mindflayer", "Dragon"]

r = random.choice(playerlist)
print("The player selected is:", r,"!!")

t= random.choice(enemylist)
print("The enemy selected is:", t,"!!")

playerroll = random.randint(1,20)
playerinit = playerroll + partyDict[r]["Init"]
enemyroll = random.randint(1,20)
enemyinit = enemyroll + enemyDict[t]["Init"]

if playerinit > enemyinit:
    print("Player Attacks First." , playerinit)
    p = True
elif playerinit < enemyinit:
    print("Enemy Attacks First." , enemyinit)
    p = False
else:
    print("Player Attacks First (Tie)." , playerinit)
    p = True

# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

playerattack = random.randint(1,20)
playera = playerattack + partyDict[r]["AtkMod"]
enemyattack = random.randint(1,20)
enemya = enemyattack + enemyDict[t]["AtkMod"]


if p:
    while True:
        if playera >= enemyDict[t]["AC"]:
            print("Player Attack Hits.")
            if playerattack == 20:
                print("Player Crit")
                enemyDict[t]["HP"] -= partyDict[r]["Damage"] * 2
            else:
                enemyDict[t]["HP"] -= partyDict[r]["Damage"]
            print("Enemy Health" ,enemyDict[t]["HP"])
        else:
            print("Player Attack Miss.")
        if enemyDict[t]["HP"]<=0:
            break
        if enemya >= partyDict[r]["AC"]:
            print("Enemy Attack Hits.")
            if enemyattack == 20:
                print("Enemy Crit")
                partyDict[r]["HP"] -= enemyDict[t]["Damage"]*2
            else:
                partyDict[r]["HP"] -=enemyDict[t]["Damage"]
            print("Player Health" ,partyDict[r]["HP"])
        else:
            print("Enemy Attack Miss.")
        if partyDict[r]["HP"]<=0:
            break

else:
    while True:
        if enemya >= partyDict[r]["AC"]:
            print("Enemy Attack Hits.")
            if enemyattack == 20:
                print("Enemy Crit")
                partyDict[r]["HP"] -= enemyDict[t]["Damage"]*2
            else:
                partyDict[r]["HP"] -=enemyDict[t]["Damage"]
            print("Player Health" ,partyDict[r]["HP"])
        else:
            print("Enemy Attack Miss.")
        if partyDict[r]["HP"]<=0:
            break

        if playera >= enemyDict[t]["AC"]:
            print("Player Attack Hits.")
            if playerattack == 20:
                print("Player Crit")
                enemyDict[t]["HP"] -= partyDict[r]["Damage"] * 2
            else:
                enemyDict[t]["HP"] -= partyDict[r]["Damage"]
            print("Enemy Health" ,enemyDict[t]["HP"])
        else:
            print("Player Attack Miss.")
        if enemyDict[t]["HP"]<=0:
            break

if enemyDict[t]["HP"]<=0:
    print("You Win!")
elif partyDict[r]["HP"]<=0:
    print("You Lose!")

# 3. If the attack hits, roll damage and subtract it from the target's hit points.'



# 4. The second in initiative rolls to attack (and rolls damage) afterward.



# 5. Repeat steps 2-5 until one of the characters is dead.
