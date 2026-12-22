# Movie Recommendation System

A Python-based movie recommendation project with a Streamlit interface. The project explores how movie metadata and user preferences can be used to produce personalised suggestions.

## Project workflow

- Load and inspect the movie dataset using Pandas.
- Clean and preprocess the available movie and user fields.
- Explore movie popularity, genres, ratings, and user activity.
- Apply similarity-based recommendation methods.
- Present movie search and recommendation results through Streamlit.

## Recommendation approach

The project brief describes content-based similarity and collaborative-filtering approaches as part of the recommendation workflow. Check the notebook implementation before treating every described algorithm or evaluation metric as completed. The repository should clearly identify the final method actually used.

## Technology

- Python
- Pandas
- Scikit-learn
- Streamlit
- Jupyter Notebook

## Run locally

1. Clone the repository.
2. Install the dependencies used by the notebook and application.
3. Place the required dataset and any model or similarity artefacts in the paths expected by the code.
4. Run the Streamlit entry point:

```bash
streamlit run app.py
```

If the entry-point filename differs, use the application script present in the repository.

## Evaluation and limitations

Recommendation quality should be evaluated with an appropriate ranking or rating metric such as Precision@K, Recall@K, or RMSE, depending on the implemented method. Do not report these metrics unless they have been calculated on a documented test split. Recommendations are for demonstration and learning, not a production recommendation service.

## Screenshots

The original project screenshots are retained in the repository's previous documentation history. Add current screenshots here after verifying they match the latest application.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
