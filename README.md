# Top 50 Animated Movies – Streamlit App

This repository contains a simple [Streamlit](https://streamlit.io) web
application that showcases a curated list of 50 animated movies. Users can
browse the entire dataset in a table or select a specific film to view
details such as genre, summary, cast, and director. A generic placeholder
image is displayed for all entries because most commercial movie posters are
copyright‑protected.

## Files

| File | Description |
|------|-------------|
| `app.py` | The main Streamlit application script. It loads the movie data and provides an interactive UI to explore it. |
| `animated_movies.csv` | Data file containing the top 50 animated movies with columns for title, genre, summary, actors, and directors. |
| `placeholder.png` | A royalty‑free image used as a placeholder poster in the app. |
| `requirements.txt` | Python dependencies required to run the app on Streamlit Cloud or locally. |

## Running Locally

1. Create a Python virtual environment and activate it.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```
4. Open your browser to `http://localhost:8501` to interact with the app.

## Deploying to Streamlit Cloud

1. Push this repository to your GitHub account (which you’ve already done).
2. Sign in to [Streamlit Cloud](https://streamlit.io/) and create a new app.
3. Select your GitHub repository and set `app.py` as the entry point.
4. Streamlit Cloud will automatically install dependencies from `requirements.txt` and deploy the app.

## Data Source

The dataset was compiled from public sources and includes classic and
contemporary animated films spanning several decades and studios.