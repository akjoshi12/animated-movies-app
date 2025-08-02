import streamlit as st
import pandas as pd
from PIL import Image

"""
Streamlit application to display a curated list of the top 50 animated movies.

This app reads a CSV file containing details about fifty animated films—title,
genre, summary, actors, and directors—and presents the data in an interactive
format. Users can browse the entire data set, or select an individual film
from a dropdown to view its details. Since movie posters are copyrighted and
cannot be freely distributed, a generic placeholder image is shown for every
movie.

To deploy this app on Streamlit Cloud:

1. Make sure you have both `app.py`, `animated_movies.csv` and
   `placeholder.png` in the same repository.
2. Push the repository to a public GitHub repo.
3. Sign in to [Streamlit Cloud](https://streamlit.io/), create a new app,
   and link it to your repository (select `app.py` as the entry point).
4. Once deployed, the app will be publicly accessible.

The CSV file is expected to have columns: Title, Genre, Summary, Actors,
Director. The placeholder image should be a small, royalty‑free graphic
representing animated films.
"""

# Path to the CSV data file
DATA_PATH = 'animated_movies.csv'
# Path to the placeholder image
PLACEHOLDER_PATH = 'placeholder.png'

def load_data(path: str) -> pd.DataFrame:
    """Load movie data from a CSV file.

    The CSV must include at least the columns: Title, Genre, Summary, Actors,
    Director.

    Args:
        path: Location of the CSV file.

    Returns:
        A pandas DataFrame with the movie data.
    """
    return pd.read_csv(path)


def main() -> None:
    """Main function to run the Streamlit app."""
    st.set_page_config(page_title="Top 50 Animated Movies", layout="wide")
    st.title("Top 50 Animated Movies")

    # Load data
    df = load_data(DATA_PATH)

    st.markdown(
        "Browse through a curated list of the greatest animated films."
        " Use the table below to explore all entries, or select a film"
        " from the dropdown to view its details."
    )

    # Display the dataset in a table excluding the summary column for brevity
    st.subheader("All Movies")
    st.dataframe(df[["Title", "Genre", "Actors", "Director"]], height=400)

    # Dropdown to select a specific movie
    selected_title = st.selectbox(
        "Select a movie to see more details", df["Title"].tolist()
    )

    # Retrieve the selected movie's details
    selected_movie = df[df["Title"] == selected_title].iloc[0]

    # Display detailed information
    st.markdown(f"## {selected_movie['Title']}")
    st.markdown(f"**Genre:** {selected_movie['Genre']}")
    st.markdown(f"**Director:** {selected_movie['Director']}")
    st.markdown(f"**Actors:** {selected_movie['Actors']}")
    st.markdown(f"**Summary:** {selected_movie['Summary']}")

    # Display placeholder image
    try:
        image = Image.open(PLACEHOLDER_PATH)
        st.image(image, caption="Placeholder poster")
    except Exception:
        st.warning(
            "Placeholder image not found. Please ensure 'placeholder.png' exists"
            " in the same directory."
        )


if __name__ == "__main__":
    main()