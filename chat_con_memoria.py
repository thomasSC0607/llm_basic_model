import streamlit as st
from groq import Groq

# Configuración de la página
st.set_page_config(page_title="Groq LLM Chat", page_icon="💬")
st.title("💬 Chat con Groq API (con memoria de sesión)")

# Ingreso de API Key (no se guarda en archivos, solo en memoria)
api_key = st.text_input("🔑 Ingresa tu Groq API Key:", type="password")

# Inicializar historial en session_state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "Eres un asistente útil y conciso."}
    ]

# Mostrar historial en pantalla (tipo chat)
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").markdown(msg["content"])
    elif msg["role"] == "assistant":
        st.chat_message("assistant").markdown(msg["content"])

# Entrada de texto tipo chat
if api_key:
    client = Groq(api_key=api_key)
    if prompt := st.chat_input("Escribe tu mensaje..."):
        # Añadir mensaje del usuario al historial
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.chat_message("user").markdown(prompt)

        with st.spinner("Pensando..."):
            try:
                # Enviar historial completo al modelo
                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",  # Modelo válido actual
                    messages=st.session_state.messages,
                    temperature=0.7,
                    max_tokens=512,
                )

                output = response.choices[0].message.content

                # Añadir respuesta del asistente al historial
                st.session_state.messages.append({"role": "assistant", "content": output})

                # Mostrar en pantalla
                st.chat_message("assistant").markdown(output)

            except Exception as e:
                st.error(f"❌ Error al conectar con la API: {e}")
else:
    st.warning("⚠️ Ingresa tu Groq API Key para comenzar el chat.")
