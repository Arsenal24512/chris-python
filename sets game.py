#Task: Create two sets of favourite games and find the common games, all games, and games unique to each set.

#my_games = {"Minecraft", "Roblox", "Mario"}
#friend_games = {"Roblox", "Minecraft", "Sonic"}

#print(my_games.union(friend_games))
#print(my_games.intersection(friend_games))
#print(my_games.difference(friend_games))
#my_games.add("Pokemon")
#print(my_games)
#my_games.discard("Mario")
#print(my_games)


game1 = ["Alex", "Sam", "John", "Alex", "Mia"]
game2 = ["Sam", "Mia", "David", "John", "Sam"]

# 1. Remove duplicate names from each list
players1 = set(game1)
players2 = set(game2)

print("Game 1 players:", players1)
print("Game 2 players:", players2)

# 2. Find players who registered for both games
common_players = players1.difference(players2)
print("Playing both games:", common_players)

# 3. Find everyone who registered
all_players = players1+players2
print("All unique players:", all_players)

# 4. Find players registered only for Game 1
only_game1 = players1-players2
print("Only Game 1:", only_game1)