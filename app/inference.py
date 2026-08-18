import joblib
import pandas as pd

model = joblib.load("models/modelo.joblib")


def prediccion(client_data: dict):
    datos = pd.DataFrame([client_data])

    prediccion = model.predict(datos)[0]

    prob = model.predict_proba(datos)[0]

    yes = list(model.classes_).index("yes")
    pyes = prob[yes]

    if prediccion == "yes":
        resp = "Cliente potencial"
    else:
        resp = "Bajo cliente potencial"

    return {"prediction": prediccion,"probability": float(pyes),"classification": resp}