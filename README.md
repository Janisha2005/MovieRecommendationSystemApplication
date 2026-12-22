# Indian Movie Recommendation System

A Streamlit content-based recommendation prototype for Indian movies. It compares movie metadata using TF-IDF text vectors and cosine similarity, with recommendations generated separately from genre and plot-description fields.

## How it works

1. The app loads `Indian_movies.csv` directly.
2. The movie title field is renamed from `Movie Names` to `Title`.
3. `Recommendation.py` vectorizes either `Genere` or `Description` using TF-IDF.
4. Cosine similarity ranks the closest movie records, excluding the selected title.
5. Streamlit displays the selected movie and up to five similar titles for each text field.

This is content-based similarity, not collaborative filtering. It does not learn user preferences or use user-item interaction history.

## Files

- `main1.py` — Streamlit interface.
- `Recommendation.py` — reusable TF-IDF and cosine-similarity function.
- `Indian_movies.csv` — movie metadata and poster links.
- `Recommendation.ipynb` — exploratory data inspection and original recommendation experiments.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run main1.py
```

The app reads the CSV directly; the notebook does not need to be run first. Poster display uses the remote image URLs in the CSV and therefore requires an internet connection.

## Limitations

- The dataset contains a finite catalogue; recommendations cannot include movies outside it.
- Similarity scores are text-based and are not an offline ranking-quality evaluation.
- The project does not currently report Precision@K, Recall@K, or user-study results.
- Movie metadata and poster URLs may be incomplete or outdated.

## Technology

Python, Pandas, Scikit-learn, TF-IDF, cosine similarity, Streamlit, and Pillow.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
