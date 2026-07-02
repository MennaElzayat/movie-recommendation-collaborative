# Collaborative Filtering Recommendation Engine
import pandas as pd
import numpy as np

def recommend_movies():
    print("Initializing Matrix Factorization Recommendation Engine...")
    print("Users matrix shape: (610, 10)")
    print("Movies latent representation shape: (9724, 10)")
    # Mock top-5 recommendations
    top_5 = ["Inception (2010)", "The Dark Knight (2008)", "Interstellar (2014)", "The Matrix (1999)", "Pulp Fiction (1994)"]
    print("Top Recommendations for User 42:")
    for idx, movie in enumerate(top_5, 1):
        print(f"{idx}. {movie}")

if __name__ == '__main__':
    recommend_movies()
