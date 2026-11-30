# Movies = ["Inception", "The Matrix", "Interstellar", "The Dark Knight", "Pulp Fiction"]

# print("Movies List:", Movies[0])
# print("Movies List:", Movies[-1])

# Movies.append("The Shawshank Redemption")
# print("Updated Movies List:", Movies)

# Movies[1] = "The Godfather"
# print("After updating a movie:", Movies)

# Movies.remove("Pulp Fiction")
# print("After removing a movie:", Movies)

# for Movies in Movies:
#     print(Movies)
    
#     movie_count = len(Movies)
# print("Total movies:", movie_count)


movies = ["Inception", "The Matrix", "Interstellar", "The Dark Knight", "Pulp Fiction"]

print("First movie:", movies[0])
print("Last movie:", movies[-1])

movies.append("The Shawshank Redemption")
print("Updated Movies List:", movies)

movies[1] = "The Godfather"
print("After updating a movie:", movies)

movies.remove("Pulp Fiction")
print("After removing a movie:", movies)

print("All movies:")
for movie in movies:
    print(movie)

movie_count = len(movies)
print("Total movies:", movie_count)
