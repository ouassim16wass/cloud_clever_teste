import streamlit as st
import tempfile
import os

from app.pipeline import AnalysisPipeline

st.set_page_config(
    page_title="DocMini – Groq + Mistral",
    page_icon="📄",
    layout="wide"
)

st.title("📄 DocMini – Analyse de documents ")
st.markdown("Upload un document et laisse l’IA faire le reste.")

pipeline = AnalysisPipeline()

uploaded_file = st.file_uploader(
    "Choisir un fichier",
    type=[
        "pdf", "docx", "pptx", "xlsx", "html", "htm",
        "png", "jpg", "jpeg", "tif", "tiff"
    ]
)

if uploaded_file:
    st.info(f"📁 Fichier chargé : **{uploaded_file.name}**")

    suffix = os.path.splitext(uploaded_file.name)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    if st.button("🚀 Analyser le document"):
        with st.spinner("Analyse en cours (extraction + OCR + résumé)…"):
            result = pipeline.process_file(tmp_path)

        st.success("Analyse terminée !")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🧠 Résumé")
            st.write(result["summary"])

        with col2:
            st.subheader("📌 Points clés")
            st.write(result["keypoints"])

        st.subheader("📄 Sections détectées")
        for sec in result["sections"]:
            if sec["title"]:
                st.markdown(f"### {sec['title']}")
            st.write(sec["content"])

        with st.expander("🔎 Texte brut (preview)"):
            st.text(result["text_preview"])

    if "tmp_path" in locals() and os.path.exists(tmp_path):
        os.remove(tmp_path)
