import fitz
import streamlit as st
import ollama

# Configuración página
st.set_page_config(
    page_title="Tutor Inteligente IA",
    page_icon="🤖",
    layout="centered"
)

# CSS personalizado
st.markdown("""
<style>

.main {
    background-color: #0f172a;
    color: white;
}

h1 {
    color: #38bdf8;
    text-align: center;
}

h3 {
    color: #facc15;
}

.stButton>button {
    background-color: #38bdf8;
    color: black;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 18px;
    font-weight: bold;
}

.stTextInput>div>div>input {
    background-color: #1e293b;
    color: white;
}

.css-1d391kg {
    background-color: #111827;
}

</style>
""", unsafe_allow_html=True)

# Encabezado
st.title("🤖 Tutor Inteligente de IA")

st.markdown("""
### Universidad Mariano Gálvez de Guatemala
#### Proyecto MVP — Arquitectura RAG
**Desarrollado por: IVAN RAMOS**
""")

st.divider()

# Subir archivos
uploaded_files = st.file_uploader(
    "📄 Sube documentos PDF, TXT o PL",
    type=["pdf", "txt", "pl"],
    accept_multiple_files=True
)

documents = []

# Procesar archivos
if uploaded_files:

    for uploaded_file in uploaded_files:

        text = ""

        # PDF
        if uploaded_file.name.endswith(".pdf"):

            pdf = fitz.open(
                stream=uploaded_file.read(),
                filetype="pdf"
            )

            for page in pdf:
                text += page.get_text()

        # TXT y PL
        else:

            text = uploaded_file.read().decode("utf-8")

        documents.append(text)

    st.success("✅ Documentos cargados correctamente")

st.divider()

# Pregunta
query = st.text_input(
    "💬 Haz una pregunta sobre el documento"
)

# Botón
if st.button("Consultar IA"):

    if documents and query:

        # Limitar contexto
        full_context = "\n".join(documents)[:3000]

        prompt = f"""
Eres un tutor académico experto en Inteligencia Artificial.

Analiza el documento proporcionado y responde únicamente utilizando el contexto.

Contexto:
{full_context}

Pregunta:
{query}
"""

        with st.spinner("🤖 Analizando documento..."):

            response = ollama.chat(
                model="tinyllama",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            answer = response["message"]["content"]

        st.subheader("📘 Respuesta del Tutor IA")
        st.write(answer)

    else:

        st.warning(
            "⚠️ Debes subir documentos y escribir una pregunta."
        )

st.divider()

st.caption(
    "Tutor Inteligente IA — RAG + Ollama + Streamlit"
)