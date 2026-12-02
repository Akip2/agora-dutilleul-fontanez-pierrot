import pandas as pd
import kagglehub
from kagglehub import KaggleDatasetAdapter

file_path = "artworks.csv"

df = kagglehub.load_dataset(
  KaggleDatasetAdapter.PANDAS,
  "momanyc/museum-collection",
  file_path
)

print("First 5 records:", df.head())
df.to_csv("full.csv", encoding='utf-8')

df = df.drop_duplicates(subset=["Title", "Artist ID"], keep="first")

columns = [
    "Title", "Artwork ID", "Name", "Date",
    "Classification", "Height (cm)", "Width (cm)", "Depth (cm)",
]

excluded_classifications = ["(not assigned)", "Mies van der Rohe Archive", "Audio", "Software", "Work on Paper", "Ephemera", "Frank Lloyd Wright Archive", "Illustrated Book", "Periodical", "Media", "Film", "Video", "Design", "Installation", "Multiple", "Architecture", "Print"]

df = df[columns].copy()
df.to_csv("recommendation/data/no_double.csv", encoding='utf-8')

df = df.dropna(subset=["Classification"])
df = df[~df["Classification"].isin(excluded_classifications)]
df = df[~df["Title"].str.contains("untitled", case=False, na=False)]

df.to_csv("recommendation/data/artworks_clean.csv", encoding='utf-8')
