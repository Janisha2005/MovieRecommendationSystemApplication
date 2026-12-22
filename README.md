# Movie Recommendation System

A Streamlit application that recommends movies using content-based filtering. It builds TF-IDF vectors from the selected movie metadata field and ranks other movies by cosine similarity.

## Dataset

- `Indian_movies.csv` — source movie dataset.
- Expected fields: `Title` (or `Movie Names`), `Links`, `Year`, `Genere`, and `Description`.
- The application supports the original `Movie Names` title column by renaming it to `Title`.

## Recommendation method

1. Load and validate the movie dataset.
2. Convert either the genre (`Genere`) or description text into TF-IDF vectors.
3. Calculate cosine similarity between the selected movie and the remaining movies.
4. Display the five highest-scoring non-identical titles with available metadata.

This is content-based similarity. It does not implement collaborative filtering or learn from individual user ratings.

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

python -m pip install -r requirements.txt
streamlit run main1.py
```

The dataset must be present beside `main1.py`. Poster display requires internet access and valid image URLs in the `Links` column.

## Validation and limitations

GitHub Actions checks Python syntax and notebook JSON structure. It does not measure recommendation quality or execute the full Streamlit application.

Recommendations depend on metadata quality and the selected text field. Similarity scores are not ratings or evidence that a user will like a movie. The dataset may contain incomplete or stale metadata.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
