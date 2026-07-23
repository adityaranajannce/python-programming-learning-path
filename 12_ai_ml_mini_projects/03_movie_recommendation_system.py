# AIML Mini Project 3: Movie Recommendation System using Cosine Similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

movies = {
    "Title": ["Interstellar", "The Martian", "Inception", "Titanic", "The Notebook"],
    "Genre": [
        "space science fiction adventure",
        "space science fiction survival",
        "mind bending science fiction thriller",
        "romance drama tragedy",
        "romance drama love story"
    ]
}
df = pd.DataFrame(movies)

vectorizer = TfidfVectorizer()
genre_matrix = vectorizer.fit_transform(df["Genre"])

similarity_matrix = cosine_similarity(genre_matrix)

def recommend(movie_name):
    index = df[df["Title"] == movie_name].index[0]
    scores = list(enumerate(similarity_matrix[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print("Movies similar to", movie_name, ":")
    for i, score in scores[1:3]:
        print("-", df.iloc[i]["Title"])

recommend("Interstellar")
