movies = []

def add_movies(movie_list):
    for movie in movie_list:
        movies.append(movie)
    print("Movies added successfully!")

in_movie = input("Enter movies separated by - : ")
add_movies(in_movie.split('-'))
print("Current movies:", movies, "Total movies:", len(movies))