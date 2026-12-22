import pandas as pd
import streamlit as st

from Recommendation import recommend_movies

BASE_DIR = __import__("pathlib").Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "Indian_movies.csv"

st.set_page_config(page_title="Indian Movie Recommender", layout="wide")
st.title("Indian Movie Recommendation System")
st.caption("Content-based recommendations using TF-IDF and cosine similarity.")

@st.cache_data
def load_movies():
    if not DATA_PATH.is_file():
        st.error("Indian_movies.csv is missing from the project directory.")
        st.stop()
    data = pd.read_csv(DATA_PATH)
    required = {"Movie Names", "Links", "Year", "Genere", "Description"}
    missing = required.difference(data.columns)
    if missing:
        st.error("Dataset is missing required columns: " + ", ".join(sorted(missing)))
        st.stop()
    data = data.rename(columns={"Movie Names": "Title"})
    data = data.dropna(subset=["Title", "Genere", "Description"]).reset_index(drop=True)
    return data

movies = load_movies()
selected_title = st.selectbox("Select a movie", movies["Title"].tolist())

def show_movie(movie):
    row = movies.loc[movies["Title"] == movie].iloc[0]
    poster = row.get("Links")
    if isinstance(poster, str) and poster.startswith(("https://", "http://")):
        st.image(poster, use_container_width=True)
    st.markdown(f"**{row['Title']}**")
    st.caption(f"Year: {row['Year']} · Genre: {row['Genere']}")
    st.write(row["Description"])

if st.button("Show recommendations", type="primary"):
    selected = movies.loc[movies["Title"] == selected_title].iloc[0]
    st.subheader("Selected movie")
    show_movie(selected_title)

    genre_recommendations = recommend_movies(selected_title, "Genere", movies, n=5)
    description_recommendations = recommend_movies(selected_title, "Description", movies, n=5)

    st.subheader("Similar movies by genre")
    if genre_recommendations:
        columns = st.columns(len(genre_recommendations))
        for column, title in zip(columns, genre_recommendations):
            with column:
                show_movie(title)
    else:
        st.info("No genre-based recommendations are available.")

    st.subheader("Similar movies by description")
    if description_recommendations:
        columns = st.columns(len(description_recommendations))
        for column, title in zip(columns, description_recommendations):
            with column:
                show_movie(title)
    else:
        st.info("No description-based recommendations are available.")
