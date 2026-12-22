from pathlib import Path

import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "Indian_movies.csv"
REQUIRED_COLUMNS = {"Title", "Links", "Year", "Genere", "Description"}

st.set_page_config(page_title="Movie Recommendation System", layout="wide")
st.title("Movie Recommendation System")
st.caption("Content-based recommendations using TF-IDF and cosine similarity.")


@st.cache_data
def load_movies():
    if not DATA_PATH.is_file():
        st.error("Indian_movies.csv is missing. Place the source dataset beside main1.py.")
        st.stop()

    data = pd.read_csv(DATA_PATH)
    if "Title" not in data.columns and "Movie Names" in data.columns:
        data = data.rename(columns={"Movie Names": "Title"})

    missing = REQUIRED_COLUMNS.difference(data.columns)
    if missing:
        st.error("The dataset is missing required columns: " + ", ".join(sorted(missing)))
        st.stop()

    data = data.copy()
    for column in ("Title", "Genere", "Description"):
        data[column] = data[column].fillna("").astype(str).str.strip()
    data = data[data["Title"] != ""].drop_duplicates(subset=["Title"]).reset_index(drop=True)
    if data.empty:
        st.error("The dataset contains no usable movie titles.")
        st.stop()
    return data


def recommend_movies(data, selected_title, feature, limit=5):
    text_values = data[feature].fillna("").astype(str)
    if not text_values.str.strip().any():
        return data.iloc[0:0]

    vectorizer = TfidfVectorizer(stop_words="english")
    try:
        matrix = vectorizer.fit_transform(text_values)
    except ValueError:
        return data.iloc[0:0]
    selected_index = data.index[data["Title"] == selected_title][0]
    scores = cosine_similarity(matrix, matrix[selected_index]).ravel()
    ranked_indices = scores.argsort()[::-1]
    ranked_indices = [i for i in ranked_indices if i != selected_index and scores[i] > 0]
    return data.iloc[ranked_indices[:limit]]


def show_movie(movie):
    st.markdown(f"**{movie['Title']}**")
    poster = str(movie.get("Links", "")).strip()
    if poster.startswith(("https://", "http://")):
        st.image(poster, use_container_width=True)
    st.caption(f"Year: {movie.get('Year', 'Not available')}")
    st.caption(f"Genre: {movie.get('Genere', 'Not available')}")
    description = str(movie.get("Description", "")).strip()
    if description:
        st.write(description[:500] + ("…" if len(description) > 500 else ""))


movies = load_movies()
selected_title = st.selectbox("Select a movie", movies["Title"].tolist())
recommendation_basis = st.radio(
    "Recommendation basis",
    options=["Genere", "Description"],
    format_func=lambda value: "Genre" if value == "Genere" else "Description",
    horizontal=True,
)

if st.button("Show recommendations", type="primary"):
    selected = movies.loc[movies["Title"] == selected_title].iloc[0]
    st.subheader("Selected movie")
    show_movie(selected)

    recommendations = recommend_movies(movies, selected_title, recommendation_basis)
    st.subheader("Similar movies")
    if recommendations.empty:
        st.info("No similar movies could be identified from this field.")
    else:
        columns = st.columns(min(5, len(recommendations)))
        for column, (_, movie) in zip(columns, recommendations.iterrows()):
            with column:
                show_movie(movie)
