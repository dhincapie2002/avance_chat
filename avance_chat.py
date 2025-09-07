"""
===============================
 Chatbot - Restaurante Típico Colombiano
 Autor: Daniel Hincapié
 Descripción:
   Chatbot básico que responde preguntas sobre comida colombiana.
   Usa SpaCy para lematizar y encontrar palabras clave.
===============================
"""

# ==============================
# 1. Instalaciones necesarias
# ==============================
# !pip install gradio spacy
# !python -m spacy download es_core_news_sm

import gradio as gr
import spacy

# ==============================
# 2. Cargar modelo SpaCy
# ==============================
nlp = spacy.load("es_core_news_sm")

# ==============================
# 3. Diccionario de respuestas
# ==============================
respuestas = {
    "hola": "¡Hola! Bienvenido a *Sabor Colombiano*, su restaurante típico. ¿Qué deseas saber sobre nuestro menú?",
    "menu": "Nuestro menú incluye: Bandeja paisa, Ajiaco santafereño, Sancocho, Arepas, Empanadas y Posta cartagenera.",
    "precio": "Los precios varían entre 15,000 y 30,000 pesos colombianos.",
    "bandeja": "La bandeja paisa incluye arroz, frijoles, carne molida, chicharrón, huevo frito, plátano maduro, arepa y aguacate.",
    "ajiaco": "El ajiaco santafereño es una sopa con pollo, papas, mazorca, alcaparras y crema de leche.",
    "sancocho": "El sancocho es una sopa tradicional con yuca, plátano, papa, carne o pollo y hierbas.",
    "arepa": "Tenemos arepas de queso, arepas rellenas de carne y arepas de choclo.",
    "empanada": "Las empanadas son de carne, pollo o mixtas, acompañadas con ají picante.",
    "postre": "Nuestros postres incluyen: arroz con leche, brevas con arequipe y natilla.",
    "bebida": "Ofrecemos jugos naturales, limonada de coco, café colombiano y aguapanela."
}

# ==============================
# 4. Función del chatbot
# ==============================
def chat_respuesta(mensaje, historial):
    historial = historial or []
    doc = nlp(mensaje.lower())
    lemas = [token.lemma_ for token in doc]

    respuesta = None
    for lema in lemas:
        if lema in respuestas:
            respuesta = respuestas[lema]
            break

    if not respuesta:
        respuesta = "Lo siento, solo puedo responder preguntas sobre nuestro restaurante y comida colombiana."

    historial.append((mensaje, respuesta))
    return historial, historial, ""

# ==============================
# 5. Interfaz
# ==============================
with gr.Blocks(
    css="""
        /* Fondo del área del chat */
        #chatbot_colombiano {
            background-image: url('https://st2.depositphotos.com/1531615/6373/v/950/depositphotos_63738093-stock-illustration-healthy-food-pattern.jpg');
            background-size: cover;
            background-position: center;
            border-radius: 10px;
            padding: 10px;
        }
        /* Ajustar fondo para que se vea detrás de todo */
        #chatbot_colombiano .wrap {
            background-image: url('https://st2.depositphotos.com/1531615/6373/v/950/depositphotos_63738093-stock-illustration-healthy-food-pattern.jpg');
            background: transparent !important;
        }
        /* Mensajes del usuario */
        #chatbot_colombiano .user {
            background-color: rgba(20, 71, 230, 0.75) !important;
            color: #0F172B !important;
            border-radius: 10px;
            padding: 5px;
        }
        /* Mensajes del bot */
        #chatbot_colombiano .bot {
            background-color: rgba(255, 223, 32, 0.75) !important;
            color: #000 !important;
            border-radius: 10px;
            padding: 5px;
        }
    """
) as demo:
    gr.Markdown(
        """
        ## 🍽️ Chatbot - Restaurante Típico Colombiano
        Bienvenido a *Sabor Colombiano*.
        Pregúntame sobre nuestro menú, precios o platos típicos.
        """
    )

    chatbot = gr.Chatbot(
        height=300,
        bubble_full_width=False,
        show_label=False,
        elem_id="chatbot_colombiano"
    )

    entrada = gr.Textbox(
        placeholder="Escribe tu mensaje aquí...",
        show_label=False
    )

    estado = gr.State([])
    entrada.submit(chat_respuesta, [entrada, estado], [chatbot, estado, entrada])
demo.launch()