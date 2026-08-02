import pickle
import streamlit as st
import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()

def fetch_poster(movie_id):
    api_key = os.getenv("TMDB_API_KEY")
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"
    headers = {"User-Agent": "Mozilla/5.0"}

    for attempt in range(3):
        try:
            response = requests.get(url, headers=headers, timeout=10)
            data = response.json()
            poster_path = data.get('poster_path')
            if poster_path:
                return "https://image.tmdb.org/t/p/w500" + poster_path
            else:
                return "https://via.placeholder.com/500x750?text=No+Image"
        except requests.exceptions.ConnectionError:
            print(f"Connection failed, retrying... ({attempt+1}/3)")
            time.sleep(2)
        except requests.exceptions.Timeout:
            print(f"Request timed out, retrying... ({attempt+1}/3)")
            time.sleep(2)

    return "https://via.placeholder.com/500x750?text=No+Image"

def recommend(movie):
    index= movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key = lambda x:x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances [1:7]:
        movie_id= movies.iloc[i[0]].movie_id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)
    return recommended_movie_names , recommended_movie_posters    


st.header("Movies Recommendation System Using Machine Learning")
movies = pickle.load(open('artifacts/movie_list.pkl', 'rb'))
similarity = pickle.load(open('artifacts/similarity.pkl', 'rb'))

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie to get recommendation",
    movie_list
)

if st.button('Show Recommendation'):
    recommended_movie_names , recommended_movie_posters = recommend(selected_movie)
    col1 , col2 , col3 , col4 , col5 , col6 = st.columns(6)
    with col1:
        st.text(recommended_movie_names[0])
        st.image(recommended_movie_posters[0])
    with col2:
        st.text(recommended_movie_names[1])
        st.image(recommended_movie_posters[1])
    with col3:
        st.text(recommended_movie_names[2])
        st.image(recommended_movie_posters[2])
    with col4:
        st.text(recommended_movie_names[3])
        st.image(recommended_movie_posters[3])
    with col5:
        st.text(recommended_movie_names[4])
        st.image(recommended_movie_posters[4])
    with col6:
        st.text(recommended_movie_names[5])
        st.image(recommended_movie_posters[5])
