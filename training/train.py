import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


datos = pd.read_csv("data/bank-full.csv", sep=";")

variables = ["age","job","marital","education","balance","housing","loan","campaign"]

objetivo = "y"

datos_modelo = datos[variables + [objetivo]]

X = datos_modelo[variables]
y = datos_modelo[objetivo]

v1 = ["age","balance","campaign"]

v2 = ["job","marital","education","housing","loan"]

procesamiento = ColumnTransformer(
    transformers=[("num", StandardScaler(), v1),("cat", OneHotEncoder(handle_unknown="ignore"), v2)])

modelo = Pipeline(
    steps=[("procesamiento", procesamiento),("modelo", LogisticRegression(max_iter=1000,random_state=42,class_weight="balanced"))])

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)

modelo.fit(X_train, y_train)

predicciones = modelo.predict(X_test)

accuracy = accuracy_score(y_test, predicciones)
precision = precision_score(y_test, predicciones, pos_label="yes")
recall = recall_score(y_test, predicciones, pos_label="yes")
f1 = f1_score(y_test, predicciones, pos_label="yes")

print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print("F1-score:", f1)

joblib.dump(modelo, "models/modelo.joblib")