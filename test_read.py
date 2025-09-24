import pandas as pd
df = pd.read_csv("donnees_maisons.csv")
print("Colonnes :", df.columns.tolist())
print("Taille   :", df.shape)
print(df.head())
