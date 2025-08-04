import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import numpy as np
import psycopg2
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Database Connection
DB_CONFIG = {
    "dbname": "musicfy_db",
    "user": "your_username",
    "password": "your_password",
    "host": "localhost",
    "port": "5432"
}

def connect_db():
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except Exception as e:
        messagebox.showerror("Database Error", str(e))
        return None

# Load Artists Dataset
artists_df = pd.read_csv("artists.csv")

# Feature Extraction from Artists Data
def extract_artist_features():
    artists_df['followers'] = artists_df['followers'].fillna(0)
    artists_df['popularity'] = artists_df['popularity'].fillna(0)
    artists_df['genre_count'] = artists_df['genres'].apply(lambda x: len(eval(x)) if x != "[]" else 0)
    return artists_df[['name', 'followers', 'popularity', 'genre_count']]

artist_features = extract_artist_features()

# Sentiment Analysis for Mood Detection
analyzer = SentimentIntensityAnalyzer()
def detect_mood(text):
    sentiment = analyzer.polarity_scores(text)
    if sentiment['compound'] >= 0.05:
        return "Happy"
    elif sentiment['compound'] <= -0.05:
        return "Sad"
    else:
        return "Neutral"

# Recommendation System using KNN
scaler = StandardScaler()
feature_columns = ['followers', 'popularity', 'genre_count']
artist_scaled = scaler.fit_transform(artist_features[feature_columns])
knn = NearestNeighbors(n_neighbors=5, metric='euclidean')
knn.fit(artist_scaled)

def recommend_artists(mood):
    if mood == "Happy":
        target_features = [500000, 80, 3]  # Example values for popular happy artists
    elif mood == "Sad":
        target_features = [20000, 40, 1]
    else:
        target_features = [100000, 60, 2]
    
    distances, indices = knn.kneighbors([target_features])
    return artist_features.iloc[indices[0]][['name', 'followers', 'popularity']]

# Tkinter UI Setup
root = tk.Tk()
root.title("Musicfy AI - Mood-Based Artist Recommendation")
root.geometry("500x400")

# UI Elements
label = tk.Label(root, text="Enter your mood (e.g., 'I feel happy today!')", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(root, width=50)
entry.pack(pady=10)

def on_recommend():
    user_mood_text = entry.get()
    detected_mood = detect_mood(user_mood_text)
    recommendations = recommend_artists(detected_mood)
    
    result_text.set("\n".join([f"{row['name']} (Popularity: {row['popularity']}, Followers: {row['followers']})" for _, row in recommendations.iterrows()]))

ttk.Button(root, text="Recommend Artists", command=on_recommend).pack(pady=10)

result_text = tk.StringVar()
result_label = tk.Label(root, textvariable=result_text, wraplength=400, font=("Arial", 10))
result_label.pack(pady=10)

root.mainloop()
