import random
players = [" alex","bob","charlie","david","eve","frank"]
lucky_winner = random.choice(players)
print(f"The lucky winner is {lucky_winner}")
Team_A = random.sample(players,3)
print(f"Team A members are:{Team_A}")
random.shuffle(players)
print(f"Shuffled players: {players}")
players.remove(lucky_winner)
print(f"Players after removing the lucky winner: {players}")
players.append("grace")
print(f"Players after adding grace: {players}")
players.sort()
print(f"Players after sorting: {players}")
print(len(players))
Team_B = players[3:]
all_team = [Team_A, Team_B]
print(f"Team A is: {all_team[0]}")
print(f"Third player of Team B: {all_team[1][2]}")

if len(Team_A) == len(Team_B):
    print("Fair teams!")
else:
    print("Unequal teams!")