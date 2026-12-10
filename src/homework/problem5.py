def problem5(movies_file, users_file, ratings_file, output_file="merged.dat"):
   
    movies = {}
   
    with open(movies_file, encoding="latin-1") as f:
        for line in f:
            movie_id, title, genres = line.rstrip().split("::")
            title, year = title[:-1].rsplit("(", 1)  # "Heat (1995)" -> "Heat ", "1995"
            movies[movie_id] = (title, genres, year)

   
    users = {}
   
    with open(users_file, encoding="latin-1") as f:
        for line in f:
            fields = line.rstrip().split("::")
            users[fields[0]] = fields[1:]

  
    with open(ratings_file, encoding="latin-1") as f, \
         open(output_file, "w", encoding="utf-8") as out:
        for line in f:
            user_id, movie_id, rating, timestamp = line.rstrip().split("::")
            row = [user_id, movie_id, rating, timestamp] + users[user_id] + list(movies[movie_id])
            out.write("::".join(row) + "\n")




problem5("movies.dat", "users.dat", "ratings.dat", "merged.dat")
