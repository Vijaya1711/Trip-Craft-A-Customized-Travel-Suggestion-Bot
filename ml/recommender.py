import pandas as pd
from sklearn.neighbors import NearestNeighbors
from config import FEATURES, KNN_NEIGHBORS


class TravelRecommender:
    def __init__(self, csv_path="data/india_places.csv"):
        """
        Loads dataset and trains KNN model.
        Default path avoids passing argument every time.
        """
        self.df = pd.read_csv(csv_path)

        # Train KNN on feature columns
        self.model = NearestNeighbors(n_neighbors=KNN_NEIGHBORS)
        self.model.fit(self.df[FEATURES])

    def recommend(self, preferences: dict):
        """
        Returns nearest travel destinations based on user preferences.
        """
        user_vector = [[preferences.get(f, 0) for f in FEATURES]]

        _, indices = self.model.kneighbors(user_vector)

        return self.df.iloc[indices[0]]
