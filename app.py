import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from flask import Flask, request, jsonify

# 1. Charger les données CSV
df = pd.read_csv("donnees_maisons.csv")

# 2. Séparer les attributs (X) et la cible (y)
X = df[["Zone", "Chambres", "Age"]].values
y = df["Prix"].values

# 3. Séparer en train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Entraîner le modèle
modele = LinearRegression()
modele.fit(X_train, y_train)

# 5. Créer une API Flask
app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict():
    """
    Endpoint API qui reçoit des données JSON et renvoie une prédiction de prix
    Exemple JSON envoyé :
    {"Zone":100, "Chambres":3, "Age":10}
    """
    data = request.get_json()
    features = [[data["Zone"], data["Chambres"], data["Age"]]]
    prediction = modele.predict(features)[0]
    return jsonify({"prix_pred": float(prediction)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
