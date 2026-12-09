
import pandas as pd

from recommenders.models.tfidf.tfidf_utils import (
    TfidfRecommender
)

# Chargement des données
df = pd.read_csv("recommendation/data/artworks_clean.csv")

# Initialisation
model = TfidfRecommender(
    id_col="id",
    tokenization_method="none"
)

# Colonnes utilisées pour le TF-IDF
cols_to_clean = [
    "Title",
    "Artwork ID",
    "Name",
    "Date",
    "Classification",
    "Height (cm)",
    "Width (cm)",
    "Depth (cm)"
]

# Conversion en chaînes de caractères
df[cols_to_clean] = df[cols_to_clean].fillna("").astype(str)

# Nettoyage des textes
df_clean = model.clean_dataframe(
    df,
    cols_to_clean=cols_to_clean
)

# Vectorisation TF-IDF
tfidf, tokens = model.tokenize_text(
    df_clean,
    text_col="cleaned_text"
)

# Entraînement
model.fit(tfidf, tokens)

# Vérification
print("Nombre de lignes :", len(df))
print("Nombre de tokens :", len(tokens))

# Génération des recommandations
model.recommend_top_k_items(
    df_clean,
    k=10
)

print("Recommandations générées :")
print(model.top_k_recommendations.head())

# Récupération des recommandations pour une œuvre
recommendations = model.get_top_k_recommendations(
    metadata=df,
    query_id=7941,
    cols_to_keep=["Title", "Name", "Date", "Classification"],
    verbose=False
)

print("\nRésultats :")
print(recommendations.data)
