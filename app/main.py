from fastapi import FastAPI

from app.schemas import CustomersFeatures
from app.inference import prediccion

app = FastAPI()
@app.post("/predict")
def predict(client: CustomersFeatures):
    result = prediccion(client.model_dump())

    return result