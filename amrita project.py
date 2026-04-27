import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import tkinter as tk
from tkinter import messagebox

# =========================
# LOAD DATASET
# =========================
df = pd.read_csv(r"C:\Users\hp\OneDrive\Documents\Spotify_Music.csv")

# =========================
# DATA CLEANING
# =========================
if "Unnamed: 0" in df.columns:
    df.drop("Unnamed: 0", axis=1, inplace=True)

df.drop_duplicates(inplace=True)
df.fillna("Unknown", inplace=True)

# =========================
# SAFE NUMERIC CONVERSION (NO WARNING)
# =========================
numeric_cols = ["popularity", "energy", "danceability", "tempo", "duration_ms"]

for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

# =========================
# STYLE
# =========================
sns.set_style("whitegrid")
plt.rcParams["figure.facecolor"] = "#F7F7FB"

# =========================
# VISUALIZATION FUNCTIONS
# =========================

def show_bar():
    top = df["track_genre"].value_counts().head(10).sort_values()
    plt.figure(figsize=(10,6))
    plt.barh(top.index, top.values, color="#AEC6CF")
    plt.title("Top 10 Genres by Number of Songs")
    plt.xlabel("Number of Songs")
    plt.ylabel("Genre")
    plt.grid(axis="x", linestyle="--", alpha=0.5)
    plt.show()


def show_hist():
    plt.figure(figsize=(10,6))
    plt.hist(df["popularity"], bins=20, color="#CBAACB", edgecolor="black")
    plt.title("Popularity Distribution")
    plt.xlabel("Popularity Score")
    plt.ylabel("Frequency")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.show()


def show_scatter():
    plt.figure(figsize=(10,6))
    plt.scatter(df["energy"], df["danceability"], color="#B5EAD7", alpha=0.4)
    plt.title("Energy vs Danceability")
    plt.xlabel("Energy")
    plt.ylabel("Danceability")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.show()


def show_heatmap():
    numeric_df = df.select_dtypes(include=[np.number])

    if numeric_df.empty:
        messagebox.showerror("Error", "No numeric data for heatmap")
        return

    plt.figure(figsize=(10,8))
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.show()


def show_pie():
    counts = df["explicit"].value_counts()

    plt.figure(figsize=(7,7))
    plt.pie(counts.values,
            labels=["Non-Explicit","Explicit"],
            autopct="%1.1f%%",
            colors=["#FFDAC1","#E2F0CB"])
    plt.title("Explicit vs Non-Explicit Songs")
    plt.show()


def show_box():
    plt.figure(figsize=(8,5))
    plt.boxplot(df["tempo"], patch_artist=True,
                boxprops=dict(facecolor="#FFB7B2"))
    plt.title("Tempo Distribution")
    plt.ylabel("Tempo")
    plt.show()


def genre_popularity():
    avg = df.groupby("track_genre")["popularity"].mean().sort_values().tail(10)

    plt.figure(figsize=(10,6))
    plt.barh(avg.index, avg.values, color="#D5AAFF")
    plt.title("Top Genres by Average Popularity")
    plt.xlabel("Average Popularity")
    plt.show()


def top_songs():
    top = df.nlargest(10, "popularity").sort_values("popularity")

    plt.figure(figsize=(10,6))
    plt.barh(top["track_name"], top["popularity"], color="#A0E7E5")
    plt.title("Top 10 Most Popular Songs")
    plt.xlabel("Popularity Score")
    plt.show()

# =========================
# POPUPS
# =========================

def most_popular_song():
    s = df.loc[df["popularity"].idxmax()]
    messagebox.showinfo("Most Popular Song",
        f"{s['track_name']}\nArtist: {s['artists']}\nPopularity: {s['popularity']}")


def least_popular_song():
    s = df.loc[df["popularity"].idxmin()]
    messagebox.showinfo("Least Popular Song",
        f"{s['track_name']}\nArtist: {s['artists']}\nPopularity: {s['popularity']}")


def avg_time():
    avg = df.nlargest(20, "popularity")["duration_ms"].mean()/60000
    messagebox.showinfo("Average Listening Time",
        f"{round(avg,2)} minutes")


def dataset_info():
    messagebox.showinfo("Dataset Info",
        f"Rows: {df.shape[0]}\nColumns: {df.shape[1]}\nMissing Values: {df.isnull().sum().sum()}")


def top_artist():
    a = df["artists"].value_counts().idxmax()
    c = df["artists"].value_counts().max()
    messagebox.showinfo("Top Artist",
        f"{a}\nTotal Songs: {c}")

# =========================
# DASHBOARD UI
# =========================

root = tk.Tk()
root.title("Spotify Dashboard")
root.geometry("800x850")
root.configure(bg="#F7F7FB")

title = tk.Label(root,
    text="🎵 Spotify Music Dashboard",
    font=("Arial", 20, "bold"),
    bg="#F7F7FB",
    fg="#444")
title.pack(pady=15)

buttons = [
    ("Top Genres", show_bar, "#AEC6CF"),
    ("Popularity Distribution", show_hist, "#CBAACB"),
    ("Energy vs Danceability", show_scatter, "#B5EAD7"),
    ("Correlation Heatmap", show_heatmap, "#FFDAC1"),
    ("Explicit Songs Ratio", show_pie, "#E2F0CB"),
    ("Tempo Distribution", show_box, "#FFB7B2"),
    ("Dataset Info", dataset_info, "#D3D3D3"),
    ("Most Popular Song", most_popular_song, "#FF9AA2"),
    ("Least Popular Song", least_popular_song, "#FFB7B2"),
    ("Avg Listening Time", avg_time, "#B5EAD7"),
    ("Top Artist", top_artist, "#C7CEEA"),
    ("Genre Popularity", genre_popularity, "#D5AAFF"),
    ("Top Songs", top_songs, "#A0E7E5")
]

for text, func, color in buttons:
    tk.Button(root,
        text=text,
        command=func,
        width=35,
        height=2,
        bg=color,
        fg="black",
        font=("Arial", 11, "bold")
    ).pack(pady=5)

root.mainloop()
