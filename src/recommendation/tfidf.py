
import pandas as pd
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer

# Chargement des données
df = pd.read_csv("recommendation/data/artworks_clean.csv")

# Identifiant de l'œuvre recherchée
query_id = 7941

# Colonnes textuelles pertinentes
cols_to_clean = [
    "Title",
    "Name",
    "Date",
    "Classification"
]

# Nettoyage des données
df[cols_to_clean] = df[cols_to_clean].fillna("").astype(str)

# Construction d'un texte par œuvre
df["cleaned_text"] = df[cols_to_clean].agg(" ".join, axis=1)

# Vectorisation TF-IDF
vectorizer = TfidfVectorizer(
    max_features=50000,
    min_df=2,
    dtype=np.float32
)

tfidf_matrix = vectorizer.fit_transform(df["cleaned_text"])

print("Dimensions de la matrice :", tfidf_matrix.shape)
print("Nombre de valeurs non nulles :", tfidf_matrix.nnz)
print("Matrice creuse :", tfidf_matrix)

# Recherche de l'œuvre
query_indices = np.flatnonzero(df["id"].to_numpy() == query_id)

if len(query_indices) == 0:
    raise ValueError(f"Œuvre {query_id} introuvable")

query_index = query_indices[0]

# Calcul des similarités avec UNE seule œuvre
similarities = (tfidf_matrix[query_index] @ tfidf_matrix.T).toarray().ravel()

# Exclure l'œuvre elle-même
similarities[query_index] = -1

# Récupérer les 10 meilleures recommandations
k = 10

top_indices = np.argpartition(
    similarities,
    -k
)[-k:]

top_indices = top_indices[np.argsort(similarities[top_indices])[::-1]]

# Construire le résultat
recommendations = df.iloc[top_indices][
    ["id", "Title", "Name", "Date", "Classification"]
].copy()

recommendations["similarity"] = similarities[top_indices]

print("\nŒuvre recherchée :")
print(df.iloc[query_index][["Title", "Name", "Date"]])

print("\nŒuvres recommandées :")
print(recommendations.to_string(index=False))
