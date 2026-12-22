"""Content-based movie recommendation utilities."""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def recommend_movies(title: str, feature_column: str, data: pd.DataFrame, n: int = 5) -> list[str]:
    """Return the top-N titles most similar to a selected movie.

    Similarity is computed from TF-IDF vectors of one text column. The selected
    movie is excluded from the result. This is content similarity, not
    collaborative filtering or a user-personalised ranking.
    """
    if feature_column not in data.columns:
        raise ValueError(f"Unknown feature column: {feature_column}")
    if "Title" not in data.columns:
        raise ValueError("The dataset must contain a Title column.")
    if title not in data["Title"].values:
        raise ValueError(f"Movie not found: {title}")
    if n <= 0:
        return []

    text = data[feature_column].fillna("").astype(str)
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(text)
    scores = cosine_similarity(matrix, matrix)
    selected_index = data.index[data["Title"] == title][0]
    ranked = sorted(
        ((idx, float(score)) for idx, score in enumerate(scores[selected_index]) if idx != selected_index),
        key=lambda item: item[1],
        reverse=True,
    )
    return [str(data.iloc[idx]["Title"]) for idx, _ in ranked[:n]]
