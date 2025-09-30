import streamlit as st
import random

# Lista de sentencias con su respuesta correcta
sentencias = [
    {"texto": "La capital de Francia es ______.", "respuesta": "París"},
    {"texto": "El color del cielo es ______.", "respuesta": "azul"},
    {"texto": "2 + 2 es igual a ______.", "respuesta": "4"},
    {"texto": "La tierra gira alrededor del ______.", "respuesta": "sol"},
    {"texto": "El océano más grande del mundo es el ______.", "respuesta": "Pacífico"},
]

# Inicializa el estado de sesión
if "indice" not in st.session_state:
    st.session_state.indice = random.randint(0, len(sentencias) - 1)
    st.session_state.verificado = False
    st.session_state.correcto = False

# Título de la aplicación
st.title("🧠 Completa la Sentencia")

# Mostrar la sentencia actual
sentencia_actual = sentencias[st.session_state.indice]
st.subheader("Completa la siguiente oración:")
st.write(f"**{sentencia_actual['texto']}**")

# Campo de entrada
respuesta_usuario = st.text_input("Tu respuesta:")

# Botón para verificar
if st.button("Verificar"):
    if respuesta_usuario.strip().lower() == sentencia_actual["respuesta"].lower():
        st.success("✅ ¡Correcto!")
        st.balloons()
        st.session_state.correcto = True
    else:
        st.error("❌ Incorrecto. Intenta de nuevo.")
        st.session_state.correcto = False
    st.session_state.verificado = True

# Botón para generar nueva sentencia
if st.button("Nueva sentencia"):
    st.session_state.indice = random.randint(0, len(sentencias) - 1)
    st.session_state.verificado = False
    st.session_state.correcto = False
    st.experimental_rerun()
