
import requests
import pandas as pd
import time




headers = {
    "accept": "application/json",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiI0ODY5ZGY5OWU4NGNiZWNmMDg0YzQ2YjNkYTcyOWFkMiIsIm5iZiI6MTc1NDQ4NjcwOC4xMDgsInN1YiI6IjY4OTM1N2I0MGZjYTBlZGNhZjdkMDE2NiIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.d7I4dFDAD_b5KVmwlth3I4Not9paeASU2-X0u5hvRok"
}


all_movies = []

for page in range(1, 51):  # 1 to 471
    url = "https://api.themoviedb.org/3/movie/popular?language=en-US&{page}"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Failed on page {page}")
        break

    data = response.json()

    for movie in data['results']:
        all_movies.append({
            "title": movie.get("title"),
            "overview": movie.get("overview"),
            "genre_ids": movie.get("genre_ids"),

        })

    print(f"Fetched page {page}")
    time.sleep(0.2)  


# Convert to DataFrame
df = pd.DataFrame(all_movies)
print(df.head())

def map_genre_ids(df):
    genre_mapping = {
        28: "Action", 12: "Adventure", 16: "Animation", 35: "Comedy", 80: "Crime",
        99: "Documentary", 18: "Drama", 10751: "Family", 14: "Fantasy", 36: "History",
        27: "Horror", 10402: "Music", 9648: "Mystery", 10749: "Romance", 878: "Science Fiction",
        10770: "TV Movie", 53: "Thriller", 10752: "War", 37: "Western"
    }

    df["genre_names"] = df["genre_ids"].apply(
        lambda ids: [genre_mapping.get(gid, "Unknown") for gid in ids]
    )
    return df

df = map_genre_ids(df)

df.to_csv("top_rated_movies.csv", index=False)



