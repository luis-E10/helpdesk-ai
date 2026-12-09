from pathlib import Path
import re

import keras
import tensorflow as tf
import streamlit as st

DEPARTAMENTOS = (
    "Seguridad", "Tarjetas", "Transferencias", "Pagos y saldo", "Soporte general"
)
RESPUESTAS = (
    "If you do not recognize this activity, lock your card through the official app and contact our security team through a verified channel. We can help you review the activity.",
    "Please tell us what happened with your card and when you first noticed the issue. The card team will review your case.",
    "Please share the transfer date and its reference through the secure support portal so we can check its status.",
    "Please share the date and amount of the transaction through the secure support portal. Our payments team will help you review it.",
    "Please describe the issue and any error message you saw. Our support team will review your case and guide you through the next step.",
)
RUTA = Path(__file__).with_name("modelo.keras")


@st.cache_resource
def cargar_modelo():
    return keras.models.load_model(RUTA, compile=False)


st.set_page_config(page_title="HelpDesk AI")
st.title("HelpDesk AI")
st.write("Enruta consultas bancarias y prepara una respuesta para revisión.")
with st.form("ticket"):
    ticket = st.text_area("Ticket en inglés", max_chars=2500, height=180)
    enviado = st.form_submit_button("Analizar ticket", type="primary")

if enviado:
    if not re.search(r"[A-Za-z]", ticket):
        st.warning("Escribe un ticket en inglés para analizarlo.")
    elif not RUTA.is_file():
        st.error("Coloca el archivo modelo.keras exportado desde Colab junto a app.py.")
    else:
        modelo = cargar_modelo()
        probabilidades = modelo.predict(tf.constant([ticket]), verbose=0)[0]
        indice = int(probabilidades.argmax())
        confianza = float(probabilidades[indice])
        urgente = indice == 0 or bool(re.search(
            r"\b(unauthori[sz]ed|fraud|stolen|hacked|scam|do not recognize|don.t recognize)\b",
            ticket, re.IGNORECASE,
        ))
        asistencia = urgente or confianza < 0.55
        st.metric("Departamento sugerido", DEPARTAMENTOS[indice])
        st.metric("Prioridad sugerida", "Urgente" if urgente else "Normal")
        st.progress(confianza, text=f"Confianza del modelo: {confianza:.1%}")
        if asistencia:
            st.info("Envía el caso a revisión humana antes de responder.")
        st.subheader("Respuesta sugerida")
        respuesta = RESPUESTAS[0 if urgente else indice]
        st.code(f"Hello, thank you for contacting us. {respuesta} Please do not send passwords, PINs or full card numbers.", language=None)
