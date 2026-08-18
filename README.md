# Tarea DSCD-2 - Mini sistema de inferencia con Regresión Logística

Este proyecto se basa en hacer una inferencia utilizando Regresión Logística para estimar la probabilidad de que un cliente contrate un depósito a plazo.

Para realizarlo se utilizó el dataset Bank Marketing, el modelo fue entrenado utilizando diferentes datos de clientes.

También se creó un frontend con Streamlit que permite ingresar los datos del cliente y mostrar la predicción y probabilidad obtenida del modelo.


# Caso A - Evidencia de Funcionamiento

Se realizó una solicitud al endpoint /predict.

La API recibió los datos, realizó la predicción utilizando el modelo entrenado y devolvió la predicción, la probabilidad estimada y la clasificación del cliente.

Ejemplo de respuesta:

{
    "prediction": "yes",
    "probability": 0.9408672452037826,
    "classification": "Cliente potencial"
}

# Caso B - Evidencia de Funcionamiento
# Prueba 1 - edad -10

Se ingresó la edad de -10. La API rechazó la solicitud debido a que la edad debe ser mayor o igual a 18.

(image-2.png)

# Prueba 2 - ingreso "hola"

Se ingresó "hola" en la variable age. La API rechazó la solicitud porque la edad debe ser un número entero.

(image-3.png)

# Caso C - Evidencia de Funcionamiento

En este caso se muestra el funcionamiento del frontend desarrollado con Streamlit. El usuario ingresa los datos del cliente y al presionar el botón "Estimar propensión" el frontend envía la información al endpoint de la API. La API procesa los datos con el modelo y devuelve la predicción.

(image.png)
# Preguntas

¿Por qué el modelo se entrena fuera de la API y no dentro de /predict?
- Se entrena fuera de la API porque el proceso de entrenamiento es pesado por lo que este seria un proceso lento dando un resultado poco eficiente.
¿Por qué es importante utilizar durante inferencia exactamente el mismo preprocesamiento utilizado durante entrenamiento?
- Se tiene que hacer asi porque los patrones se entrenan de una manera y datos especificos por lo que si se ingresa otro formayo el modelo no responderia o daria un resultado incorrecto.
¿Qué diferencia existe entre predict() y predict_proba() en este problema?
- Predict  es el encargado de debolver una respuesta como "Yes" or "No" mientras que predict_proba() se encarga de devolver el porcentaje de probabilidad.
Si el modelo devuelve una probabilidad de 0.72, ¿qué significa ese valor y qué NO significa?
- Significa que el modelo estima una probabilidad de 72% de que devuelva "yes", pero esto no significa que el cliente vaya a acceder.
¿Por qué duration no debería utilizarse en este sistema si queremos hacer la predicción antes de contactar al cliente?
- Porque duration es la duración de la llamada con el cliente y este dato solo se conoce después de realizar el contacto y como se quiere hacer la prediccion antes de la llamada no es bueno usarlo.
¿Qué ocurriría si mañana cambia la estructura de los datos enviados por el frontend?
- Daria error o daria un resultado que no es confiable.

# Instrucciones de ejecución

# Instalar dependencias
python -m pip install -r requirements.txt

#Entrenar modelo
python training/train.py

#Ejecutar API
python -m uvicorn app.main:app --reload

#Ejecutar Frontend
python -m streamlit run frontend/app.py

