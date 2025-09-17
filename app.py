import streamlit as st
from groq import Groq

# Configuración de la página
st.set_page_config(page_title="Groq LLM Demo", page_icon="🤖")
st.title("🤖 Chat LLM con Groq API en Streamlit")

# Campo para ingresar la API Key
api_key = st.text_input("🔑 Ingresa tu Groq API Key:", type="password")

if api_key:
    try:
        # Inicializar cliente con la API Key ingresada
        client = Groq(api_key=api_key)

        # Entrada del usuario
        user_input = st.text_area("✍️ Escribe tu mensaje:", "")

        if st.button("Enviar") and user_input.strip():
            with st.spinner("Pensando..."):
                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "system", "content": "Eres un asistente útil y conciso."},
                        {"role": "user", "content": user_input}
                    ],
                    temperature=0.7,
                    max_tokens=512,
                )
                output = response.choices[0].message.content
                st.markdown(f"**Respuesta:**\n\n{output}")

    except Exception as e:
        st.error(f"❌ Error al conectar con la API: {e}")

else:
    st.warning("⚠️ Ingresa tu Groq API Key para comenzar a usar el asistente.")
