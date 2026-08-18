import streamlit as st
import requests


st.title("Estimador de propensión bancaria")

st.write(
    "Ingresa la información del cliente para estimar "
    "la probabilidad de que contrate un depósito a plazo."
)

age = st.number_input("Edad",min_value=18,max_value=100,value=40)

trabajos = {"Administrativo": "admin.","Obrero": "blue-collar","Emprendedor": "entrepreneur","Trabajo doméstico": "housemaid","Gerencia": "management","Jubilado": "retired","Trabajador independiente": "self-employed","Servicios": "services","Estudiante": "student","Técnico": "technician","Desempleado": "unemployed","Desconocido": "unknown"}

trabajo = st.selectbox("Ocupación",list(trabajos.keys()))

job = trabajos[trabajo]


estados = {"Casado": "married","Soltero": "single","Divorciado": "divorced"}

estado = st.selectbox("Estado civil",list(estados.keys()))

marital = estados[estado]


educacionop = {"Primaria": "primary","Secundaria": "secondary","Educación superior": "tertiary","Desconocido": "unknown"}

educacion = st.selectbox(
    "Nivel educativo",
    list(educacionop.keys())
)

education = educacionop[educacion]


balance = st.number_input("Balance",value=1000)

housing = st.selectbox("Crédito hipotecario",["yes", "no"])

loan = st.selectbox("Préstamo personal",["yes", "no"])

campaign = st.number_input("Contactos realizados durante la campaña",min_value=1,value=1)


if st.button("Estimar propensión"):

    datos_cliente = {"age": age,"job": job,"marital": marital,"education": education,"balance": balance,"housing": housing,"loan": loan,"campaign": campaign}

    respuesta = requests.post("http://127.0.0.1:8000/predict",json=datos_cliente)

    if respuesta.status_code == 200:

        resultado = respuesta.json()

        probabilidad = resultado["probability"] * 100

        st.success(f"Probabilidad estimada de contratación: {probabilidad:.2f}%")

        st.write(f"Predicción: {resultado['prediction']}")

        st.write(f"Clasificación: {resultado['classification']}")

    else:
        st.error("No fue posible realizar la predicción.")