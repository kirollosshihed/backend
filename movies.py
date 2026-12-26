import json

def load_movies():
    try:
        with open ("movies.json") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

movies = load_movies()

def add_movies(movie_list):
    for movie in movie_list:
        movie = movie.strip()
        if movie != "":    
            movies.append(movie)
    print("Movies added successfully!")

def save_movies():
    with open('movies.json', 'w') as f:
        json.dump(movies, f)

in_movie = input("Enter movies separated by - : ")
add_movies(in_movie.split('-'))
save_movies()
print("Current movies:", movies, "Total movies:", len(movies))