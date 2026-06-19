# Create a list of the 8 movies I want to watch
my_movies = [
    "Inception",
    "Avatar",
    "Titanic",
    "The Dark Knight",
    "Interstellar",
    "Black Panther",
    "Joker",
    "Frozen"
]

# Create a list of the 8 movies Friend 1 wants to watch
friend1_movies = [
    "Inception",
    "Titanic",
    "Avengers: Endgame",
    "Interstellar",
    "Black Panther",
    "Coco",
    "Frozen",
    "The Lion King"
]

# Create a list of the 8 movies Friend 2 wants to watch
friend2_movies = [
    "Inception",
    "Avatar",
    "Interstellar",
    "Joker",
    "Frozen",
    "Toy Story",
    "Black Panther",
    "Finding Nemo"
]

# Convert each list into a set
# Sets make it easier to compare items
my_set = set(my_movies)
friend1_set = set(friend1_movies)
friend2_set = set(friend2_movies)


# -----------------------------------
# Movies all three people agree on
# -----------------------------------

# Use intersection (&) to find movies common to all sets
all_agree = my_set & friend1_set & friend2_set


# -----------------------------------
# Movies only I want
# -----------------------------------

# Find movies in my set that are not in either friend's set
only_me = my_set - friend1_set - friend2_set


# -----------------------------------
# Movies wanted by only two people
# -----------------------------------

# Movies wanted by me and Friend 1 only
me_friend1 = (my_set & friend1_set) - friend2_set

# Movies wanted by me and Friend 2 only
me_friend2 = (my_set & friend2_set) - friend1_set

# Movies wanted by Friend 1 and Friend 2 only
friend1_friend2 = (friend1_set & friend2_set) - my_set


# -----------------------------------
# Find the compromise picks
# -----------------------------------

# Combine all movies into one set
all_movies = my_set | friend1_set | friend2_set

# Create an empty list to store the ranking
compromise_picks = []

# Loop through every movie
for movie in all_movies:

    # Start counting how many people chose the movie
    count = 0

    # Check if I chose the movie
    if movie in my_set:
        count += 1

    # Check if Friend 1 chose the movie
    if movie in friend1_set:
        count += 1

    # Check if Friend 2 chose the movie
    if movie in friend2_set:
        count += 1

    # Save the movie and its agreement score
    compromise_picks.append((movie, count))


# Sort the list from highest agreement to lowest
compromise_picks.sort(key=lambda item: item[1], reverse=True)


# -----------------------------------
# Display the results
# -----------------------------------

print("MOVIE NIGHT NEGOTIATOR")
print("-" * 30)

# Print movies everyone agreed on
print("\nMovies all three agree on:")
print(all_agree)

# Print movies only I want
print("\nMovies only I want:")
print(only_me)

# Print movies agreed on by only me and Friend 1
print("\nMovies wanted by only me and Friend 1:")
print(me_friend1)

# Print movies agreed on by only me and Friend 2
print("\nMovies wanted by only me and Friend 2:")
print(me_friend2)

# Print movies agreed on by only Friend 1 and Friend 2
print("\nMovies wanted by only Friend 1 and Friend 2:")
print(friend1_friend2)

# Print the compromise ranking
print("\nBest Compromise Picks:")

# Loop through the ranked list
for movie, count in compromise_picks:
    print(f"{movie} - chosen by {count} person(s)")f