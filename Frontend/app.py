import streamlit as st
import pickle
import pandas as pd
import requests

st.set_page_config(page_title="Movie Recommender", layout="wide")

def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?language=en-US"
    headers = {
        "accept": "application/json",
        "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJiOGFjNzc5MjJjNTg2NTgyYjE2M2NmZmMwMTBiYTc4ZiIsIm5iZiI6MTc0NDUyNTUyOS4yODQsInN1YiI6IjY3ZmI1OGQ5MWJjNjM5NTY2YWRhZTA1ZSIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.s0kylfmzDrcy3iQu34mbIT5H4NcJ56Jk-RyeMwGJ-6I"
    }
    response = requests.get(url, headers=headers)
    data = response.json()
    poster_path = data.get('poster_path')
    full_path = f"https://image.tmdb.org/t/p/w500{poster_path}"
    return full_path

def recommend(movie):
    movie_index = movies_df[movies_df['title'] == movie].index[0]
    distances = similarity[movie_index]
    movie_indices = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movie_indices:
        movie_id = movies_df.iloc[i[0]].movie_id
        recommended_movies.append(movies_df.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))
    
    return recommended_movies, recommended_posters

movies_df = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.markdown(
    "<h1 style='text-align: center; color: #00B295;'>🎬 Movie Recommendation System</h1>",
    unsafe_allow_html=True
)

st.markdown("### Select a movie you like and get top 5 similar movie recommendations!")

selected_movie_name = st.selectbox(
    'Choose a movie from the list:', 
    movies_df['title'].values
)

if st.button('Recommend'):
    with st.spinner("Finding movies..."):
        names, posters = recommend(selected_movie_name)
    
    st.markdown("### Recommended Movies:")
    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            st.image(posters[i])
            st.markdown(f"**{names[i]}**", unsafe_allow_html=True)