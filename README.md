# Indian Movie Recommendation System

A content-based recommendation prototype for Indian movies. The notebook builds TF-IDF representations from movie metadata and uses cosine similarity to recommend titles with similar genres or descriptions. A Streamlit interface lets a user select a movie and view recommendations.

## Problem statement

Movie catalogues can contain many titles, making it difficult for users to discover films that match a movie they already enjoy. This project demonstrates a simple content-based retrieval approach using text metadata.

## Dataset

The repository includes `Indian_movies.csv`. The notebook uses fields including:

- Movie title
- Poster/image link
- Rating
- Release year
- Genre
- Description

The notebook renames the source title field to `Title`, selects the fields used by the app, and exports a processed file named `data.csv`.

## Recommendation method

1. Load and inspect the Indian movie dataset.
2. Select the title, link, rating, year, genre, and description fields.
3. Convert genre or description text into TF-IDF feature vectors.
4. Calculate pairwise cosine similarity.
5. Retrieve the five most similar titles, excluding the selected movie itself.
6. Display recommendations grouped by genre similarity and description similarity.

This is content-based similarity, not collaborative filtering: the current notebook does not use user–movie ratings or individual user histories to learn preferences.

## Application

The Streamlit interface in `main1.py` allows a user to select a movie and view its metadata, poster, and two recommendation lists:
- Recommendations based on genre text.
- Recommendations based on description text.

## Run locally

```bash
git clone https://github.com/Janisha2005/MovieRecommendationSystemApplication.git
cd MovieRecommendationSystemApplication
python -m venv .venv
# Activate the environment, then install:
pip install pandas scikit-learn streamlit notebook import-ipynb pillow
```

Run the notebook `Recommendation.ipynb` from top to bottom first. It reads `Indian_movies.csv` and exports `data.csv`, which the Streamlit app expects in the project root.

Then start the app:

```bash
streamlit run main1.py
```

Poster display depends on the external image URLs remaining reachable and accessible.

## Technology

Python, Pandas, Scikit-learn, TF-IDF, cosine similarity, Jupyter Notebook, Streamlit, and Pillow.

## Evaluation and limitations

- The notebook returns the top five similar titles but does not report a held-out recommendation-quality evaluation.
- No Precision@K, Recall@K, or user satisfaction score is claimed.
- Recommendations depend on the quality and completeness of genre and description metadata.
- New or poorly described movies may receive weak recommendations.
- The app relies on external poster URLs.
- This is an educational recommendation prototype, not a production-scale streaming recommendation engine.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
